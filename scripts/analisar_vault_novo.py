#!/usr/bin/env python3
"""Analisa um vault novo antes de incorporá-lo (Fase 2 do procedimento).

Produz relatório curto: contagens, problemas e candidatos a duplicado.
Não altera nada.

Uso:
  python scripts/analisar_vault_novo.py _entrada/Nome/ [--ajudar-encoding]
  --ajudar-encoding  tenta decodificar nomes cp437→utf-8 (zips sem marca UTF-8)
"""
import argparse
import collections
import io
import os
import re
import unicodedata
import zipfile

import yaml

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
FM = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n", re.S)
WL = re.compile(r"\[\[([^\]|#]+)(#[^\]|]*)?\]\]")
SKIP = {".obsidian", ".trash"}
TIPOS_OK = {"conceito", "ferramenta", "procedimento", "referencia", "projeto",
            "solucao", "exercicio", "cheatsheet", "comparacao", "laboratorio",
            "revisao", "checklist", "moc", "indice", "trilha", "guia", "plugin",
            "plugin-core", "tipo-de-sandbox", "padrao", "playbook", "laboratorio",
            "template", "área", "area", "sinalizador", "tipo-de-dado"}
NIVEIS_OK = {"iniciante", "intermediario", "avancado", "todos"}
PROPS_ANTIGAS = {"title", "título", "level", "nível", "status", "data"}
TAGLINE = re.compile(r"^#[A-Za-z][\w/-]*(?:\s+#[A-Za-z][\w/-]*)*$")
EXEMPLOS = 5


def norm(s):
    return re.sub(r"[^a-z0-9]", "",
                  unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower())


def similar(a, b):
    la, lb = norm(a), norm(b)
    if la == lb:
        return 1.0
    shorter, longer = (la, lb) if len(la) <= len(lb) else (lb, la)
    if shorter in longer:
        return len(shorter) / len(longer)
    matches = sum(1 for c in shorter if c in longer)
    return matches / max(len(la), len(lb))


def load_existing_names():
    names = {}
    for dp, dn, fn in os.walk(ROOT):
        dn[:] = sorted(d for d in dn
                       if d not in {".obsidian", ".trash", ".git", ".github",
                                    "scripts", "_meta", "_entrada"})
        for f in fn:
            if f.endswith(".md") and f != "README.md":
                base = f[:-3]
                mat = dp[len(ROOT) + 1:].split(os.sep)[0]
                names[norm(base)] = (base, mat)
    return names


def iter_vault(path):
    for dp, dn, fn in os.walk(path):
        dn[:] = sorted(d for d in dn if d not in SKIP)
        for f in sorted(fn):
            if f.endswith(".md"):
                yield os.path.join(dp, f)


