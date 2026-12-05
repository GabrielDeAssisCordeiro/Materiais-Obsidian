---
titulo: "git status"
aliases:
  - "Ver estado do repositório"
tags:
  - "gitgithub"
  - "fluxo-basico"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[git add]]"
  - "[[git commit]]"
  - "[[As três áreas do Git]]"
---
# git status

> [!info] Para que serve
> Mostra o estado do repositório: em qual branch você está, o que está preparado (staged), o que foi modificado e o que o Git ainda não conhece (untracked).

## Sintaxe
```bash
git status [-s] [-b] [--ignored]
```

## Opções principais
| Opção | O que faz |
|---|---|
| `-s`, `--short` | Saída compacta, uma linha por arquivo |
| `-b`, `--branch` | Inclui a linha da branch (útil com `-s`) |
| `--ignored` | Também lista arquivos ignorados |
| `-uno` / `-uall` | Esconde / expande arquivos não rastreados |

## Exemplo completo
```bash
$ git status
On branch main
Your branch is up to date with 'origin/main'.

Changes to be committed:
  (use "git restore --staged <file>..." to unstage)
	new file:   login.py

Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	modified:   README.md

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	notas.txt
```

Leitura da saída:
1. **Changes to be committed**: está no *staging*; entra no próximo commit.
2. **Changes not staged for commit**: arquivo rastreado e modificado, ainda não preparado.
3. **Untracked files**: arquivos novos que o Git não acompanha.

## Formato curto
```bash
$ git status -sb
## main...origin/main
A  login.py
 M README.md
?? notas.txt
```

| Código | Significado |
|---|---|
| `??` | Não rastreado |
| `A ` | Adicionado ao staging |
| ` M` | Modificado, **não** preparado |
| `M ` | Modificado e preparado |
| `MM` | Preparado, e modificado de novo depois |
| `D ` / ` D` | Removido (preparado / não preparado) |
| `R ` | Renomeado |
| `UU` | Conflito de merge não resolvido |

A primeira coluna é o estado do **staging**; a segunda, do **diretório de trabalho**.

## Situações comuns
**Tudo limpo**
```bash
$ git status
On branch main
nothing to commit, working tree clean
```

**Branch à frente do remoto**
```bash
$ git status
On branch main
Your branch is ahead of 'origin/main' by 2 commits.
  (use "git push" to publish your local commits)
```

**Durante um merge com conflito**
```bash
$ git status
On branch main
You have unmerged paths.
  (fix conflicts and run "git commit")
  (use "git merge --abort" to abort the merge)

Unmerged paths:
  (use "git add <file>..." to mark resolution)
	both modified:   app.py
```

## Erros comuns
> [!warning] `fatal: not a git repository (or any of the parent directories): .git`
> Você não está dentro de um repositório. Use `cd` para a pasta certa ou `git init`.

> [!warning] "working tree clean" mas você editou algo
> Verifique se salvou o arquivo no editor e se está na pasta/branch certa. Arquivos listados no `.gitignore` **não** aparecem (use `--ignored`).

## Dicas
> [!tip] Hábito de ouro
> Rode `git status` **antes** e **depois** de `add`, `commit`, `merge` e `rebase`. É o comando mais seguro do Git: não altera nada.

> [!tip] Alias
> `git config --global alias.st "status -sb"` ([[Aliases do Git]]).

Próximo: [[git add]]

---
⬅️ Voltar ao MOC: [[MOC 03 - Fluxo Básico]]
