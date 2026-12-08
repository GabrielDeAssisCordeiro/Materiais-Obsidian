#!/usr/bin/env python3
"""Complemento da Fase 4: aplica o que o incorporar_vault.py não faz.

Lê _meta/incorporacao/<Nome>.pos.yml e, no vault já aplicado (<pasta>/), faz em ordem:
  1. achata a pasta embrulho (<pasta>/<embrulho>/* sobe um nível);
  2. move templates para Templates/ da raiz;
  3. move notas descartadas para <descartados_destino>/ (nada é apagado);
  4. renomeia notas (links, titulo e H1 reescritos; nome antigo vira alias se não conflitar)
     e ajusta o tipo de notas indicadas em `tipos` (ex.: Trilha -> trilha, Índice -> indice);
  5. reescreve links para MOCs/descartadas (null = remove o link e mantém o texto);
  6. remove aliases e tags indicados (e aliases de notas existentes, se listados);
  7. move canvases para Anexos/ e reescreve os caminhos de arquivo;
  8. (opcional, --ligar) acrescenta "Veja também" nos dois lados dos duplicados "ligar".
No fim confere links, aliases e canvases. É idempotente: rodar de novo não repete nada.

Uso:
  python scripts/pos_incorporacao.py _meta/incorporacao/Git-GitHub.pos.yml            # dry-run em cópia
  python scripts/pos_incorporacao.py _meta/incorporacao/Git-GitHub.pos.yml --aplicar [--ligar]
"""
import argparse
import json
import os
import re
import shutil
import sys
import tempfile
import unicodedata

import yaml

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
FM = re.compile(r"\A---\n(.*?)\n---\n", re.S)
WL = re.compile(r"\[\[([^\]|#\\]+)(#[^\]|\\]*)?(\\?\|[^\]]*)?\]\]")
FENCE = re.compile(r"^\s*(`{3,}|~{3,})")
IGNORAR = {".git", ".github", ".obsidian", ".trash", "_entrada", "_meta", "scripts"}


def norm(s):
    return re.sub(r"[^a-z0-9]", "",
                  unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower())


def lk(s):
    return unicodedata.normalize("NFC", s).casefold().strip()


def ler(p):
    with open(p, encoding="utf-8-sig", newline="") as f:
        t = f.read()
    nl = "\r\n" if "\r\n" in t else "\n"
    return t.replace("\r\n", "\n"), nl


def gravar(p, t, nl):
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(t.replace("\n", nl))


def split_fm(t):
    m = FM.match(t)
    if not m:
        return None, t
    try:
        y = yaml.safe_load(m.group(1)) or {}
    except yaml.YAMLError:
        return None, t
    return (y if isinstance(y, dict) else None), t[m.end():]


def fm_to_str(y):
    """Mesmo formato que o incorporar_vault.py grava."""
    lines = ["---"]
    for k in ("titulo", "aliases", "tags", "tipo", "nivel", "criado", "relacionados"):
        if k not in y:
            continue
        v = y[k]
        if isinstance(v, list):
            if not v:
                lines.append(f"{k}: []")
            else:
                lines.append(f"{k}:")
                lines += [f"  - {json.dumps(i, ensure_ascii=False)}" for i in v]
        elif v is not None:
            lines.append(f"{k}: {json.dumps(v, ensure_ascii=False)}")
    lines += ["---", ""]
    return "\n".join(lines)


def mascarar(t):
    blocos = []
    def m(mm):
        blocos.append(mm.group(0))
        return "\x00%d\x00" % (len(blocos) - 1)
    return re.sub(r"```.*?```|`[^`\n]*`", m, t, flags=re.S), blocos


def desmascarar(t, blocos):
    return re.sub(r"\x00(\d+)\x00", lambda m: blocos[int(m.group(1))], t)


def reescrever_links(texto, mapa):
    """mapa: lk(nome antigo) -> nome novo | None (remover link, manter texto)."""
    tm, blocos = mascarar(texto)
    def rep(m):
        alvo, ancora, alias = m.group(1).strip(), m.group(2) or "", m.group(3) or ""
        prefixo, _, nome = alvo.rpartition("/")
        chave = lk(nome[:-3] if nome.lower().endswith(".md") else nome)
        if chave not in mapa:
            return m.group(0)
        novo = mapa[chave]
        if novo is None:
            return alias.lstrip("\\|") if alias else nome
        return "[[" + (prefixo + "/" if prefixo else "") + novo + ancora + alias + "]]"
    return desmascarar(WL.sub(rep, tm), blocos)