def secao(title, items, maximo=EXEMPLOS):
    if not items:
        return
    print(f"\n### {title} ({len(items)})")
    for item in items[:maximo]:
        print(f"  {item}")
    if len(items) > maximo:
        print(f"  … e mais {len(items) - maximo}")


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pasta", metavar="PASTA",
                    help="caminho da pasta ou zip do vault a analisar")
    ap.add_argument("--ajudar-encoding", action="store_true",
                    help="tenta decodificar nomes cp437→utf-8")
    args = ap.parse_args()

    path = args.pasta
    # suporte a zip
    tmp_dir = None
    if path.endswith(".zip"):
        import tempfile, shutil
        tmp_dir = tempfile.mkdtemp()
        with zipfile.ZipFile(path) as zf:
            for info in zf.infolist():
                nome = info.filename
                if args.ajudar_encoding and not (info.flag_bits & 0x800):
                    try:
                        nome = nome.encode("cp437").decode("utf-8")
                    except (UnicodeDecodeError, UnicodeEncodeError):
                        pass
                dest = os.path.join(tmp_dir, nome)
                os.makedirs(os.path.dirname(dest), exist_ok=True)
                if not info.is_dir():
                    with zf.open(info) as src, open(dest, "wb") as dst:
                        dst.write(src.read())
        path = tmp_dir

    existing = load_existing_names()

    notas = list(iter_vault(path))
    print(f"# Relatório de análise: {args.pasta}")
    print(f"Notas encontradas: {len(notas)}\n")

    por_pasta = collections.Counter()
    prop_ausente = collections.Counter()
    prop_antiga = []
    tipo_fora = []
    nivel_fora = []
    tags_inline = []
    links_quebrados = []
    colisoes = []
    aliases_conflito = []
    sem_num = []
    candidatos_dup = []
    tipos_vistos = collections.Counter()
    niveis_vistos = collections.Counter()
    has_canvas = []
    has_template = []
    has_anexo = []
    all_names_vault = {}

    for p in notas:
        rel = os.path.relpath(p, path).replace(os.sep, "/")
        pasta = rel.split("/")[0]
        por_pasta[pasta] += 1
        base = os.path.basename(p)[:-3]
        all_names_vault[norm(base)] = base
        if not re.match(r"^\d\d - ", pasta) and pasta != "00 - Início":
            sem_num.append(pasta)

        text = open(p, encoding="utf-8").read()
        m = FM.match(text)
        if not m:
            prop_ausente["(sem frontmatter)"] += 1
            continue
        try:
            y = yaml.safe_load(m.group(1)) or {}
        except yaml.YAMLError:
            prop_ausente["(YAML inválido)"] += 1
            continue

        for k in ("titulo", "tipo", "nivel", "tags"):
            if y.get(k) in (None, "", []):
                prop_ausente[k] += 1
        for k in PROPS_ANTIGAS & set(y):
            prop_antiga.append(f"{rel}: '{k}'")
        tp = str(y.get("tipo", ""))
        nv = str(y.get("nivel", ""))
        tipos_vistos[tp] += 1
        niveis_vistos[nv] += 1
        if tp and tp not in TIPOS_OK:
            tipo_fora.append(f"{rel}: '{tp}'")
        if nv and nv not in NIVEIS_OK:
            nivel_fora.append(f"{rel}: '{nv}'")

        body = text[m.end():]
        fence = False
        for line in body.split("\n"):
            if line.startswith("```"):
                fence = not fence
            s = line.strip()
            if not fence and s.startswith("#") and not s.startswith("# ") \
                    and TAGLINE.match(s) and "#flashcards" not in s:
                tags_inline.append(rel)
                break

        # links quebrados internos
        clean = re.sub(r"```.*?```|`[^`\n]*`", "", body, flags=re.S)
        vault_names = set(all_names_vault)
        for lm in WL.finditer(clean):
            tgt = norm(lm.group(1).strip().rstrip("\\"))
            if tgt and tgt not in vault_names:
                links_quebrados.append(f"{rel}: [[{lm.group(1).strip()}]]")

        # colisões com vault principal
        nn = norm(base)
        if nn in existing:
            colisoes.append(f"{base}  ←→  {existing[nn][0]} ({existing[nn][1]})")

        # aliases em conflito
        for a in (y.get("aliases") or []):
            an = norm(str(a))
            if an in existing and existing[an][0].lower() != base.lower():
                aliases_conflito.append(f"alias '{a}' em {rel} conflita com {existing[an]}")

    # canvases/templates/anexos
    for dp, dn, fn in os.walk(path):
        for f in fn:
            if f.endswith(".canvas"):
                has_canvas.append(os.path.relpath(os.path.join(dp, f), path))
            elif f.startswith("Template"):
                has_template.append(f)
            elif re.search(r"\.(png|jpg|gif|pdf|svg|base)$", f, re.I):
                has_anexo.append(f)

    # candidatos a duplicado
    for nn, base in all_names_vault.items():
        for en, (ename, emat) in existing.items():
            s = similar(base, ename)
            if s >= 0.75 and nn != en:
                candidatos_dup.append((s, base, ename, emat))
    candidatos_dup.sort(reverse=True)

    # Impressão
    print("## Distribuição por pasta")
    for pasta, n in sorted(por_pasta.items()):
        flag = "" if re.match(r"^\d\d - ", pasta) or pasta == "00 - Início" else " ⚠ sem prefixo NN"
        print(f"  {pasta}: {n} notas{flag}")

    print(f"\n## Tipos encontrados: {dict(tipos_vistos.most_common())}")
    print(f"## Níveis encontrados: {dict(niveis_vistos.most_common())}")

    secao("Propriedades ausentes (contagem)", [f"{k}: {v}" for k, v in prop_ausente.items()])
    secao("Propriedades com nome antigo", prop_antiga)
    secao("Tipo fora do vocabulário", tipo_fora)
    secao("Nível fora do vocabulário", nivel_fora)
    secao("Tags inline no corpo", tags_inline)
    secao("Links quebrados internos", links_quebrados)
    secao("Colisões com vault principal (sem maiúsculas/acentos)", colisoes)
    secao("Aliases em conflito", aliases_conflito)
    secao("Pastas sem prefixo NN", list(dict.fromkeys(sem_num)))
    secao("Canvases presentes", has_canvas)
    secao("Templates presentes", has_template)
    secao("Anexos/imagens presentes", has_anexo)

    print(f"\n### Candidatos a conceito duplicado (similaridade ≥ 0.75, máx. 15)")
    if candidatos_dup:
        print(f"  {'Sim':>5}  {'Nome novo':<35}  {'Nome existente':<35}  Material")
        for s, novo, ex, mat in candidatos_dup[:15]:
            print(f"  {s:>4.0%}  {novo:<35}  {ex:<35}  {mat}")
    else:
        print("  Nenhum.")

    if tmp_dir:
        import shutil
        shutil.rmtree(tmp_dir)


if __name__ == "__main__":
    main()
