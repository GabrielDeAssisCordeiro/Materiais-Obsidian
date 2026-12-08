#!/usr/bin/env python3
"""Transforma um vault novo para as convenções do repositório (Fase 4).

Lê o mapeamento _meta/incorporacao/<Nome>.yml produzido na Fase 3.
Opera sempre em cópia de trabalho (_entrada/<Nome>_transformado/), nunca
no vault principal. Use --aplicar para copiar o resultado para o vault.

Uso:
  python scripts/incorporar_vault.py _entrada/Nome/ --mapa _meta/incorporacao/Nome.yml [--aplicar]
  --aplicar   copia a cópia transformada para o vault principal

Correções (2026-12): desce sozinho na pasta embrulho do zip; `descartados` e `glossario_interno`
valem para caminhos relativos à pasta interna; o mapa de links usa a mesma chave na gravação e na
leitura e preserva a barra invertida de `[[Nome\\|alias]]`; `on`/`off`/`yes`/`no` no frontmatter
continuam texto (não viram booleano); a pasta de destino não conta como "nota existente" ao reaplicar.
"""
import argparse
import json
import os
import re
import shutil
import sys
import tempfile
import unicodedata
import zipfile

import yaml

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
FM = re.compile(r"\A(---\r?\n)(.*?)(\r?\n---\r?\n)", re.S)
WL = re.compile(r"\[\[([^\]|#]+)(#[^\]|]*)?(\|[^\]]*)?\]\]")
FENCE = re.compile(r"^\s*(`{3,}|~{3,})")
TAGLINE = re.compile(r"^#[A-Za-z][\w/-]*(?:\s+#[A-Za-z][\w/-]*)*$")
SINONIMOS = {"lab": "laboratorio", "comparativo": "comparacao",
             "cheat-sheet": "cheatsheet", "exercicios": "exercicio",
             "flashcards": "revisao"}
PREFIXOS = {
    "cheatsheet": ("Cheat Sheet - ", r"^[Cc]heat ?[Ss]heet"),
    "laboratorio": ("Laboratório NN - ", r"^(Lab|Laborat)"),
    "revisao": ("Flashcards - ", r"^Flashcards?\b"),
}


class _Loader(yaml.SafeLoader):
    """YAML 1.2 para booleanos: só true/false; `on`, `off`, `yes`, `no` ficam como texto."""


_Loader.yaml_implicit_resolvers = {
    k: [(tag, rx) for tag, rx in v if tag != "tag:yaml.org,2002:bool"]
    for k, v in yaml.SafeLoader.yaml_implicit_resolvers.items()}
_Loader.add_implicit_resolver("tag:yaml.org,2002:bool",
                              re.compile(r"^(?:true|True|TRUE|false|False|FALSE)$"), list("tTfF"))


def yload(texto):
    return yaml.load(texto, Loader=_Loader)


def lk(s):
    return unicodedata.normalize("NFC", s).casefold().strip()


def descer_embrulho(path):
    """Se a pasta tiver uma única subpasta e nenhuma nota, usa a subpasta (pasta embrulho do zip)."""
    while True:
        itens = [e for e in os.listdir(path) if not e.startswith(".")]
        pastas = [e for e in itens if os.path.isdir(os.path.join(path, e))]
        arqs = [e for e in itens if not os.path.isdir(os.path.join(path, e))]
        if len(pastas) == 1 and not any(a.endswith((".md", ".canvas")) for a in arqs):
            path = os.path.join(path, pastas[0])
        else:
            return path


def norm(s):
    return re.sub(r"[^a-z0-9]", "",
                  unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower())


def load_existing_names(excluir=None):
    """Nomes de notas do vault principal; `excluir` = pasta do material que está sendo (re)aplicado."""
    names = {}
    for dp, dn, fn in os.walk(ROOT):
        dn[:] = sorted(d for d in dn
                       if d not in {".obsidian", ".trash", ".git", ".github",
                                    "scripts", "_meta", "_entrada"}
                       and not (dp == ROOT and d == excluir))
        for f in fn:
            if f.endswith(".md") and f != "README.md":
                names[norm(f[:-3])] = f[:-3]
    return names


def h1(body):
    fence = None
    for line in body.split("\n"):
        m = FENCE.match(line)
        if m:
            fence = m.group(1)[0] * 3 if fence is None else (
                None if line.strip().startswith(fence) else fence)
            continue
        if fence is None:
            mm = re.match(r"^# (.+)$", line)
            if mm:
                return mm.group(1).strip()
    return None


