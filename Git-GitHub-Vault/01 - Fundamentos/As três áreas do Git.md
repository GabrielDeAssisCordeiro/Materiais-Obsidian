---
titulo: "As três áreas do Git"
aliases:
  - "Working tree, staging e repositório"
  - "Staging area"
tags:
  - "gitgithub"
  - "fundamentos"
  - "fluxo-basico"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[Como o Git pensa - snapshots]]"
  - "[[MOC 03 - Fluxo Básico]]"
  - "[[Glossário]]"
---
# As três áreas do Git

> [!info] Modelo mental mais importante
> Um arquivo no Git passa por **três áreas**: o **diretório de trabalho**, a **área de preparação (staging/index)** e o **repositório (`.git`)**.

```mermaid
flowchart LR
    W[Diretório de trabalho<br/>working tree] -- git add --> S[Área de preparação<br/>staging / index]
    S -- git commit --> R[(Repositório<br/>.git)]
    R -- git restore --staged --> S
    R -- git switch / restore --> W
```

| Área | O que é | Como entra/sai |
|---|---|---|
| **Diretório de trabalho** | Os arquivos que você vê e edita | Você edita no editor |
| **Staging (index)** | Rascunho do **próximo commit** | `git add` coloca; `git restore --staged` tira |
| **Repositório** | Histórico permanente de commits | `git commit` grava |

## Estados de um arquivo
```mermaid
stateDiagram-v2
    [*] --> Untracked: cria arquivo novo
    Untracked --> Staged: git add
    Unmodified --> Modified: edita
    Modified --> Staged: git add
    Staged --> Unmodified: git commit
    Staged --> Modified: git restore --staged
    Unmodified --> Untracked: git rm --cached
```

- **Untracked**: o Git ainda não conhece o arquivo.
- **Unmodified**: igual ao último commit.
- **Modified**: mudou, mas não foi preparado.
- **Staged**: preparado para entrar no próximo commit.

## Por que existe o staging?
Ele permite **montar commits limpos**: você edita cinco arquivos, mas pode commitar apenas dois agora (ou só parte de um arquivo, com `git add -p`) e deixar o resto para outro commit.

## Demonstração
```bash
$ mkdir lab-areas && cd lab-areas
$ git init -b main
Initialized empty Git repository in /home/ana/lab-areas/.git/
$ echo "# Meu projeto" > README.md
$ git status
On branch main

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	README.md

nothing added to commit but untracked files present (use "git add" to track)
```

Agora preparamos o arquivo:
```bash
$ git add README.md
$ git status
On branch main

No commits yet

Changes to be committed:
  (use "git rm --cached <file>..." to unstage)
	new file:   README.md

```

E gravamos no repositório:
```bash
$ git commit -m "Adiciona README"
[main (root-commit) 3f2a9c1] Adiciona README
 1 file changed, 1 insertion(+)
 create mode 100644 README.md
$ git status
On branch main
nothing to commit, working tree clean
```

> [!warning] Editou depois do `git add`?
> O `git add` fotografa o arquivo **naquele momento**. Se você editar de novo, a nova edição fica como "modificada" e precisa de outro `git add` para entrar no commit.

Os comandos em detalhe estão em [[MOC 03 - Fluxo Básico]].

Próximo: [[Hashes SHA e integridade]]

---
⬅️ Voltar ao MOC: [[MOC 01 - Fundamentos]]
