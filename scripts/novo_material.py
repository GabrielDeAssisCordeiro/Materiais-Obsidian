#!/usr/bin/env python3
"""Cria o esqueleto mínimo de um material novo conforme o README.

Cria:
  Nome-Vault/00 - Início/Home - <Label>.md
  Nome-Vault/00 - Início/Índice - <Label>.md
  Nome-Vault/00 - Início/Trilha de aprendizado - <Label>.md
Acrescenta linha na tabela Materiais do README.md.
Acrescenta grupo de cor em .obsidian/graph.json.

Uso:
  python scripts/novo_material.py --pasta Nome-Vault --label "Nome" --cor 0xRRGGBB [--aplicar]
  --aplicar   executa (padrão: dry-run)
"""
import argparse
import json
import os
import re
import sys
from datetime import date

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
HOJE = date.today().isoformat()


def fm(titulo, tags, tipo, rel):
    lines = ["---", f'titulo: {json.dumps(titulo, ensure_ascii=False)}',
             "aliases: []", "tags:"] + [f"  - {t}" for t in tags]
    lines += [f"tipo: {tipo}", "nivel: iniciante", f"criado: {HOJE}",
              "relacionados:"] + [f'  - "{r}"' for r in rel] + ["---", ""]
    return "\n".join(lines)


TEMPLATES = {
    "Home - {label}": lambda label, pasta: (
        fm(f"Home - {label}", [pasta.lower().replace("-vault", "").replace("-", ""), "moc"],
           "moc", [f"[[Índice - {label}]]", f"[[Trilha de aprendizado - {label}]]"])
        + f"\n# Home - {label}\n\n"
        + "> [!abstract] Sobre este material\n> _Adicione uma descrição._\n\n"
        + "## Comece por aqui\n\n"
        + f"1. [[Índice - {label}]]: todas as notas do material, por pasta.\n"
        + f"2. [[Trilha de aprendizado - {label}]]: ordem sugerida de estudo.\n\n"
        + "## Mapa do material\n\n_A preencher após criar as pastas._\n\n"
        + "## Veja também\n\n- [[Glossário]]\n- [[README]]\n"
    ),
    "Índice - {label}": lambda label, pasta: (
        fm(f"Índice - {label}", [pasta.lower().replace("-vault", "").replace("-", ""), "indice"],
           "indice", [f"[[Home - {label}]]", f"[[Trilha de aprendizado - {label}]]"])
        + f"\n# Índice - {label}\n\n"
        + f"Todas as notas do material em ordem alfabética. Para navegar por tema, volte à [[Home - {label}]].\n\n"
        + "_A preencher após criar as notas._\n\n"
        + "## Veja também\n\n"
        + f"- [[Home - {label}]]\n- [[Trilha de aprendizado - {label}]]\n- [[Glossário]]\n"
    ),
    "Trilha de aprendizado - {label}": lambda label, pasta: (
        fm(f"Trilha de aprendizado - {label}",
           [pasta.lower().replace("-vault", "").replace("-", ""), "trilha"],
           "trilha", [f"[[Home - {label}]]", f"[[Índice - {label}]]"])
        + f"\n# Trilha de aprendizado - {label}\n\n"
        + "Ordem sugerida de estudo do material.\n\n"
        + "```mermaid\nflowchart LR\n    A[Fundamentos] --> B[...]\n```\n\n"
        + "_A preencher._\n\n"
        + "## Veja também\n\n"
        + f"- [[Home - {label}]]\n- [[Índice - {label}]]\n- [[Glossário]]\n"
    ),
}


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pasta", required=True, metavar="Nome-Vault",
                    help="nome da pasta do material (ex.: Novo-Vault)")
    ap.add_argument("--label", required=True, metavar="LABEL",
                    help="rótulo humano do material (ex.: 'Kubernetes')")
    ap.add_argument("--cor", default="0x888888", metavar="0xRRGGBB",
                    help="cor hexadecimal para o grafo (padrão: 0x888888)")
    ap.add_argument("--aplicar", action="store_true",
                    help="executa as criações (padrão: dry-run)")
    args = ap.parse_args()

    pasta, label = args.pasta.strip(), args.label.strip()
    inicio = os.path.join(ROOT, pasta, "00 - Início")
    acoes = []

    # Notas de 00 - Início
    for tmpl, fn_body in TEMPLATES.items():
        nome = tmpl.format(label=label)
        path = os.path.join(inicio, nome + ".md")
        body = fn_body(label, pasta)
        if os.path.exists(path):
            acoes.append(("JÁ EXISTE", os.path.relpath(path, ROOT), ""))
        else:
            acoes.append(("CRIAR", os.path.relpath(path, ROOT), body))

    # README: linha na tabela Materiais
    readme = os.path.join(ROOT, "README.md")
    t = open(readme, encoding="utf-8").read()
    linha = (f"| {label} | `{pasta}/` | _Adicione a descrição._ | "
             f"[[Home - {label}]] · [[Índice - {label}]] |\n")
    if f"`{pasta}/`" in t:
        acoes.append(("JÁ EXISTE no README", pasta, ""))
    else:
        acoes.append(("README +linha", pasta, linha))

    # graph.json
    gpath = os.path.join(ROOT, ".obsidian", "graph.json")
    cor = int(args.cor, 16)
    g = json.load(open(gpath, encoding="utf-8"))
    if any(c.get("query") == f'path:"{pasta}/"' for c in g.get("colorGroups", [])):
        acoes.append(("JÁ EXISTE em graph.json", pasta, ""))
    else:
        acoes.append(("graph.json +grupo", pasta, {"query": f'path:"{pasta}/"',
                                                    "color": {"a": 1, "rgb": cor}}))

    # Relatório
    print(f"{'Dry-run' if not args.aplicar else 'Aplicando'}: {label} → {pasta}/\n")
    for kind, path, payload in acoes:
        print(f"  {kind}: {path}")

    if not args.aplicar:
        print("\nUse --aplicar para executar.")
        print("\nO que falta fazer à mão:")
        print("  1. Criar as pastas numeradas do material (01 - Fundamentos, etc.).")
        print("  2. Acrescentar seção ## ao Glossário.md (por tópico ###, nunca o arquivo inteiro).")
        print("  3. Acrescentar entrada ao MOC - Templates.md e Anexos/MOC - Anexos.md.")
        print("  4. Rodar: python scripts/gerar_indice.py --material", pasta)
        return

    # Criar notas
    os.makedirs(inicio, exist_ok=True)
    for kind, path, payload in acoes:
        if kind == "CRIAR":
            full = os.path.join(ROOT, path)
            open(full, "w", encoding="utf-8").write(payload)
        elif kind == "README +linha":
            # insere antes da linha "Cada material"
            marca = "Cada material tem uma pasta `00 - Início`"
            if marca in t:
                new_t = t.replace(marca, payload + marca)
            else:
                new_t = t + "\n" + payload
            open(readme, "w", encoding="utf-8").write(new_t)
        elif kind == "graph.json +grupo":
            g.setdefault("colorGroups", []).append(payload)
            json.dump(g, open(gpath, "w", encoding="utf-8"), indent=2, ensure_ascii=False)

    print("\nCriado. Próximos passos:")
    print("  1. Criar as pastas numeradas do material.")
    print("  2. Acrescentar seção ## ao Glossário.md (por tópico ###).")
    print("  3. Acrescentar entrada ao MOC - Templates.md e Anexos/MOC - Anexos.md.")
    print("  4. Rodar: python scripts/gerar_indice.py --material", pasta)
    print("  5. Rodar: python scripts/validate_vault.py")


if __name__ == "__main__":
    main()
