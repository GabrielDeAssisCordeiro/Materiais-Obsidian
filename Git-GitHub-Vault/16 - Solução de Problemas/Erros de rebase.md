---
titulo: "Erros de rebase"
aliases:
  - "Rebase em andamento"
  - "rebase --abort"
tags:
  - "gitgithub"
  - "solucao-de-problemas"
  - "rebase"
tipo: "guia"
nivel: "avancado"
criado: "2026-11-18"
relacionados:
  - "[[git rebase]]"
  - "[[Rebase interativo]]"
  - "[[git reflog]]"
  - "[[Reescrita segura do histórico]]"
---
# Erros de rebase

> [!tip] Rede de segurança
> Antes de qualquer rebase arriscado: `git branch backup/minha-branch`. Se algo der errado, `git rebase --abort` ou `git reset --hard backup/minha-branch`. O [[git reflog|reflog]] também guarda o estado anterior.

## Estou "no meio" de um rebase e não sei sair
```bash
$ git status
interactive rebase in progress; onto 4b5c6d7
Last command done (1 command done):
   pick 9e8d7c6 Implementa busca
You are currently rebasing branch 'feature/busca' on '4b5c6d7'.
```
**Opções**
| Quero | Comando |
|---|---|
| Continuar depois de resolver conflitos | `git add <arquivos>` + `git rebase --continue` |
| Pular este commit | `git rebase --skip` |
| **Cancelar tudo** e voltar ao início | `git rebase --abort` |
| Editar a lista de tarefas | `git rebase --edit-todo` |

## `CONFLICT ... error: could not apply 9e8d7c6...`
```text
error: could not apply 9e8d7c6... Implementa busca
hint: Resolve all conflicts manually, mark them as resolved with
hint: "git add/rm <conflicted_files>", then run "git rebase --continue".
```
**Solução:** edite os arquivos (remova `<<<<<<<`, `=======`, `>>>>>>>`), `git add`, `git rebase --continue`. Repita para cada commit que conflitar ([[Resolvendo conflitos de merge]]).

> [!warning] `ours` e `theirs` invertidos
> No rebase, **`ours`** é a base (a branch sobre a qual você reaplica) e **`theirs`** é o **seu commit** sendo reaplicado.

## `fatal: It seems that there is already a rebase-merge directory`
```text
fatal: It seems that there is already a rebase-merge directory, and
I wonder if you are in the middle of another rebase.  If that is the
case, please try
	git rebase (--continue | --abort | --skip)
If that is not the case, please
	rm -fr ".git/rebase-merge"
and run me again.  I am stopping in case you still have something
valuable there.
```
**Solução:** `git rebase --abort`. Só se isso falhar e você tiver certeza de que não há rebase ativo: `rm -rf .git/rebase-merge` (ou `.git/rebase-apply`).

## `error: cannot rebase: You have unstaged changes.`
```text
error: cannot rebase: You have unstaged changes.
error: Please commit or stash them.
```
**Solução**
```bash
$ git stash
$ git rebase main
$ git stash pop
```
Ou `git rebase --autostash main`, ou `git config --global rebase.autoStash true`.

## `Nothing to do` ao abrir o `rebase -i`
**Causa:** a lista ficou vazia (todas as linhas apagadas) ou o intervalo não tem commits.
**Solução:** use `git log --oneline` e passe um `HEAD~N` válido.

## `error: cannot 'squash' without a previous commit`
**Causa:** a primeira linha da lista está como `squash`/`fixup`.
**Solução:** troque a primeira por `pick`.

## Perdi commits depois do rebase
**Causa:** apagou linhas na lista (`drop`) ou o rebase pulou commits vazios.
**Solução**
```bash
$ git reflog
b1c2d3e HEAD@{0}: rebase (finish): returning to refs/heads/feature
9e8d7c6 HEAD@{8}: checkout: moving from main to feature
$ git reset --hard HEAD@{8}          # volta ao estado antes do rebase
```
Veja [[Recuperar commits perdidos]].

## O push falha depois do rebase
```text
 ! [rejected]        feature/busca -> feature/busca (non-fast-forward)
```
**Causa:** o rebase reescreveu os commits; o remoto tem a versão antiga.
**Solução:** `git push --force-with-lease` **somente** em branch sua ([[Reescrita segura do histórico]]).

## Conflitos repetidos a cada commit
**Causas:** muitos commits pequenos tocando a mesma região.
**Soluções**
- `git config --global rerere.enabled true` (reaproveita resoluções).
- Faça *squash* dos commits antes de reaplicar (`rebase -i`) ([[Squash e fixup]]).
- Considere `git merge` em vez de rebase para esse caso.

## Estou em "detached HEAD" durante o rebase
É **normal**: durante o rebase, o HEAD fica destacado até o fim; ao terminar, o Git volta para a branch.

## Rebase de branch compartilhada deu problema
Comunique a equipe. Peça que cada pessoa salve o trabalho (`git branch backup`) e execute:
```bash
$ git fetch origin
$ git switch feature/compartilhada
$ git reset --hard origin/feature/compartilhada
```
(Perde commits locais não enviados; por isso o backup antes.)

Próximo: [[Erros de commit e identidade]]

---
⬅️ Voltar ao MOC: [[MOC 16 - Solução de Problemas]]
