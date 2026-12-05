---
titulo: "Cheat Sheet - Desfazer e recuperar"
aliases:
  - "Cheatsheet desfazer"
  - "Cheatsheet - Desfazer e recuperar"
tags:
  - "gitgithub"
  - "referencia"
  - "cheat-sheet"
  - "desfazer"
tipo: "referencia"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Cheat Sheet - Branches, merge e rebase]]"
  - "[[Guia - como desfazer cada situação]]"
  - "[[git reflog]]"
---
# Cheat Sheet - Desfazer e recuperar

| Situação | Comando |
|---|---|
| Descartar edições de um arquivo | `git restore arquivo` ⚠️ |
| Tirar do staging | `git restore --staged arquivo` |
| Restaurar de outro commit | `git restore --source=<hash> arquivo` |
| Corrigir a mensagem do último commit | `git commit --amend -m "nova"` |
| Incluir algo esquecido no último commit | `git add arq && git commit --amend --no-edit` |
| Desfazer último commit, mantendo preparado | `git reset --soft HEAD~1` |
| Desfazer último commit, mantendo edições | `git reset HEAD~1` |
| Desfazer último commit e descartar | `git reset --hard HEAD~1` ⚠️ |
| Desfazer commit já publicado | `git revert <hash>` |
| Reverter um merge | `git revert -m 1 <hash>` |
| Cancelar merge/rebase/cherry-pick | `git merge --abort` / `git rebase --abort` / `git cherry-pick --abort` |
| Desfazer merge não publicado | `git reset --hard ORIG_HEAD` ⚠️ |
| Apagar arquivos não rastreados | `git clean -nd` → `git clean -fd` ⚠️ |
| Voltar ao estado do remoto | `git fetch && git reset --hard origin/main` ⚠️ |
| Ver onde HEAD esteve | `git reflog` |
| Recuperar commit "perdido" | `git branch recuperada <hash>` |
| Recuperar branch apagada | `git branch <nome> <hash>` |

⚠️ = pode perder edições não commitadas.

## Modos do `reset`
| Modo | HEAD/branch | Staging | Arquivos |
|---|:---:|:---:|:---:|
| `--soft` | ✅ | ❌ | ❌ |
| `--mixed` (padrão) | ✅ | ✅ | ❌ |
| `--hard` | ✅ | ✅ | ✅ |

## Receita: commit na branch errada
```bash
git branch correta
git reset --hard HEAD~1        # só se NÃO publicou
git switch correta
```

## Receita: salvar tudo antes de arriscar
```bash
git branch backup/antes
git stash push -u -m "backup"
```

## Segredo commitado?
1. **Revogue** a credencial.
2. Limpe o histórico (`git filter-repo`).
3. `push --force` e avise a equipe.

Detalhes: [[Guia - como desfazer cada situação]] · [[Recuperar commits perdidos]] · [[Vazamento de segredos e credenciais]]

---
⬅️ Voltar ao MOC: [[MOC 19 - Referências]]
