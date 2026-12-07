#!/usr/bin/env python3
"""Insere uma seção `## Assunto` no Glossário.md (Fase 6) sem reescrever o resto.

Uso:
  python scripts/inserir_secao_glossario.py _meta/incorporacao/Glossario-secao-Git-e-GitHub.md [--titulo "Git e GitHub"] [--dry-run]

- anexa a seção no fim do Glossário.md (idempotente: se `## <titulo>` já existe, não faz nada);
- acrescenta ` · [[#<titulo>|<titulo>]]` ao fim da linha **Assuntos:**;
- preserva o tipo de quebra de linha do arquivo.
"""
import argparse
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("secao", help="arquivo com a seção (começa por `## Título`)")
    ap.add_argument("--titulo", help="título da seção (padrão: lido do arquivo)")
    ap.add_argument("--glossario", default=os.path.join(ROOT, "Glossário.md"))
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    sec = open(args.secao, encoding="utf-8").read().replace("\r\n", "\n")
    m = re.match(r"\A## (.+)\n", sec)
    if not m:
        sys.exit("A seção deve começar por '## Título'.")
    titulo = args.titulo or m.group(1).strip()

    with open(args.glossario, "rb") as f:
        bruto = f.read().decode("utf-8")
    nl = "\r\n" if "\r\n" in bruto else "\n"
    txt = bruto.replace("\r\n", "\n")

    if re.search(r"^## " + re.escape(titulo) + r"\s*$", txt, re.M):
        print(f"Seção '## {titulo}' já existe; nada a fazer.")
        return
    if len(re.findall(r"^\*\*Assuntos:\*\*.*$", txt, re.M)) != 1:
        sys.exit("Não achei exatamente uma linha '**Assuntos:**'.")

    link = f" · [[#{titulo}|{titulo}]]"
    txt = re.sub(r"^(\*\*Assuntos:\*\*.*)$", lambda mm: mm.group(1) + link, txt, count=1, flags=re.M)
    txt = txt.rstrip("\n") + "\n\n" + sec.rstrip("\n") + "\n\n"

    if args.dry_run:
        print(f"Dry-run: inseriria '## {titulo}' ({len(sec.splitlines())} linhas) e o link na linha Assuntos.")
        return
    with open(args.glossario, "wb") as f:
        f.write(txt.replace("\n", nl).encode("utf-8"))
    print(f"Seção '## {titulo}' inserida em {os.path.relpath(args.glossario, ROOT)}.")


if __name__ == "__main__":
    main()
