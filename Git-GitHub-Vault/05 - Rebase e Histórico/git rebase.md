---
titulo: "git rebase"
aliases:
  - "Rebase"
tags:
  - "gitgithub"
  - "rebase"
  - "historico"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Merge vs rebase]]"
  - "[[Rebase interativo]]"
  - "[[Reescrita segura do histórico]]"
  - "[[Resolvendo conflitos de merge]]"
---
# git rebase

> [!info] Para que serve
> **Reaplica** os commits da branch atual sobre outra base, criando commits novos. É a forma de "mudar o ponto de partida" da sua branch.

## Sintaxe
```bash
git rebase <base>
git rebase --onto <nova-base> <base-antiga> [<branch>]
git rebase -i <base>
git rebase --continue | --skip | --abort
```

## Opções principais
| Opção | O que faz |
|---|---|
| `<base>` | Reaplica os commits da branch atual sobre `<base>` |
| `-i`, `--interactive` | Abre a lista de commits para editar ([[Rebase interativo]]) |
| `--onto <nova> <antiga>` | Transplanta um trecho de commits para outra base |
| `--continue` | Segue depois de resolver um conflito |
| `--skip` | Pula o commit que está em conflito |
| `--abort` | Cancela tudo e volta ao estado original |
| `--autosquash` | Reordena commits `fixup!`/`squash!` automaticamente |
| `--root` | Reescreve a partir do primeiro commit |
| `--rebase-merges` | Preserva merges existentes ao reaplicar |

## Como funciona
1. O Git acha o **ancestral comum** entre sua branch e `<base>`.
2. "Guarda" os commits seus feitos depois dele.
3. Move sua branch para a ponta de `<base>`.
4. Reaplica seus commits **um por um**.

## Exemplos reais
**1. Atualizar a feature com a `main`**
```bash
$ git switch feature/login
$ git fetch origin
$ git rebase origin/main
Successfully rebased and updated refs/heads/feature/login.
```
Antes e depois:
```mermaid
gitGraph
    commit id: "A"
    branch feature
    checkout feature
    commit id: "C"
    commit id: "D"
    checkout main
    commit id: "E"
    commit id: "F"
```
```mermaid
gitGraph
    commit id: "A"
    commit id: "E"
    commit id: "F"
    branch feature
    checkout feature
    commit id: "C'"
    commit id: "D'"
```

**2. Rebase com conflito**
```bash
$ git rebase main
Auto-merging app.py
CONFLICT (content): Merge conflict in app.py
error: could not apply 9e8d7c6... Implementa busca
hint: Resolve all conflicts manually, mark them as resolved with
hint: "git add/rm <conflicted_files>", then run "git rebase --continue".
hint: You can instead skip this commit: run "git rebase --skip".
hint: To abort and get back to the state before "git rebase", run "git rebase --abort".
Could not apply 9e8d7c6... Implementa busca
```
Resolva o arquivo (veja [[Resolvendo conflitos de merge]]) e então:
```bash
$ git add app.py
$ git rebase --continue
Successfully rebased and updated refs/heads/feature/busca.
```

**3. Desistir**
```bash
$ git rebase --abort
```

**4. `--onto`: transplantar um trecho**
Situação: `feature-b` nasceu de `feature-a`, mas você quer que ela parta da `main`.
```bash
$ git rebase --onto main feature-a feature-b
Successfully rebased and updated refs/heads/feature-b.
```
Leitura: "pegue os commits de `feature-b` que **não estão em** `feature-a` e coloque-os sobre `main`".

**5. Ver como estava antes**
```bash
$ git reflog
$ git reset --hard ORIG_HEAD     # se o rebase deu errado e ainda não fez nada depois
```

## Durante o rebase
```bash
$ git status
interactive rebase in progress; onto 4b5c6d7
Last command done (1 command done):
   pick 9e8d7c6 Implementa busca
Next commands to do (1 remaining command):
   pick 5f4e3d2 Corrige typo
  (use "git rebase --edit-todo" to view and edit)
You are currently rebasing branch 'feature/busca' on '4b5c6d7'.
```
Em um rebase, o estado é "HEAD destacado" até terminar ([[HEAD e detached HEAD]]).

## Erros comuns
> [!warning] "ours" e "theirs" invertidos
> No rebase, **ours** = a base sobre a qual você está reaplicando e **theirs** = o seu commit sendo reaplicado.

> [!warning] Rebase de branch publicada
> Depois do rebase, `git push` é rejeitado (`non-fast-forward`) porque o histórico mudou. Use `git push --force-with-lease` **somente** em branches suas ([[Reescrita segura do histórico]]).

> [!warning] `fatal: It seems that there is already a rebase-merge directory`
> Há um rebase interrompido. Finalize com `--continue` ou cancele com `--abort`.

> [!warning] Mesmo conflito várias vezes
> Cada commit reaplicado pode conflitar de novo. Se o histórico da feature é grande, faça *squash* antes ou use `rerere`.

## Dicas
> [!tip] Segurança em primeiro lugar
> Antes de um rebase complicado, crie uma branch de backup: `git branch backup/feature-login`. Se algo der errado, volte a ela.

> [!tip] Configurar `pull` com rebase
> `git config --global pull.rebase true` faz `git pull` reaplicar seus commits locais sobre os remotos (útil em branches pessoais).

Próximo: [[Rebase interativo]]

---
⬅️ Voltar ao MOC: [[MOC 05 - Rebase e Histórico]]
