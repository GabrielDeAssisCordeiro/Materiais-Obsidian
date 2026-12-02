#!/usr/bin/env python3
"""Empacota um lote de pastas/arquivos em zip UTF-8 para levar a outra conversa.

Inclui automaticamente: CLAUDE.md, _meta/progresso.md, _meta/indice.md (se existir).
Com --glossario "Assunto" inclui só aquela seção ##, nunca o arquivo inteiro.

Uso:
  python scripts/empacotar_lote.py PASTA [PASTA …] --saida lote.zip
  python scripts/empacotar_lote.py Rust-Vault/03-Concorrencia --glossario "Rust"
  python scripts/empacotar_lote.py --ajuda
"""
import argparse
import os
import re
import sys
import zipfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SEMPRE = ["CLAUDE.md", "_meta/progresso.md"]
SKIP_EXT = {".pyc"}


def extrair_secao_glossario(assunto):
    """Devolve o texto da seção ## assunto do Glossário, sem ler o arquivo inteiro."""
    gpath = os.path.join(ROOT, "Glossário.md")
    if not os.path.exists(gpath):
        return None, None
    pat = re.compile(r"^## " + re.escape(assunto) + r"\s*$", re.M)
    with open(gpath, encoding="utf-8") as f:
        text = f.read()
    m = pat.search(text)
    if not m:
        return None, None
    start = m.start()
    nxt = re.search(r"^## ", text[m.end():], re.M)
    end = m.end() + nxt.start() if nxt else len(text)
    return text[start:end], f"_glossario_{assunto.replace(' ', '_')}.md"


def coletar_arquivos(pastas):
    """Devolve lista de caminhos relativos à ROOT."""
    arquivos = []
    for pasta in pastas:
        full = os.path.join(ROOT, pasta)
        if os.path.isfile(full):
            arquivos.append(pasta)
        elif os.path.isdir(full):
            for dp, dn, fn in os.walk(full):
                dn[:] = sorted(d for d in dn if not d.startswith("."))
                for f in sorted(fn):
                    if os.path.splitext(f)[1] not in SKIP_EXT:
                        arquivos.append(os.path.relpath(os.path.join(dp, f), ROOT)
                                        .replace(os.sep, "/"))
        else:
            print(f"AVISO: '{pasta}' não encontrado, ignorado.", file=sys.stderr)
    return arquivos


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pastas", nargs="+", metavar="PASTA",
                    help="pastas ou arquivos a incluir (relativos à raiz do vault)")
    ap.add_argument("--saida", default="lote.zip", metavar="ARQUIVO",
                    help="nome do zip de saída (padrão: lote.zip)")
    ap.add_argument("--glossario", metavar="ASSUNTO",
                    help="inclui só a seção ## ASSUNTO do Glossário")
    args = ap.parse_args()

    arquivos = list(dict.fromkeys(
        SEMPRE + coletar_arquivos(args.pastas)
    ))
    indice = "_meta/indice.md"
    if os.path.exists(os.path.join(ROOT, indice)) and indice not in arquivos:
        arquivos.append(indice)

    secao_gl = None
    nome_gl = None
    if args.glossario:
        secao_gl, nome_gl = extrair_secao_glossario(args.glossario)
        if secao_gl is None:
            print(f"AVISO: seção '## {args.glossario}' não encontrada no Glossário.",
                  file=sys.stderr)

    total_chars = 0
    with zipfile.ZipFile(args.saida, "w", zipfile.ZIP_DEFLATED) as z:
        for rel in arquivos:
            full = os.path.join(ROOT, rel)
            if not os.path.exists(full):
                print(f"AVISO: '{rel}' não existe, ignorado.", file=sys.stderr)
                continue
            info = zipfile.ZipInfo(rel)
            info.flag_bits |= 0x800  # marca UTF-8
            data = open(full, "rb").read()
            z.writestr(info, data)
            total_chars += len(data)

        if secao_gl and nome_gl:
            info = zipfile.ZipInfo(nome_gl)
            info.flag_bits |= 0x800
            z.writestr(info, secao_gl.encode("utf-8"))
            total_chars += len(secao_gl)
            print(f"  + seção Glossário '{args.glossario}' → {nome_gl}")

    tamanho = os.path.getsize(args.saida)
    tokens_est = total_chars // 4
    print(f"\nZip: {args.saida}")
    print(f"Arquivos: {len(arquivos)}" + ("+1 (glossário)" if secao_gl else ""))
    print(f"Tamanho: {tamanho:,} bytes | Tokens estimados: ~{tokens_est:,}")


if __name__ == "__main__":
    main()
