#!/usr/bin/env python3
"""Analisa um vault novo antes de incorporá-lo (Fase 2 do procedimento).

Produz relatório curto: contagens, problemas e candidatos a duplicado.
Não altera nada.

Uso:
  python scripts/analisar_vault_novo.py _entrada/Nome/ [--ajudar-encoding]
  python scripts/analisar_vault_novo.py arquivo.zip --ajudar-encoding
  --ajudar-encoding  tenta decodificar nomes cp437→utf-8 (zips sem marca UTF-8)

Correções em relação à versão anterior:
  * Links: a checagem rodava durante a leitura e só conhecia as notas já lidas, então
    quase todo link para uma nota lida depois aparecia como quebrado. Agora lê tudo
    primeiro e confere depois. Também aceita alias, canvas/anexos, caminho com pasta,
    e separa "links para o vault principal" de links realmente quebrados.
  * Duplicados: a similaridade contava letras soltas ("git init" x "tracing" dava 100%).
    Agora usa difflib.SequenceMatcher sobre o nome normalizado, ignora "O que é" no começo
    e não compara MOC/Projeto/Laboratório/Template/Exercícios (nomes estruturais).
  * Aliases: compara também com os aliases das notas do vault principal e entre as
    próprias notas novas.
  * Pasta embrulho: se o zip tiver uma única pasta na raiz, o relatório desce nela.
  * Novo: wikilinks ambíguos, tags não textuais (ex.: `on` lido como booleano),
    nomes com mojibake e arquivos que não são UTF-8.
"""
import argparse
import collections
import difflib
import os
import re
import sys
import unicodedata
import zipfile

import yaml

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
FM = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n", re.S)
WL = re.compile(r"\[\[([^\]|#]+)(#[^\]|]*)?(\|[^\]]*)?\]\]")
SKIP = {".obsidian", ".trash", ".git"}
SKIP_EXISTENTE = {".obsidian", ".trash", ".git", ".github", "scripts", "_meta", "_entrada"}
PASTAS_ESPECIAIS = {"Anexos", "Templates"}
TIPOS_OK = {"conceito", "ferramenta", "procedimento", "referencia", "projeto",
            "solucao", "exercicio", "cheatsheet", "comparacao", "laboratorio",
            "revisao", "checklist", "moc", "indice", "trilha", "guia", "plugin",
            "plugin-core", "tipo-de-sandbox", "padrao", "playbook", "laboratorio",
            "template", "área", "area", "sinalizador", "tipo-de-dado"}
NIVEIS_OK = {"iniciante", "intermediario", "avancado", "todos"}
PROPS_ANTIGAS = {"title", "título", "level", "nível", "status", "data"}
TAGLINE = re.compile(r"^#[A-Za-z][\w/-]*(?:\s+#[A-Za-z][\w/-]*)*$")
EXEMPLOS = 5
LIMIAR_DUP = 0.75
MIN_PREFIXO = 8


def norm(s):
    """Chave sem maiúsculas, acentos e pontuação (colisões e duplicados)."""
    return re.sub(r"[^a-z0-9]", "",
                  unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower())


def lk(s):
    """Chave de resolução de link: como o Obsidian, só ignora caixa e normaliza Unicode."""
    return unicodedata.normalize("NFC", s).casefold().strip()


LEAD_IN = re.compile(r"^(o que (é|são|sao)|introdução (a|ao|à)|visão geral (de|do|da))\s+", re.I)
TIPO_ESTRUTURAL = re.compile(r"^(MOC\b|Projeto \d|Laboratório \d|Template\b|Quiz\b|Flashcards\b|FAQ\b|"
                             r"Roteiro\b|Exercícios\b)", re.I)


def similar(a, b):
    """Similaridade 0-1 entre nomes: iguais após normalizar = 1; prefixo longo = 0,8; senão SequenceMatcher."""
    la, lb = norm(LEAD_IN.sub("", a)), norm(LEAD_IN.sub("", b))
    if not la or not lb:
        return 0.0
    if la == lb:
        return 1.0
    curto, longo = (la, lb) if len(la) <= len(lb) else (lb, la)
    if len(curto) >= MIN_PREFIXO and longo.startswith(curto):
        return 0.8
    sm = difflib.SequenceMatcher(None, la, lb, autojunk=False)
    if sm.real_quick_ratio() < LIMIAR_DUP or sm.quick_ratio() < LIMIAR_DUP:
        return 0.0
    return sm.ratio()


def ler_texto(p):
    with open(p, encoding="utf-8-sig") as f:
        return f.read()