def clean_title(h):
    # "{" fica: placeholders de template ("{{title}}") não podem perder o "{{" inicial
    return re.sub(r"^[^\w(\[`\"'{]+", "", h).strip().replace("`", "").strip()


def rewrite_links(text, mapping):
    codes = []
    def mask(m): codes.append(m.group(0)); return "\x00%d\x00" % (len(codes)-1)
    tm = re.sub(r"```.*?```|`[^`\n]*`", mask, text, flags=re.S)
    def rep(m):
        alvo = m.group(1)
        barra = re.search(r"\\+$", alvo)
        limpo = alvo.strip().rstrip("\\").strip()
        prefixo, _, nome = limpo.rpartition("/")
        k = lk(nome[:-3] if nome.lower().endswith(".md") else nome)
        if k in mapping:
            novo = (prefixo + "/" if prefixo else "") + mapping[k]
            return "[[" + novo + (barra.group(0) if barra else "") + (m.group(2) or "") + (m.group(3) or "") + "]]"
        return m.group(0)
    tm2 = WL.sub(rep, tm)
    return re.sub(r"\x00(\d+)\x00", lambda m: codes[int(m.group(1))], tm2)


def remove_tags_inline(body):
    out = []; fence = False
    for line in body.split("\n"):
        if line.startswith("```"): fence = not fence
        s = line.strip()
        if not fence and s.startswith("#") and not s.startswith("# ") \
                and TAGLINE.match(s) and "#flashcards" not in s:
            continue
        out.append(line)
    return "\n".join(out)


def normalizar_fm(y, mapa, titulo, body):
    novo = {}
    novo["titulo"] = titulo
    # aliases
    aliases = [str(a) for a in (y.get("aliases") or [])]
    novo["aliases"] = aliases
    # tags
    tags_map = mapa.get("tags", {})
    tags_orig = [str(t) for t in (y.get("tags") or [])]
    tags = []
    vault_tag = mapa.get("pasta", "").lower().replace("-vault", "").replace("-", "")
    if vault_tag and vault_tag not in tags: tags.append(vault_tag)
    for t in tags_orig:
        mapped = tags_map.get(t, t)
        if mapped and mapped not in tags: tags.append(mapped)
    novo["tags"] = tags
    # tipo
    tp = str(y.get("tipo", "conceito") or "conceito")
    tp = mapa.get("tipo", {}).get(tp, tp)
    tp = SINONIMOS.get(tp, tp)
    novo["tipo"] = tp
    # nivel
    nv = str(y.get("nivel", "iniciante") or "iniciante")
    nv = mapa.get("nivel", {}).get(nv, nv)
    novo["nivel"] = nv
    # criado
    if y.get("criado"): novo["criado"] = str(y["criado"])
    # relacionados
    rel = [str(r) for r in (y.get("relacionados") or [])]
    if rel: novo["relacionados"] = rel
    return novo


