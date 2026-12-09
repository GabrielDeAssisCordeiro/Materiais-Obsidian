#!/usr/bin/env python3
"""Gera índice do vault em dois níveis.

Saída:
  _meta/indice.md              — resumo por material e pasta (~300 linhas)
  _meta/indice/<Material>.md   — uma linha por nota: caminho | titulo | tipo | nivel | chars

Uso:
  python scripts/gerar_indice.py [--links] [--material NOME-Vault]
  --links     inclui wikilinks nas entradas do índice detalhado
  --material  processa só o material indicado
"""
import argparse
import collections
import os
import re
import sys

import yaml

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
FM = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n", re.S)
SKIP = {".obsidian", ".trash", ".git", ".github", "scripts", "_meta", "_entrada",
        "Templates", "Anexos"}
MATERIAIS_ORDER = [
    "Assembly-Vault", "Python-Vault", "Rust-Vault", "Cpp-Vault", "Docker-Vault",
    "Obsidian-Vault", "Sandbox-Vault", "OpenClaw-Vault", "SO-Vault",
    "Jailbreaking-Vault", "Ciberseguranca-Vault", "Git-GitHub-Vault", "Linux-Shell-Bash-Vault",
    "Arquitetura-de-Computadores-Vault",
]


def vaults(only=None):
    return [v for v in MATERIAIS_ORDER if os.path.isdir(os.path.join(ROOT, v))
            and (only is None or v == only)]


def parse(path):
    text = open(path, encoding="utf-8").read()
    m = FM.match(text)
    if not m:
        return {}, text
    try:
        y = yaml.safe_load(m.group(1)) or {}
    except yaml.YAMLError:
        y = {}
    return y, text[m.end():]


def iter_notes(vault):
    base = os.path.join(ROOT, vault)
    for dp, dn, fn in os.walk(base):
        dn[:] = sorted(d for d in dn if d not in SKIP)
        for f in sorted(fn):
            if f.endswith(".md"):
                yield os.path.join(dp, f)


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--links", action="store_true", help="inclui wikilinks nas entradas")
    ap.add_argument("--material", metavar="NOME-Vault", help="processa só este material")
    args = ap.parse_args()

    os.makedirs(os.path.join(ROOT, "_meta", "indice"), exist_ok=True)

    resumo_linhas = ["# Índice do vault — resumo por material\n"]
    total_notas = 0

    for vault in vaults(args.material):
        notas = list(iter_notes(vault))
        por_pasta = collections.defaultdict(list)
        por_tipo = collections.Counter()
        det = []

        for p in notas:
            rel = os.path.relpath(p, ROOT).replace(os.sep, "/")
            pasta = "/".join(rel.split("/")[:2])
            y, body = parse(p)
            titulo = str(y.get("titulo", os.path.basename(p)[:-3]))
            tipo = str(y.get("tipo", ""))
            nivel = str(y.get("nivel", ""))
            chars = len(open(p, encoding="utf-8").read())
            por_pasta[pasta].append((rel, titulo, tipo, nivel, chars))
            por_tipo[tipo] += 1
            det.append((rel, titulo, tipo, nivel, chars))

        # resumo
        label = vault.replace("-Vault", "").replace("-", " ")
        resumo_linhas.append(f"\n## {label} ({len(notas)} notas)\n")
        tipo_str = ", ".join(f"`{t}` {c}" for t, c in por_tipo.most_common(6))
        resumo_linhas.append(f"Tipos: {tipo_str}\n")
        for pasta in sorted(por_pasta):
            entries = por_pasta[pasta]
            pasta_nome = pasta.split("/", 1)[1] if "/" in pasta else pasta
            tipo_counts = collections.Counter(e[2] for e in entries)
            tc = " · ".join(f"{t} {c}" for t, c in tipo_counts.most_common(3))
            resumo_linhas.append(f"- **{pasta_nome}** — {len(entries)} notas ({tc})\n")

        # detalhe
        det_lines = [f"# Índice — {label}\n",
                     "| Caminho | titulo | tipo | nivel | chars |\n",
                     "|---|---|---|---|---|\n"]
        for rel, titulo, tipo, nivel, chars in sorted(det):
            t_cell = f"[[{titulo}]]" if args.links else titulo
            det_lines.append(f"| {rel} | {t_cell} | {tipo} | {nivel} | {chars} |\n")

        out = os.path.join(ROOT, "_meta", "indice", f"{vault}.md")
        with open(out, "w", encoding="utf-8") as f:
            f.writelines(det_lines)
        print(f"  {vault}: {len(notas)} notas → _meta/indice/{vault}.md")
        total_notas += len(notas)

    out_resumo = os.path.join(ROOT, "_meta", "indice.md")
    with open(out_resumo, "w", encoding="utf-8") as f:
        f.writelines(resumo_linhas)
    print(f"\nResumo: {total_notas} notas → _meta/indice.md")


if __name__ == "__main__":
    main()