def parse_fm(text):
    m = FM.match(text)
    if not m:
        return None, text, None
    try:
        y = yaml.safe_load(m.group(1)) or {}
        if not isinstance(y, dict):
            y = {}
    except yaml.YAMLError:
        return None, text[m.end():], "yaml"
    return y, text[m.end():], None


def lista_aliases(y):
    a = (y or {}).get("aliases")
    if isinstance(a, str):
        a = [a]
    return [str(x) for x in (a or []) if x is not None]


def carregar_existente():
    """Notas do vault principal: nomes (sem caixa/acento) e aliases."""
    nomes, aliases, nomes_lk = {}, {}, set()
    for dp, dn, fn in os.walk(ROOT):
        dn[:] = sorted(d for d in dn if d not in SKIP_EXISTENTE)
        rel_dir = dp[len(ROOT) + 1:]
        mat = rel_dir.split(os.sep)[0] if rel_dir else "(raiz)"
        for f in fn:
            if not f.endswith(".md") or (f == "README.md" and not rel_dir):
                continue
            base = f[:-3]
            nomes[norm(base)] = (base, mat)
            nomes_lk.add(lk(base))
            try:
                with open(os.path.join(dp, f), encoding="utf-8-sig") as fh:
                    cabecalho = fh.read(6000)
                y, _, _ = parse_fm(cabecalho)
            except (OSError, UnicodeDecodeError):
                y = None
            for a in lista_aliases(y):
                aliases.setdefault(norm(a), (a, base, mat))
                nomes_lk.add(lk(a))
    return nomes, aliases, nomes_lk


def descer_embrulho(path):
    """Se a raiz tiver uma única pasta e nenhuma nota, desce nela."""
    desceu = []
    while True:
        try:
            itens = [e for e in os.listdir(path) if e not in SKIP and not e.startswith(".")]
        except OSError:
            break
        pastas = [e for e in itens if os.path.isdir(os.path.join(path, e))]
        arqs = [e for e in itens if not os.path.isdir(os.path.join(path, e))]
        if len(pastas) == 1 and not any(a.endswith((".md", ".canvas")) for a in arqs):
            path = os.path.join(path, pastas[0])
            desceu.append(pastas[0])
        else:
            break
    return path, desceu


def iter_arquivos(path):
    for dp, dn, fn in os.walk(path):
        dn[:] = sorted(d for d in dn if d not in SKIP)
        for f in sorted(fn):
            yield os.path.join(dp, f)


def secao(title, items, maximo=EXEMPLOS):
    if not items:
        return
    print(f"\n### {title} ({len(items)})")
    for item in items[:maximo]:
        print(f"  {item}")
    if len(items) > maximo:
        print(f"  … e mais {len(items) - maximo}")


