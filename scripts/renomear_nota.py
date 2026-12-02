#!/usr/bin/env python3
"""Renomeia uma nota e atualiza tudo que a referencia.

Atualiza: wikilinks (com |alias e #âncora), titulo e H1, aliases no frontmatter,
caminhos em canvases (Anexos/*.canvas), índices (Índice - *.md) e MOCs.
Recusa nome que colida com um existente (sem distinção de maiúsculas e acentos).

Uso:
  python scripts/renomear_nota.py "Nome Antigo" "Nome Novo" [--aplicar]
  --aplicar   executa as mudanças (padrão: dry-run)
"""
import argparse
import json
import os
import re
import sys
import unicodedata

import yaml

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
FM = re.compile(r"\A(---\r?\n)(.*?)(\r?\n---\r?\n)", re.S)
WL = re.compile(r"\[\[([^\]|#]+)(#[^\]|]*)?(\|[^\]]*)?\]\]")
FENCE = re.compile(r"^\s*(`{3,}|~{3,})")
SKIP = {".obsidian", ".trash", ".git", ".github", "scripts", "_meta", "_entrada"}


def norm(s):
    return re.sub(r"[^a-z0-9]", "",
                  unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower())


def all_notes():
    for dp, dn, fn in os.walk(ROOT):
        dn[:] = sorted(d for d in dn if d not in SKIP)
        for f in fn:
            if f.endswith(".md"):
                yield os.path.join(dp, f)


def all_md_and_canvas():
    for dp, dn, fn in os.walk(ROOT):
        dn[:] = sorted(d for d in dn if d not in SKIP)
        for f in fn:
            if f.endswith((".md", ".canvas")):
                yield os.path.join(dp, f)


def find_note(name):
    n = norm(name)
    for p in all_notes():
        if norm(os.path.basename(p)[:-3]) == n:
            return p
    return None


def rewrite_links(text, old, new):
    """Substitui [[old…]] por [[new…]] fora de blocos de código."""
    codes = []

    def mask(m):
        codes.append(m.group(0))
        return "\x00%d\x00" % (len(codes) - 1)

    tm = re.sub(r"```.*?```|`[^`\n]*`", mask, text, flags=re.S)
    old_l = old.lower()

    def rep(m):
        if m.group(1).strip().rstrip("\\").lower() == old_l:
            return "[[" + new + (m.group(2) or "") + (m.group(3) or "") + "]]"
        return m.group(0)

    tm2 = WL.sub(rep, tm)
    return re.sub(r"\x00(\d+)\x00", lambda m: codes[int(m.group(1))], tm2)


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("antigo", metavar="NOME_ANTIGO")
    ap.add_argument("novo", metavar="NOME_NOVO")
    ap.add_argument("--aplicar", action="store_true",
                    help="executa as mudanças (padrão: dry-run)")
    args = ap.parse_args()
    old, new = args.antigo.strip(), args.novo.strip()

    # Verificar que a nota antiga existe
    src = find_note(old)
    if not src:
        sys.exit(f"ERRO: nota '{old}' não encontrada no vault.")

    # Verificar colisão
    existing = {norm(os.path.basename(p)[:-3]): p for p in all_notes()}
    if norm(new) in existing and existing[norm(new)] != src:
        sys.exit(f"ERRO: '{new}' colide com '{existing[norm(new)][len(ROOT)+1:]}'.")

    dst = os.path.join(os.path.dirname(src), new + ".md")
    changes = []

    # 1) O próprio arquivo
    text = open(src, encoding="utf-8").read()
    m = FM.match(text)
    fm, body = (m.group(2), text[m.end():]) if m else ("", text)
    new_fm = fm
    if m:
        y = yaml.safe_load(fm) or {}
        # titulo
        if "titulo" in y:
            new_fm = re.sub(r"^titulo:.*$", "titulo: " + json.dumps(new, ensure_ascii=False),
                            new_fm, count=1, flags=re.M)
        # aliases: adicionar old se não estiver
        aliases = [str(a) for a in (y.get("aliases") or [])]
        if old not in aliases and old.lower() not in [a.lower() for a in aliases]:
            aliases_block = "\n".join(["aliases:"] + [f"  - {json.dumps(a, ensure_ascii=False)}"
                                                       for a in [old] + aliases])
            new_fm = re.sub(r"^aliases:.*?(?=\n\w|\Z)", aliases_block,
                            new_fm, count=1, flags=re.M | re.S)
    # H1
    fence_state = None
    body_lines = body.split("\n")
    for i, line in enumerate(body_lines):
        f = FENCE.match(line)
        if f:
            fence_state = f.group(1)[0] * 3 if fence_state is None else (
                None if line.strip().startswith(fence_state) else fence_state)
            continue
        if fence_state is None and re.match(r"^# ", line):
            body_lines[i] = "# " + new
            break
    new_body = "\n".join(body_lines)
    new_text = (m.group(1) + new_fm + m.group(3) + new_body) if m else new_body
    if new_text != text or src != dst:
        changes.append(("RENOMEAR+EDITAR", src[len(ROOT) + 1:], dst[len(ROOT) + 1:]))

    # 2) Links em outros arquivos e canvases
    link_changes = []
    for p in all_md_and_canvas():
        if p == src:
            continue
        t = open(p, encoding="utf-8").read()
        if p.endswith(".canvas"):
            t2 = t.replace('"' + os.path.relpath(src, ROOT).replace(os.sep, "/") + '"',
                           '"' + os.path.relpath(dst, ROOT).replace(os.sep, "/") + '"')
        else:
            t2 = rewrite_links(t, old, new)
        if t2 != t:
            link_changes.append((p[len(ROOT) + 1:], t2))
            changes.append(("LINK", p[len(ROOT) + 1:], ""))

    print(f"Dry-run: '{old}' → '{new}'" if not args.aplicar else f"Aplicando: '{old}' → '{new}'")
    for kind, path, dst_p in changes:
        print(f"  {kind}: {path}" + (f" → {dst_p}" if dst_p else ""))

    if not args.aplicar:
        print(f"\n{len(changes)} mudanças. Use --aplicar para executar.")
        return

    # Executar
    open(src, "w", encoding="utf-8").write(new_text)
    if src != dst:
        import shutil
        shutil.move(src, dst)
    for path, t2 in link_changes:
        open(os.path.join(ROOT, path), "w", encoding="utf-8").write(t2)
    print(f"\n{len(changes)} mudanças aplicadas.")


if __name__ == "__main__":
    main()
