#!/usr/bin/env python3
"""Relatório de cobertura de propriedades, notas órfãs e nomes quase-duplicados.

Verifica: `relacionados`, `criado`, `tipo`, `nivel` por material;
notas sem nenhum link de entrada (órfãs); nomes quase-duplicados (sem
maiúsculas/acentos); notas grandes (limite configurável em chars).

Uso:
  python scripts/relatorio_cobertura.py [--material NOME-Vault] [--grande 15000]
"""
import argparse
import collections
import os
import re
import unicodedata

import yaml

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
FM = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n", re.S)
WL = re.compile(r"\[\[([^\]|#]+)(#[^\]|]*)?(\|[^\]]*)?\]\]")
SKIP = {".obsidian", ".trash", ".git", ".github", "scripts", "_meta", "_entrada",
        "Templates", "Anexos"}
MATERIAIS = ["Assembly-Vault", "Python-Vault", "Rust-Vault", "Cpp-Vault",
             "Docker-Vault", "Obsidian-Vault", "Sandbox-Vault", "OpenClaw-Vault",
             "SO-Vault", "Jailbreaking-Vault", "Ciberseguranca-Vault", "Git-GitHub-Vault",
             "Arquitetura-de-Computadores-Vault"]


def norm(s):
    return re.sub(r"[^a-z0-9]", "",
                  unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower())


def iter_notes(vault=None):
    roots = [os.path.join(ROOT, v) for v in (MATERIAIS if vault is None else [vault])
             if os.path.isdir(os.path.join(ROOT, v))]
    for base in roots:
        for dp, dn, fn in os.walk(base):
            dn[:] = sorted(d for d in dn if d not in SKIP)
            for f in sorted(fn):
                if f.endswith(".md"):
                    yield os.path.join(dp, f)


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--material", metavar="NOME-Vault",
                    help="analisa só este material")
    ap.add_argument("--grande", type=int, default=15000,
                    help="limite de chars para 'nota grande' (padrão: 15000)")
    args = ap.parse_args()

    props = ["relacionados", "criado", "tipo", "nivel"]
    cob = collections.defaultdict(lambda: collections.Counter())
    total = collections.Counter()
    saidas = {}      # caminho -> conjunto de alvos (norm) citados pela nota
    chaves = {}      # caminho -> {norm(nome), norm(aliases...)}
    names = {}   # norm(name) -> [(path, name)]
    grandes = []

    for p in iter_notes(args.material):
        mat = p[len(ROOT) + 1:].split(os.sep)[0]
        base = os.path.basename(p)[:-3]
        total[mat] += 1
        nn = norm(base)
        names.setdefault(nn, []).append((p[len(ROOT) + 1:], base))
        size = os.path.getsize(p)
        text = open(p, encoding="utf-8").read()
        if size > args.grande:
            grandes.append((size, p[len(ROOT) + 1:]))
        # links de saída (só o último trecho do caminho, sem .md); resolvidos depois
        clean = re.sub(r"```.*?```|`[^`\n]*`", "", text, flags=re.S)
        alvos = set()
        for m in WL.finditer(clean):
            alvo = m.group(1).strip().rstrip("\\").strip().rsplit("/", 1)[-1]
            if alvo.lower().endswith(".md"):
                alvo = alvo[:-3]
            alvos.add(norm(alvo))
        rel = p[len(ROOT) + 1:]
        saidas[rel] = alvos
        chaves[rel] = {nn}
        # frontmatter
        m = FM.match(text)
        if not m:
            continue
        try:
            y = yaml.safe_load(m.group(1)) or {}
        except yaml.YAMLError:
            continue
        for a in (y.get("aliases") or []):
            chaves[rel].add(norm(str(a)))
        for k in props:
            v = y.get(k)
            if v not in (None, "", []):
                cob[mat][k] += 1

    # --- Cobertura por material ---
    print("## Cobertura de propriedades por material\n")
    hdr = "Material".ljust(26) + " ".join(p[:8].ljust(10) for p in props)
    print(hdr)
    print("-" * len(hdr))
    for mat in (MATERIAIS if not args.material else [args.material]):
        if total[mat] == 0:
            continue
        n = total[mat]
        row = mat.replace("-Vault", "").ljust(26)
        row += " ".join(f"{100*cob[mat][p]//n:3d}% ({cob[mat][p]}/{n})".ljust(10) for p in props)
        print(row)

    # --- Órfãs ---
    print("\n## Notas sem nenhum link de entrada (amostra, máx. 20)\n")
    # um link conta se vier de OUTRA nota e apontar para o nome ou para um alias da nota
    citadas = collections.defaultdict(set)   # chave -> notas que a citam
    for rel, alvos in saidas.items():
        for a in alvos:
            citadas[a].add(rel)
    orfas = []
    for rel, ks in chaves.items():
        if not any(citadas[k] - {rel} for k in ks if k):
            orfas.append(rel)
    print(f"Total: {len(orfas)}")
    for o in orfas[:20]:
        print(f"  {o}")

    # --- Quase-duplicados ---
    print("\n## Nomes quase-duplicados (sem maiúsculas/acentos)\n")
    qdups = {k: v for k, v in names.items() if len(v) > 1}
    if qdups:
        for k, lst in sorted(qdups.items()):
            print(f"  [{k}]")
            for path, name in lst:
                print(f"    {name}  ({path})")
    else:
        print("  Nenhum.")

    # --- Notas grandes ---
    print(f"\n## Notas com >{args.grande:,} chars (máx. 10)\n")
    for size, path in sorted(grandes, reverse=True)[:10]:
        print(f"  {size:>8,} chars  {path}")
    if not grandes:
        print("  Nenhuma.")


if __name__ == "__main__":
    main()
