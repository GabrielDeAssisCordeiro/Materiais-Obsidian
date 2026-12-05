---
titulo: "git stash"
aliases:
  - "Guardar alterações"
  - "stash"
tags:
  - "gitgithub"
  - "git-avancado"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[git switch]]"
  - "[[git restore]]"
  - "[[git worktree]]"
  - "[[git cherry-pick]]"
---
# git stash

> [!info] Para que serve
> Guarda **temporariamente** suas alterações não commitadas (e deixa o diretório limpo) para você trocar de branch, atualizar ou fazer outra tarefa, e **recuperá-las depois**.

```mermaid
flowchart LR
    W["Diretório de trabalho<br/>com edições"] -- "git stash" --> S[("Pilha de stashes")]
    S -- "git stash pop" --> W2["Edições de volta"]
```

## Sintaxe
```bash
git stash [push] [-m "<mensagem>"] [-u] [-- <caminho>...]
git stash list | show | apply | pop | drop | clear | branch
```

## Opções principais
| Comando | O que faz |
|---|---|
| `git stash` / `git stash push` | Guarda mudanças **rastreadas** (preparadas ou não) |
| `-m "msg"` | Dá um nome ao stash |
| `-u`, `--include-untracked` | Inclui arquivos **novos** (não rastreados) |
| `-a`, `--all` | Inclui também os **ignorados** |
| `-k`, `--keep-index` | Mantém o que está no staging |
| `-p`, `--patch` | Escolhe trechos interativamente |
| `git stash list` | Lista os stashes |
| `git stash show -p [stash@{n}]` | Mostra o conteúdo |
| `git stash apply [stash@{n}]` | Reaplica **mantendo** o stash |
| `git stash pop [stash@{n}]` | Reaplica e **remove** o stash |
| `git stash drop [stash@{n}]` | Apaga um stash |
| `git stash clear` | Apaga **todos** |
| `git stash branch <nome> [stash@{n}]` | Cria uma branch a partir do stash |

## Exemplos reais
**1. Guardar e voltar**
```bash
$ git status -s
 M app.py
$ git stash push -m "wip busca"
Saved working directory and index state On feature/busca: wip busca
$ git status -s
$ git switch main          # troca livre, sem commit
```

**2. Listar**
```bash
$ git stash list
stash@{0}: On feature/busca: wip busca
stash@{1}: WIP on main: 7d1e4b2 Adiciona tela de login
```

**3. Recuperar**
```bash
$ git switch feature/busca
$ git stash pop
On branch feature/busca
Changes not staged for commit:
	modified:   app.py

Dropped refs/stash@{0} (a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0)
```

**4. Incluir arquivos novos**
```bash
$ git stash push -u -m "inclui notas.txt"
```

**5. Só um arquivo**
```bash
$ git stash push -m "so o app" -- app.py
```

**6. Ver antes de aplicar**
```bash
$ git stash show -p stash@{1}
```

**7. Transformar em branch**
```bash
$ git stash branch feature/retomada stash@{0}
Switched to a new branch 'feature/retomada'
...
Dropped refs/stash@{0} (...)
```

## Erros comuns
> [!warning] `No local changes to save`
> Não há nada para guardar. Se os arquivos são **novos**, use `-u`.

> [!warning] Arquivos novos "sumiram" do stash
> Por padrão, **untracked não entram**. Use `git stash push -u`.

> [!warning] Conflito ao aplicar
> Se `pop` conflitar, o Git **mantém** o stash (`The stash entry is kept in case you need it again.`). Resolva os conflitos, `git add`, e depois `git stash drop`.

> [!warning] `stash clear` não tem volta fácil
> Só dá para recuperar via `git fsck --no-reflog | grep commit` ([[Recuperar commits perdidos]]).

## Dicas
> [!tip] Sempre dê nome
> `stash@{0}` genéricos viram mistério em uma semana. Use `-m`.

> [!tip] Stash não é arquivo morto
> É para uso **curto**. Para trabalho em andamento por dias, faça um commit em uma branch (pode ser *wip* e depois reescrito com [[Rebase interativo]]).

> [!tip] Pull com stash automático
> `git pull --autostash` guarda e restaura suas edições ao redor do pull.

Próximo: [[git cherry-pick]]

---
⬅️ Voltar ao MOC: [[MOC 14 - Git Avançado]]