def todas_notas(base):
    for dp, dn, fn in os.walk(base):
        dn[:] = sorted(d for d in dn if d not in IGNORAR)
        for f in sorted(fn):
            if f.endswith(".md"):
                yield os.path.join(dp, f)


def indice_stem(base):
    idx = {}
    for p in todas_notas(base):
        idx.setdefault(lk(os.path.basename(p)[:-3]), []).append(p)
    return idx


def rel(root, p):
    return os.path.relpath(p, root).replace(os.sep, "/")


class Plano:
    def __init__(self, root, cfg, log):
        self.root, self.cfg, self.log = root, cfg, log
        self.pasta = os.path.join(root, cfg["pasta"])
        self.erros, self.avisos = [], []
        self.link_map = {}
        self.finais = {}    # nome atual -> nome final
        self.templates_movidos = []

    # 1
    def achatar(self):
        emb = os.path.join(self.pasta, self.cfg.get("embrulho", ""))
        if not self.cfg.get("embrulho") or not os.path.isdir(emb):
            self.log("1. Pasta embrulho: já achatada")
            return
        for nome in sorted(os.listdir(emb)):
            dst = os.path.join(self.pasta, nome)
            if os.path.exists(dst):
                self.erros.append(f"achatar: {nome} já existe em {self.cfg['pasta']}/")
                continue
            shutil.move(os.path.join(emb, nome), dst)
        if not os.listdir(emb):
            os.rmdir(emb)
        self.log(f"1. Pasta embrulho achatada ({self.cfg['embrulho']})")

    # 2
    def mover_templates(self):
        tdir = os.path.join(self.pasta, self.cfg.get("templates_pasta", "Templates"))
        if not os.path.isdir(tdir):
            self.log("2. Templates: nada a mover")
            return
        destino = os.path.join(self.root, "Templates")
        os.makedirs(destino, exist_ok=True)
        descartar = {d for d in self.cfg.get("descartar", [])}
        n = 0
        for f in sorted(os.listdir(tdir)):
            if rel(self.pasta, os.path.join(tdir, f)) in descartar:
                continue
            ren_t = self.cfg.get("templates_renomear") or {}
            f_novo = ren_t.get(f[:-3], f[:-3]) + f[-3:] if f.endswith(".md") else f
            if f_novo != f:
                self.link_map[lk(f[:-3])] = f_novo[:-3]
            dst = os.path.join(destino, f_novo)
            if os.path.exists(dst):
                self.erros.append(f"templates: {f_novo} já existe em Templates/")
                continue
            shutil.move(os.path.join(tdir, f), dst)
            self.templates_movidos.append(dst)
            n += 1
        self.log(f"2. Templates movidos para Templates/: {n}")

    # 3
    def descartar(self):
        dest_base = os.path.join(self.root, self.cfg.get("descartados_destino", "_entrada/descartados"))
        n = 0
        for r in self.cfg.get("descartar", []):
            p = os.path.join(self.pasta, r)
            if not os.path.exists(p):
                continue
            dst = os.path.join(dest_base, r)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            if os.path.exists(dst):
                os.remove(dst)
            shutil.move(p, dst)
            n += 1
        tdir = os.path.join(self.pasta, self.cfg.get("templates_pasta", "Templates"))
        if os.path.isdir(tdir) and not os.listdir(tdir):
            os.rmdir(tdir)
        self.log(f"3. Notas descartadas movidas para {self.cfg.get('descartados_destino')}: {n}")

    def nomes_e_aliases_do_repo(self, excluir=None):
        nomes, aliases = {}, {}
        for p in todas_notas(self.root):
            if p == excluir:
                continue
            nomes.setdefault(norm(os.path.basename(p)[:-3]), p)
            t, _ = ler(p)
            y, _ = split_fm(t)
            for a in ((y or {}).get("aliases") or []):
                aliases.setdefault(norm(str(a)), p)
        return nomes, aliases

    # 4
    def renomear(self):
        idx = indice_stem(self.pasta)
        ren = self.cfg.get("renomear", {})
        feitos = 0
        for antigo, novo in ren.items():
            self.finais[antigo] = novo
            self.finais[novo] = novo
            self.link_map[lk(antigo)] = novo
            cand = idx.get(lk(antigo), [])
            if not cand:
                if lk(novo) in idx:
                    continue  # já renomeada antes
                self.avisos.append(f"renomear: nota '{antigo}' não encontrada")
                continue
            if len(cand) > 1:
                self.erros.append(f"renomear: '{antigo}' ambígua: {[rel(self.root, c) for c in cand]}")
                continue
            p = cand[0]
            nomes, _ = self.nomes_e_aliases_do_repo(excluir=p)
            if norm(novo) in nomes:
                self.erros.append(f"renomear: '{novo}' já existe em {rel(self.root, nomes[norm(novo)])}")
                continue
            novo_p = os.path.join(os.path.dirname(p), novo + ".md")
            shutil.move(p, novo_p)
            t, nl = ler(novo_p)
            y, corpo = split_fm(t)
            if y is not None:
                tit_antigo = re.sub(r"^[^\w(\[`\"']+", "", antigo).strip()
                if self.cfg.get("renomear_forca_titulo") or str(y.get("titulo", "")).strip() == tit_antigo:
                    y["titulo"] = novo
                    corpo = trocar_h1(corpo, novo)
                _, ali = self.nomes_e_aliases_do_repo(excluir=novo_p)
                nom, _ = self.nomes_e_aliases_do_repo(excluir=novo_p)
                if norm(antigo) in nom or norm(antigo) in ali:
                    self.avisos.append(f"alias '{antigo}' não adicionado em '{novo}' (conflita)")
                elif antigo not in (y.get("aliases") or []):
                    y["aliases"] = list(y.get("aliases") or []) + [antigo]
                gravar(novo_p, fm_to_str(y) + corpo, nl)
            feitos += 1
        self.log(f"4. Notas renomeadas: {feitos}")

    # 4b
    def tipos(self):
        n = 0
        idx = indice_stem(self.pasta)
        for nome, tipo in (self.cfg.get("tipos") or {}).items():
            cand = idx.get(lk(nome))
            if not cand:
                self.avisos.append(f"tipos: nota '{nome}' não encontrada")
                continue
            t, nl = ler(cand[0])
            y, corpo = split_fm(t)
            if y is not None and y.get("tipo") != tipo:
                y["tipo"] = tipo
                gravar(cand[0], fm_to_str(y) + corpo, nl)
                n += 1
        self.log(f"4b. Notas com tipo ajustado: {n}")

    # 5
    def reescrever(self):
        for k, v in (self.cfg.get("links") or {}).items():
            self.link_map[lk(k)] = v
        alvos = list(todas_notas(self.pasta)) + [p for p in self.templates_movidos if p.endswith(".md")]
        n = 0
        for p in alvos:
            t, nl = ler(p)
            y, corpo = split_fm(t)
            corpo2 = reescrever_links(corpo, self.link_map)
            y2 = y
            if y is not None and y.get("relacionados"):
                novos = []
                for item in y["relacionados"]:
                    r = reescrever_links(str(item), self.link_map)
                    if "[[" in str(item) and "[[" not in r:
                        continue  # link removido: apaga o item
                    if r not in novos:
                        novos.append(r)
                if novos != list(y["relacionados"]):
                    y2 = dict(y)
                    y2["relacionados"] = novos
            if corpo2 != corpo or y2 is not y:
                gravar(p, (fm_to_str(y2) if y2 is not None else "") + corpo2 if y is not None else corpo2, nl)
                n += 1
        self.log(f"5. Notas com links reescritos: {n}")

    # 6
    def aliases_e_tags(self):
        idx = indice_stem(self.pasta)
        removidos = 0
        for item in self.cfg.get("aliases_remover", []):
            nome = item["nota"]
            nome = self.finais.get(nome, nome)
            cand = idx.get(lk(nome)) or idx.get(lk(item["nota"]))
            if not cand:
                # o nome pode ter mudado por renomear(); procurar pelo arquivo atual
                cand = indice_stem(self.pasta).get(lk(nome))
            if not cand:
                self.avisos.append(f"aliases: nota '{item['nota']}' não encontrada")
                continue
            p = cand[0]
            t, nl = ler(p)
            y, corpo = split_fm(t)
            if y is None:
                continue
            ali = [a for a in (y.get("aliases") or [])]
            novos = [a for a in ali if lk(str(a)) != lk(item["alias"])]
            if len(novos) != len(ali):
                y["aliases"] = novos
                gravar(p, fm_to_str(y) + corpo, nl)
                removidos += 1
        self.log(f"6. Aliases removidos de notas novas: {removidos}")
        tr = {lk(x) for x in (self.cfg.get("tags_remover") or [])}
        n = 0
        for p in list(todas_notas(self.pasta)) + [x for x in self.templates_movidos if x.endswith(".md")]:
            t, nl = ler(p)
            y, corpo = split_fm(t)
            if y is None or not y.get("tags"):
                continue
            novas = [x for x in y["tags"] if lk(str(x)) not in tr]
            if len(novas) != len(y["tags"]):
                y["tags"] = novas
                gravar(p, fm_to_str(y) + corpo, nl)
                n += 1
        self.log(f"   Tags removidas em {n} notas")
        for item in self.cfg.get("aliases_remover_existentes", []):
            base = os.path.join(self.root, item["material"])
            cand = indice_stem(base).get(lk(item["nota"])) if os.path.isdir(base) else None
            if not cand:
                self.avisos.append(f"existente não encontrada: {item['material']}/{item['nota']}")
                continue
            if remover_alias_texto(cand[0], item["alias"]):
                self.log(f"   Alias '{item['alias']}' removido de {rel(self.root, cand[0])}")

    # 7
    def canvases(self):
        destino = os.path.join(self.root, self.cfg.get("canvas_destino", "Anexos"))
        os.makedirs(destino, exist_ok=True)
        idx = indice_stem(self.pasta)
        especiais = self.cfg.get("canvas_alvos_especiais", {})
        mapa_arquivos = {}
        achados = []
        for dp, dn, fn in os.walk(self.pasta):
            for f in fn:
                if f.endswith(".canvas"):
                    achados.append(os.path.join(dp, f))
        for p in achados:
            dst = os.path.join(destino, os.path.basename(p))
            if os.path.exists(dst):
                self.erros.append(f"canvas: {rel(self.root, dst)} já existe")
                continue
            shutil.move(p, dst)
            mapa_arquivos[dst] = True
        canv = [os.path.join(destino, f) for f in os.listdir(destino) if f.endswith(".canvas")]
        n = 0
        for p in canv:
            if p not in mapa_arquivos and not any(
                    os.path.basename(p) == os.path.basename(a) for a in achados):
                continue
            t, nl = ler(p)
            try:
                d = json.loads(t)
            except ValueError:
                self.erros.append(f"canvas inválido: {rel(self.root, p)}")
                continue
            mudou = False
            for no in d.get("nodes", []):
                if no.get("type") == "file" and no.get("file"):
                    novo = self.resolver_arquivo(no["file"], idx, especiais)
                    if novo and novo != no["file"]:
                        no["file"] = novo
                        mudou = True
                elif no.get("type") == "text" and no.get("text"):
                    t2 = reescrever_links(no["text"], self.link_map)
                    if t2 != no["text"]:
                        no["text"] = t2
                        mudou = True
            if mudou:
                ind = 2 if t.startswith("{\n  ") else ("\t" if t.startswith("{\n\t") else None)
                gravar(p, json.dumps(d, ensure_ascii=False, indent=ind) + ("\n" if t.endswith("\n") else ""), nl)
                n += 1
        self.log(f"7. Canvases movidos: {len(achados)}; com caminhos reescritos: {n}")

    def resolver_arquivo(self, caminho, idx, especiais):
        if caminho in especiais:
            return especiais[caminho]
        if caminho.startswith(self.cfg["pasta"] + "/"):
            return caminho
        base = caminho.rsplit("/", 1)[-1]
        stem = base[:-3] if base.lower().endswith(".md") else base
        stem = self.finais.get(stem, stem)
        cand = idx.get(lk(stem))
        if not cand:
            self.avisos.append(f"canvas: alvo não encontrado '{caminho}'")
            return None
        return rel(self.root, cand[0])

    # 8
    def ligar(self):
        n = 0
        idx_nova = indice_stem(self.pasta)
        for item in self.cfg.get("ligar", []):
            nova = idx_nova.get(lk(item["nova"]))
            base = os.path.join(self.root, item["material"])
            ex = indice_stem(base).get(lk(item["existente"])) if os.path.isdir(base) else None
            if not nova or not ex:
                self.avisos.append(f"ligar: par não encontrado {item['nova']} <-> {item['material']}/{item['existente']}")
                continue
            n += adicionar_veja_tambem(nova[0], item["existente"])
            n += adicionar_veja_tambem(ex[0], item["nova"])
        self.log(f"8. 'Veja também' acrescentados: {n}")

    # verificação
    def verificar(self):
        nomes, aliases_por_nota = {}, {}
        for p in todas_notas(self.root):
            t, _ = ler(p)
            y, _ = split_fm(t)
            nomes.setdefault(lk(os.path.basename(p)[:-3]), []).append(p)
            for a in ((y or {}).get("aliases") or []):
                aliases_por_nota.setdefault(lk(str(a)), []).append(p)
        outros = set()
        for dp, dn, fn in os.walk(self.root):
            dn[:] = [d for d in dn if d not in IGNORAR]
            for f in fn:
                if not f.endswith(".md"):
                    outros.add(lk(f))
        quebrados, canv_ruins = [], []
        alvos = list(todas_notas(self.pasta)) + [p for p in self.templates_movidos if p.endswith(".md")]
        for p in alvos:
            t, _ = ler(p)
            tm, _b = mascarar(t)
            for m in WL.finditer(tm):
                nome = m.group(1).strip().rsplit("/", 1)[-1]
                k = lk(nome[:-3] if nome.lower().endswith(".md") else nome)
                if k not in nomes and k not in aliases_por_nota and lk(nome) not in outros:
                    quebrados.append(f"{rel(self.root, p)}: [[{m.group(1).strip()}]]")
        for dp, dn, fn in os.walk(os.path.join(self.root, self.cfg.get("canvas_destino", "Anexos"))):
            for f in fn:
                if f.endswith(".canvas"):
                    t, _ = ler(os.path.join(dp, f))
                    try:
                        d = json.loads(t)
                    except ValueError:
                        continue
                    for no in d.get("nodes", []):
                        if no.get("type") == "file" and not os.path.exists(os.path.join(self.root, no["file"])):
                            canv_ruins.append(f"{f}: {no['file']}")
        dup = []
        for a, lst in aliases_por_nota.items():
            if len(set(lst)) > 1:
                dup.append(f"alias repetido '{a}': " + "; ".join(sorted(rel(self.root, x) for x in set(lst))))
            for outra in nomes.get(a, []):
                if outra not in lst:
                    dup.append(f"alias '{a}' coincide com o nome de {rel(self.root, outra)}")
        estrut = []
        ini = os.path.join(self.pasta, "00 - Início")
        if not os.path.isdir(ini):
            estrut.append(f"falta {self.cfg['pasta']}/00 - Início")
        else:
            notas = sorted(f for f in os.listdir(ini) if f.endswith(".md"))
            rot = self.cfg.get("rotulo", "Git e GitHub")
            esperado = {f"Home - {rot}.md", f"Índice - {rot}.md", f"Trilha de aprendizado - {rot}.md"}
            if set(notas) != esperado:
                estrut.append(f"00 - Início tem {notas}")
        return quebrados, canv_ruins, dup, estrut


