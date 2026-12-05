---
titulo: "Cheat Sheet - Branches, merge e rebase"
aliases:
  - "Cheatsheet branches"
  - "Cheatsheet - Branches, merge e rebase"
tags:
  - "gitgithub"
  - "referencia"
  - "cheat-sheet"
  - "branches"
  - "rebase"
tipo: "referencia"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Cheat Sheet - Comandos essenciais]]"
  - "[[Cheat Sheet - Desfazer e recuperar]]"
  - "[[git merge]]"
  - "[[git rebase]]"
---
# Cheat Sheet - Branches, merge e rebase

## Branches
```bash
git branch                        # listar
git branch -vv                    # com upstream e último commit
git branch -a                     # locais e remotas
git switch <branch>               # trocar
git switch -c <nova>              # criar e trocar
git switch -                      # voltar à anterior
git branch -m <novo-nome>         # renomear a atual
git branch -d <branch>            # apagar (integrada)
git branch -D <branch>            # apagar à força
git push origin --delete <branch> # apagar no remoto
```

## Merge
```bash
git switch main
git merge <branch>                # integra
git merge --no-ff <branch>        # sempre cria commit de merge
git merge --squash <branch>       # junta em um commit (depois commitar)
git merge --abort                 # cancela (com conflitos)
```
**Conflito:** editar arquivos → `git add <arq>` → `git commit` (ou `git merge --continue`).

## Rebase
```bash
git rebase main                   # reaplica a branch atual sobre a main
git rebase -i HEAD~4              # edita os últimos 4 commits
git rebase --onto main <velha> <branch>
git rebase --continue | --skip | --abort
git commit --fixup <hash>         # + git rebase -i --autosquash <base>
git push --force-with-lease       # após reescrever (branch sua)
```

## Comandos do rebase interativo
| Verbo | Efeito |
|---|---|
| `pick` | Mantém |
| `reword` | Muda a mensagem |
| `edit` | Para para alterar/dividir |
| `squash` | Junta ao anterior (une mensagens) |
| `fixup` | Junta ao anterior (descarta mensagem) |
| `drop` | Remove o commit |

## Merge vs rebase
| | Merge | Rebase |
|---|---|---|
| Histórico | Fiel | Linear |
| Reescreve commits | Não | **Sim** |
| Em branch compartilhada | ✅ | ❌ |

## Outros
```bash
git cherry-pick -x <hash>         # copiar um commit
git stash push -u -m "wip"        # guardar edições
git stash pop                     # recuperar
git worktree add ../x -b nova main
git log main..feature --oneline   # o que a feature tem a mais
git diff main...feature           # mudanças da feature desde a bifurcação
```

Detalhes: [[MOC 04 - Branches e Merge]] · [[MOC 05 - Rebase e Histórico]] · [[MOC 14 - Git Avançado]]

---
⬅️ Voltar ao MOC: [[MOC 19 - Referências]]