def extrair_zip(path, ajudar_encoding):
    import tempfile
    tmp_dir = tempfile.mkdtemp()
    with zipfile.ZipFile(path) as zf:
        for info in zf.infolist():
            nome = info.filename
            if ajudar_encoding and not (info.flag_bits & 0x800):
                try:
                    nome = nome.encode("cp437").decode("utf-8")
                except (UnicodeDecodeError, UnicodeEncodeError):
                    pass
            dest = os.path.join(tmp_dir, nome)
            os.makedirs(os.path.dirname(dest) if not info.is_dir() else dest, exist_ok=True)
            if not info.is_dir():
                with zf.open(info) as src, open(dest, "wb") as dst:
                    dst.write(src.read())
    return tmp_dir


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pasta", metavar="PASTA",
                    help="caminho da pasta ou zip do vault a analisar")
    ap.add_argument("--ajudar-encoding", action="store_true",
                    help="tenta decodificar nomes cp437→utf-8")
    args = ap.parse_args()

    path = args.pasta
    tmp_dir = None
    if path.lower().endswith(".zip"):
        tmp_dir = extrair_zip(path, args.ajudar_encoding)
        path = tmp_dir
    path, desceu = descer_embrulho(path)

    nomes_exist, aliases_exist, exist_lk = carregar_existente()

    # ---------- Passo 1: ler tudo ----------
    arquivos = list(iter_arquivos(path))
    registros = []          # (rel, base, y, text, erro_fm)
    nao_utf8 = []
    outros = []             # canvases, imagens, etc.
    nomes_suspeitos = []
    for p in arquivos:
        rel = os.path.relpath(p, path).replace(os.sep, "/")
        if re.search(r"Ã.|â€|ðŸ", rel):
            nomes_suspeitos.append(rel)
        if p.endswith(".md"):
            try:
                text = ler_texto(p)
            except UnicodeDecodeError:
                nao_utf8.append(rel)
                continue
            y, body, erro = parse_fm(text)
            registros.append((rel, os.path.basename(p)[:-3], y, text, erro))
        else:
            outros.append(rel)

    nomes_novos = collections.defaultdict(list)     # lk(nome) -> [rel]
    aliases_novos = collections.defaultdict(list)   # lk(alias) -> [rel]
    for rel, base, y, _t, _e in registros:
        nomes_novos[lk(base)].append(rel)
        for a in lista_aliases(y):
            aliases_novos[lk(a)].append(rel)
    outros_lk = {lk(os.path.basename(r)) for r in outros}

    # ---------- Passo 2: checagens ----------
    por_pasta = collections.Counter()
    prop_ausente = collections.Counter()
    prop_antiga, tipo_fora, nivel_fora, tags_inline = [], [], [], []
    tags_nao_texto = []
    links_quebrados, links_ambiguos = [], []
    links_principal = collections.Counter()
    colisoes, aliases_conflito, sem_num = [], [], []
    tipos_vistos, niveis_vistos = collections.Counter(), collections.Counter()
    total_links = 0
    all_names_vault = {}
    por_alias_norm = collections.defaultdict(list)

    for rel, base, y, text, erro in registros:
        partes = rel.split("/")
        pasta = partes[0] if len(partes) > 1 else "(raiz)"
        por_pasta[pasta] += 1
        all_names_vault[norm(base)] = base
        if pasta != "(raiz)" and pasta not in PASTAS_ESPECIAIS and not re.match(r"^\d\d - ", pasta):
            sem_num.append(pasta)

        if y is None:
            prop_ausente["(YAML inválido)" if erro else "(sem frontmatter)"] += 1
        else:
            for k in ("titulo", "tipo", "nivel", "tags"):
                if y.get(k) in (None, "", []):
                    prop_ausente[k] += 1
            for k in PROPS_ANTIGAS & set(y):
                prop_antiga.append(f"{rel}: '{k}'")
            tp, nv = str(y.get("tipo", "")), str(y.get("nivel", ""))
            tipos_vistos[tp] += 1
            niveis_vistos[nv] += 1
            if tp and tp not in TIPOS_OK:
                tipo_fora.append(f"{rel}: '{tp}'")
            if nv and nv not in NIVEIS_OK:
                nivel_fora.append(f"{rel}: '{nv}'")
            tags = y.get("tags")
            if isinstance(tags, list):
                ruins = [t for t in tags if not isinstance(t, str)]
                if ruins:
                    tags_nao_texto.append(f"{rel}: {ruins} (ex.: `on`/`yes` viram booleano; aspas resolvem)")

        # tags inline (só no corpo)
        _, body, _ = parse_fm(text)
        fence = False
        for line in body.split("\n"):
            if line.startswith("```"):
                fence = not fence
            s = line.strip()
            if not fence and s.startswith("#") and not s.startswith("# ") \
                    and TAGLINE.match(s) and "#flashcards" not in s:
                tags_inline.append(rel)
                break

        # links (frontmatter + corpo; sem blocos de código)
        limpo = re.sub(r"```.*?```|`[^`\n]*`", "", text, flags=re.S)
        for lm in WL.finditer(limpo):
            total_links += 1
            alvo = lm.group(1).strip().rstrip("\\").strip()
            if not alvo:
                continue
            nome = alvo.split("/")[-1]
            if nome.lower().endswith(".md"):
                nome = nome[:-3]
            k = lk(nome)
            if k in nomes_novos:
                if len(nomes_novos[k]) > 1 and "/" not in alvo:
                    links_ambiguos.append(f"{rel}: [[{alvo}]] → {len(nomes_novos[k])} notas")
            elif k in outros_lk or k in aliases_novos:
                pass
            elif k in exist_lk:
                links_principal[alvo] += 1
            else:
                links_quebrados.append(f"{rel}: [[{alvo}]]")

        # colisões com o vault principal
        nn = norm(base)
        if nn in nomes_exist:
            colisoes.append(f"{base}  ←→  {nomes_exist[nn][0]} ({nomes_exist[nn][1]})")

        # aliases em conflito
        for a in lista_aliases(y):
            an = norm(a)
            if not an or an == nn:
                continue
            por_alias_norm[an].append((rel, a))
            if an in nomes_exist:
                aliases_conflito.append(f"alias '{a}' em {rel} ←→ nota '{nomes_exist[an][0]}' ({nomes_exist[an][1]})")
            elif an in aliases_exist:
                ex = aliases_exist[an]
                aliases_conflito.append(f"alias '{a}' em {rel} ←→ alias '{ex[0]}' da nota '{ex[1]}' ({ex[2]})")
            elif an in all_names_vault and all_names_vault[an] != base:
                aliases_conflito.append(f"alias '{a}' em {rel} ←→ nota nova '{all_names_vault[an]}' (interno)")
    for an, lst in por_alias_norm.items():
        if len({r for r, _ in lst}) > 1:
            aliases_conflito.append(f"alias '{lst[0][1]}' repetido nas notas novas: " + "; ".join(sorted({r for r, _ in lst})))

    # canvases / templates / anexos
    has_canvas = [r for r in outros if r.endswith(".canvas")]
    has_anexo = [r for r in outros if re.search(r"\.(png|jpg|jpeg|gif|pdf|svg|base)$", r, re.I)]
    has_template = [os.path.basename(r) for r, *_ in registros if os.path.basename(r).startswith("Template")]

    # candidatos a duplicado
    candidatos_dup = []
    for nn, base in all_names_vault.items():
        if TIPO_ESTRUTURAL.match(base):
            continue  # MOC, projeto, laboratório etc. não são conceitos duplicáveis
        for en, (ename, emat) in nomes_exist.items():
            if nn == en or TIPO_ESTRUTURAL.match(ename):
                continue
            s = similar(base, ename)
            if s >= LIMIAR_DUP:
                candidatos_dup.append((s, base, ename, emat))
    candidatos_dup.sort(key=lambda x: (-x[0], x[1]))

    # ---------- Impressão ----------
    print(f"# Relatório de análise: {args.pasta}")
    if desceu:
        print(f"Pasta embrulho ignorada: {'/'.join(desceu)}")
    print(f"Notas encontradas: {len(registros)}   Wikilinks conferidos: {total_links}\n")

    print("## Distribuição por pasta")
    for pasta, n in sorted(por_pasta.items()):
        ok = pasta == "(raiz)" or pasta in PASTAS_ESPECIAIS or re.match(r"^\d\d - ", pasta)
        print(f"  {pasta}: {n} notas{'' if ok else ' ⚠ sem prefixo NN'}")

    print(f"\n## Tipos encontrados: {dict(tipos_vistos.most_common())}")
    print(f"## Níveis encontrados: {dict(niveis_vistos.most_common())}")

    secao("Propriedades ausentes (contagem)", [f"{k}: {v}" for k, v in prop_ausente.items()])
    secao("Propriedades com nome antigo", prop_antiga)
    secao("Tipo fora do vocabulário", tipo_fora)
    secao("Nível fora do vocabulário", nivel_fora)
    secao("Tags com valor não textual", tags_nao_texto)
    secao("Tags inline no corpo", tags_inline)
    secao("Links quebrados internos", links_quebrados)
    secao("Wikilinks ambíguos (nome resolve para mais de uma nota)", links_ambiguos)
    secao("Links que dependem do vault principal (ok depois da incorporação; alvo: nº de links)",
          [f"[[{k}]]: {v}" for k, v in links_principal.most_common()], maximo=10)
    secao("Colisões com vault principal (sem maiúsculas/acentos)", colisoes)
    secao("Aliases em conflito", aliases_conflito, maximo=10)
    secao("Pastas sem prefixo NN", list(dict.fromkeys(sem_num)))
    secao("Canvases presentes", has_canvas)
    secao("Templates presentes", has_template)
    secao("Anexos/imagens presentes", has_anexo)
    secao("Nomes com mojibake (rodar com --ajudar-encoding ou reextrair em UTF-8)", nomes_suspeitos)
    secao("Arquivos .md que não são UTF-8", nao_utf8)

    print(f"\n### Candidatos a conceito duplicado (similaridade ≥ {LIMIAR_DUP:.0%}, máx. 15)")
    if candidatos_dup:
        print(f"  {'Sim':>5}  {'Nome novo':<35}  {'Nome existente':<35}  Material")
        for s, novo, ex, mat in candidatos_dup[:15]:
            print(f"  {s:>4.0%}  {novo:<35}  {ex:<35}  {mat}")
        if len(candidatos_dup) > 15:
            print(f"  … e mais {len(candidatos_dup) - 15}")
    else:
        print("  Nenhum.")

    if tmp_dir:
        import shutil
        shutil.rmtree(tmp_dir, ignore_errors=True)


if __name__ == "__main__":
    main()