def trocar_h1(corpo, novo):
    linhas, fence = corpo.split("\n"), None
    for i, l in enumerate(linhas):
        f = FENCE.match(l)
        if f:
            fence = f.group(1)[0] * 3 if fence is None else (None if l.strip().startswith(fence) else fence)
            continue
        if fence is None and re.match(r"^# ", l):
            linhas[i] = "# " + novo
            break
    return "\n".join(linhas)


def remover_alias_texto(p, alias):
    """Remove um alias de nota existente editando só o texto (preserva o resto do arquivo)."""
    t, nl = ler(p)
    m = FM.match(t)
    if not m:
        return False
    fm = m.group(1)
    novo = fm
    alvo = lk(alias)
    # lista em bloco
    linhas = fm.split("\n")
    saida, dentro = [], False
    for l in linhas:
        if re.match(r"^aliases:\s*$", l):
            dentro = True
            saida.append(l)
            continue
        if dentro and re.match(r"^\s*-\s", l):
            v = re.sub(r"^\s*-\s*", "", l).strip().strip("\"'")
            if lk(v) == alvo:
                continue
        elif dentro and not re.match(r"^\s*-\s", l):
            dentro = False
        saida.append(l)
    novo = "\n".join(saida)
    # lista inline
    def inline(mm):
        itens = [x.strip() for x in re.split(r",(?=(?:[^\"']*[\"'][^\"']*[\"'])*[^\"']*$)", mm.group(1)) if x.strip()]
        itens = [x for x in itens if lk(x.strip("\"'")) != alvo]
        return "aliases: [" + ", ".join(itens) + "]"
    novo = re.sub(r"^aliases:\s*\[(.*)\]\s*$", inline, novo, flags=re.M)
    if novo == fm:
        return False
    gravar(p, "---\n" + novo + "\n---\n" + t[m.end():], nl)
    return True