def fm_to_str(y):
    lines = ["---"]
    for k in ("titulo", "aliases", "tags", "tipo", "nivel", "criado", "relacionados"):
        if k not in y: continue
        v = y[k]
        if isinstance(v, list):
            if not v: lines.append(f"{k}: []")
            else: lines.append(f"{k}:"); lines += [f"  - {json.dumps(i, ensure_ascii=False)}" for i in v]
        elif v is not None:
            lines.append(f"{k}: {json.dumps(v, ensure_ascii=False)}")
    lines.append("---"); lines.append("")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pasta", metavar="PASTA", help="caminho da pasta de entrada")
    ap.add_argument("--mapa", required=True, metavar="ARQUIVO.yml",
                    help="arquivo de mapeamento da Fase 3")
    ap.add_argument("--aplicar", action="store_true",
                    help="copia o resultado para o vault principal")
    args = ap.parse_args()

    mapa = yload(open(args.mapa, encoding="utf-8").read()) or {}
    pasta_dest = mapa.get("pasta", os.path.basename(args.pasta.rstrip("/\\")))
    sufixo = mapa.get("sufixo_colisoes", " - " + mapa.get("nome", ""))
    pastas_map = mapa.get("pastas", {})
    descartados = set(mapa.get("descartados") or [])
    if mapa.get("glossario_interno"):
        descartados.add(mapa["glossario_interno"])   # mesclado na Fase 6; não é importado
    dups = {d["nome_novo"]: d for d in (mapa.get("duplicados") or [])}

    # `descartados` usa os nomes ORIGINAIS das pastas; as pastas são renomeadas antes, então vale também o nome novo
    for d in list(descartados):
        partes = d.split("/")
        partes[0] = pastas_map.get(partes[0], partes[0])
        descartados.add("/".join(partes))

    existing = load_existing_names(excluir=pasta_dest)
    origem = args.pasta.rstrip("/\\")
    work = os.path.join(os.path.dirname(origem), os.path.basename(origem) + "_transformado")
    interna = descer_embrulho(origem)
    if os.path.exists(work): shutil.rmtree(work)
    shutil.copytree(interna, work)
    if interna != origem:
        print(f"Pasta embrulho ignorada: {os.path.relpath(interna, origem)}")

    link_map = {}  # old_lower -> new
    stats = {"renomeados": 0, "fm": 0, "tags_inline": 0, "colisoes": 0, "descartados": 0, "erros": []}

    # Passo 1: renomear pastas
    for dp, dn, fn in os.walk(work, topdown=False):
        for d in dn:
            if d in pastas_map:
                old_p = os.path.join(dp, d); new_p = os.path.join(dp, pastas_map[d])
                if not os.path.exists(new_p): shutil.move(old_p, new_p)

    # Passo 2: processar notas
    for dp, dn, fn in os.walk(work):
        dn[:] = [d for d in dn if d not in {".obsidian", ".trash"}]
        for f in sorted(fn):
            if not f.endswith(".md"): continue
            p = os.path.join(dp, f)
            rel_work = os.path.relpath(p, work).replace(os.sep, "/")
            if any(rel_work == d or rel_work.startswith(d + "/") for d in descartados):
                os.remove(p); stats["descartados"] += 1; continue

            text = open(p, encoding="utf-8").read()
            m = FM.match(text)
            if not m: continue
            try: y = yload(m.group(2)) or {}
            except yaml.YAMLError: stats["erros"].append(rel_work + " (YAML)"); continue

            body = text[m.end():]
            h = h1(body); titulo = clean_title(h) if h else f[:-3]
            # template com placeholder no H1 ("# {{title}}"): titulo e H1 ficam como o Obsidian os preenche
            placeholder = bool(h and "{{" in h)

            # colisão
            base = f[:-3]; nn = norm(base)
            if nn in existing:
                new_base = base + sufixo; new_nn = norm(new_base)
                if new_nn in existing: stats["erros"].append(f"colisão dupla: {base}"); continue
                link_map[lk(base)] = new_base; new_p = os.path.join(dp, new_base + ".md")
                os.rename(p, new_p); p = new_p; f = new_base + ".md"
                if not placeholder: titulo = new_base
                stats["colisoes"] += 1

            new_y = normalizar_fm(y, mapa, titulo, body)
            if placeholder:   # alias "{{title}}" se repetiria em todos os templates
                new_y["aliases"] = [a for a in new_y["aliases"] if "{{" not in a]
            # H1
            lines = body.split("\n"); fence = None
            for i, line in enumerate(lines):
                fnc = FENCE.match(line)
                if fnc:
                    fence = fnc.group(1)[0]*3 if fence is None else (None if line.strip().startswith(fence) else fence)
                    continue
                if fence is None and re.match(r"^# ", line):
                    if not placeholder: lines[i] = "# " + titulo
                    break
            body = remove_tags_inline("\n".join(lines))
            if body != text[m.end():]: stats["tags_inline"] += 1
            open(p, "w", encoding="utf-8").write(fm_to_str(new_y) + body)
            stats["fm"] += 1

    # Passo 3: reescrever links
    for dp, dn, fn in os.walk(work):
        for f in fn:
            if f.endswith((".md", ".canvas")):
                p = os.path.join(dp, f)
                t = open(p, encoding="utf-8").read()
                t2 = rewrite_links(t, link_map)
                if t2 != t: open(p, "w", encoding="utf-8").write(t2)

    # Relatório
    print(f"Cópia transformada: {work}")
    print(f"  Frontmatter normalizado: {stats['fm']} notas")
    print(f"  Tags inline removidas: {stats['tags_inline']} notas")
    print(f"  Colisões tratadas: {stats['colisoes']}")
    print(f"  Descartados: {stats['descartados']}")
    if stats["erros"]: print(f"  Erros: {stats['erros']}")

    if args.aplicar:
        dest = os.path.join(ROOT, pasta_dest)
        if os.path.exists(dest): shutil.rmtree(dest)
        shutil.copytree(work, dest)
        print(f"\nAplicado: {pasta_dest}/ no vault principal.")
        print("Execute: python scripts/validate_vault.py")
    else:
        print("\nDry-run concluído. Use --aplicar para copiar para o vault.")


if __name__ == "__main__":
    main()
