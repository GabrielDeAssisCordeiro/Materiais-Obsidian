#!/usr/bin/env python3
"""Fase 6 do Linux Shell Bash: aplica a integração sem reescrever arquivos inteiros.

Faz, de forma idempotente (rodar de novo não repete nada):
  1. linha na tabela "Materiais" do README.md e "Linux Shell Bash" na regra de caixa dos títulos;
  2. grupo de cor (rosa, 0xEC4899) em .obsidian/graph.json;
  3. seção "Linux Shell Bash" em MOC - Templates.md (antes de "## Veja também");
  4. "Linux-Shell-Bash-Vault" em MATERIAIS_ORDER de scripts/gerar_indice.py;
  5. contagens (13 materiais, 13 seções) em CLAUDE.md;
  6. seção do Glossário (scripts/inserir_secao_glossario.py, sem ler o arquivo inteiro na conversa);
  7. "Linux-Shell-Bash-Vault" em MATERIAIS de scripts/relatorio_cobertura.py (Fase 7);
  8. índice: scripts/gerar_indice.py completo (cria _meta/indice/Linux-Shell-Bash-Vault.md e atualiza _meta/indice.md).
Depois rode: python scripts/validate_vault.py

Uso (na raiz do repositório): python scripts/integrar_linux_shell_bash.py [--dry-run]
"""
import json
import os
import subprocess
import sys
import urllib.parse

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DRY = "--dry-run" in sys.argv
LABEL = "Linux Shell Bash"
PASTA = "Linux-Shell-Bash-Vault"


def ler(p):
    with open(os.path.join(ROOT, p), encoding="utf-8", newline="") as f:
        t = f.read()
    return t, ("\r\n" if "\r\n" in t else "\n")


def gravar(p, t):
    if DRY:
        return
    with open(os.path.join(ROOT, p), "w", encoding="utf-8", newline="") as f:
        f.write(t)


def readme():
    t, nl = ler("README.md")
    if f"| {LABEL} |" in t:
        print("README: linha já existe")
    else:
        q = lambda s: urllib.parse.quote(s)
        base = f"{PASTA}/00%20-%20In%C3%ADcio/"
        lk = lambda n: base + q(n) + ".md"
        row = (f"| {LABEL} | `{PASTA}/` | Linux, Shell e Bash do zero ao avançado: fundamentos de Linux, terminal e shell, "
               "processamento de texto (grep, sed, awk), Bash fundamentos e avançado, administração do sistema, projetos guiados, "
               "exercícios, cheat sheets e flashcards | "
               f"[Home]({lk('Home - ' + LABEL)}) · [Índice]({lk('Índice - ' + LABEL)}) · [Trilha]({lk('Trilha de aprendizado - ' + LABEL)}) |")
        linhas = t.split(nl)
        i = [k for k, l in enumerate(linhas) if l.startswith("| Git e GitHub |")]
        if not i:
            sys.exit("README: não achei a linha '| Git e GitHub |' para inserir depois dela.")
        linhas.insert(i[0] + 1, row)
        t = nl.join(linhas)
        print("README: linha da tabela Materiais acrescentada")
    a = "sentence case nos demais (Rust, Docker, Obsidian, OpenClaw, Git e GitHub)"
    if a in t:
        t = t.replace(a, "sentence case nos demais (Rust, Docker, Obsidian, OpenClaw, Git e GitHub, Linux Shell Bash)")
        print("README: regra de caixa dos títulos atualizada")
    gravar("README.md", t)


def grafo():
    t, nl = ler(".obsidian/graph.json")
    d = json.loads(t)
    q = f'path:"{PASTA}/"'
    if any(c.get("query") == q for c in d.get("colorGroups", [])):
        print("grafo: grupo já existe")
        return
    d["colorGroups"].append({"query": q, "color": {"a": 1, "rgb": 0xEC4899}})
    ind = 2 if t.startswith("{\n  ") else (1 if t.startswith("{\n ") else 2)
    out = json.dumps(d, ensure_ascii=False, indent=ind).replace("\n", nl) + (nl if t.endswith("\n") else "")
    gravar(".obsidian/graph.json", out)
    print("grafo: grupo de cor acrescentado")


def moc_templates():
    t, nl = ler("MOC - Templates.md")
    if f"## {LABEL}" in t:
        print("MOC - Templates: seção já existe")
        return
    sec = nl.join([f"## {LABEL}", "",
                   f"- [[Template - Nota - {LABEL}]] — nota de conteúdo (Objetivo, Conceito, Sintaxe, Armadilhas, Exercícios)",
                   f"- [[Template - Exercício - {LABEL}]] — exercícios com gabarito recolhível",
                   f"- [[Template - Flashcard - {LABEL}]] — cartões `pergunta::resposta` para repetição espaçada", "", ""])
    a = "## Veja também"
    if t.count(a) != 1:
        sys.exit("MOC - Templates: não achei exatamente um '## Veja também'.")
    gravar("MOC - Templates.md", t.replace(a, sec + a))
    print("MOC - Templates: seção acrescentada")


def indice_script():
    t, nl = ler("scripts/gerar_indice.py")
    if f'"{PASTA}"' in t:
        print("gerar_indice.py: já inclui o material")
        return
    a = '"Git-GitHub-Vault",'
    if t.count(a) != 1:
        sys.exit("gerar_indice.py: não achei MATERIAIS_ORDER com Git-GitHub-Vault.")
    gravar("scripts/gerar_indice.py", t.replace(a, a + f' "{PASTA}",'))
    print("gerar_indice.py: material acrescentado")


def claude_md():
    t, nl = ler("CLAUDE.md")
    n = t
    n = n.replace("# 12 materiais", "# 13 materiais").replace("# 12 seções ## por assunto", "# 13 seções ## por assunto")
    print("CLAUDE.md: contagens atualizadas" if n != t else "CLAUDE.md: nada a mudar")
    gravar("CLAUDE.md", n)


def cobertura_script():
    t, nl = ler("scripts/relatorio_cobertura.py")
    if f'"{PASTA}"' in t:
        print("relatorio_cobertura.py: já inclui o material")
        return
    a = '"Git-GitHub-Vault"]'
    if t.count(a) != 1:
        sys.exit("relatorio_cobertura.py: não achei MATERIAIS terminando em Git-GitHub-Vault (talvez já tenha outro material depois; acrescente à mão).")
    gravar("scripts/relatorio_cobertura.py", t.replace(a, a[:-1] + f', "{PASTA}"]'))
    print("relatorio_cobertura.py: material acrescentado")


def glossario():
    cmd = [sys.executable, os.path.join(ROOT, "scripts", "inserir_secao_glossario.py"),
           os.path.join(ROOT, "_meta", "incorporacao", "Glossario-secao-Linux-Shell-Bash.md")]
    if DRY:
        cmd.append("--dry-run")
    subprocess.run(cmd, check=True)


def indice():
    if DRY:
        print("índice: pulado no dry-run")
        return
    # índice completo: com --material o gerar_indice.py sobrescreve o resumo _meta/indice.md só com aquele material
    subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "gerar_indice.py")], check=True)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    print("MODO:", "dry-run" if DRY else "APLICAR")
    readme(); grafo(); moc_templates(); indice_script(); cobertura_script(); claude_md(); glossario(); indice()