def adicionar_veja_tambem(p, alvo):
    t, nl = ler(p)
    link = f"[[{alvo}]]"
    if link in t:
        return 0
    linhas = t.split("\n")
    ini = next((i for i, l in enumerate(linhas) if re.match(r"^##\s+Veja também\s*$", l)), None)
    if ini is None:
        corpo = t.rstrip("\n") + f"\n\n## Veja também\n\n- {link}\n"
    else:
        fim = next((i for i in range(ini + 1, len(linhas)) if re.match(r"^##?\s", linhas[i])), len(linhas))
        pos = fim
        while pos > ini + 1 and linhas[pos - 1].strip() == "":
            pos -= 1
        linhas.insert(pos, f"- {link}")
        corpo = "\n".join(linhas)
    gravar(p, corpo, nl)
    return 1


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("config", metavar="ARQUIVO.pos.yml")
    ap.add_argument("--aplicar", action="store_true", help="altera o repositório (sem isso, roda em cópia temporária)")
    ap.add_argument("--ligar", action="store_true", help="acrescenta 'Veja também' nos duplicados 'ligar' (edita notas de outros materiais)")
    args = ap.parse_args()
    cfg = yaml.safe_load(open(args.config, encoding="utf-8").read())

    tmp = None
    if args.aplicar:
        root = ROOT
        print("MODO: APLICAR no repositório")
    else:
        tmp = tempfile.mkdtemp()
        root = os.path.join(tmp, "repo")
        shutil.copytree(ROOT, root, ignore=shutil.ignore_patterns(".git", "_entrada", ".obsidian", "node_modules"))
        print("MODO: dry-run (cópia temporária; nada foi alterado)")

    plano = Plano(root, cfg, print)
    plano.achatar()
    plano.mover_templates()
    plano.descartar()
    plano.renomear()
    plano.tipos()
    plano.reescrever()
    plano.aliases_e_tags()
    plano.canvases()
    if args.ligar:
        plano.ligar()
    else:
        print("8. 'Veja também' dos duplicados: não executado (use --ligar)")
    quebrados, canv, dup, estrut = plano.verificar()

    print("\n== Verificação ==")
    for titulo, lst in (("Estrutura", estrut), ("Links quebrados", quebrados),
                        ("Arquivos inexistentes em canvases", canv), ("Aliases", dup),
                        ("Erros", plano.erros), ("Avisos", plano.avisos)):
        print(f"{titulo}: {len(lst)}")
        for x in lst[:15]:
            print("  ", x)
        if len(lst) > 15:
            print(f"   … e mais {len(lst) - 15}")
    if tmp:
        shutil.rmtree(tmp, ignore_errors=True)
        print("\nDry-run concluído. Rode com --aplicar para alterar o repositório e depois python scripts/validate_vault.py.")
    else:
        print("\nAplicado. Rode: python scripts/validate_vault.py")
    sys.exit(1 if (quebrados or canv or dup or estrut or plano.erros) else 0)


if __name__ == "__main__":
    main()
