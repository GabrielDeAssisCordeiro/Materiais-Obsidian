---
titulo: "Erros de branches e HEAD"
aliases:
  - "Detached HEAD erro"
  - "Branch não encontrada"
tags:
  - "gitgithub"
  - "solucao-de-problemas"
  - "branches"
tipo: "guia"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[git branch]]"
  - "[[git switch]]"
  - "[[HEAD e detached HEAD]]"
  - "[[Recuperar commits perdidos]]"
---
# Erros de branches e HEAD

## `error: Your local changes to the following files would be overwritten by checkout`
```text
error: Your local changes to the following files would be overwritten by checkout:
	app.py
Please commit your changes or stash them before you switch branches.
Aborting
```
**Solução**
```bash
$ git stash
$ git switch outra-branch
$ git stash pop                         # depois, se quiser as edições de volta
```
Ou faça commit; ou descarte (`git restore app.py`, **perde edições**).

## `fatal: invalid reference: feature/x` / `error: pathspec 'x' did not match any file(s) known to git`
**Causa:** a branch não existe localmente (nome errado ou ainda não baixada).
**Solução**
```bash
$ git branch -a                  # lista locais e remotas
$ git fetch origin
$ git switch feature/x           # cria a local rastreando origin/feature/x
```

## `fatal: A branch named 'x' already exists.`
**Solução:** troque para a existente (`git switch x`), escolha outro nome, ou renomeie/apague a antiga (`git branch -m`, `git branch -d`).

## `error: Cannot delete branch 'x' checked out at '...'`
**Causa:** você está **na** branch (ou ela está aberta em outra worktree).
**Solução:** `git switch main` e apague depois (`git branch -d x`).

## `error: The branch 'x' is not fully merged.`
**Causa:** `-d` recusa apagar branch com commits fora da atual.
**Solução:** se tem certeza de que pode perdê-los: `git branch -D x`. Caso contrário, faça merge antes. Com *squash and merge* no GitHub, o Git não reconhece o merge: confirme no PR e use `-D`.

## `fatal: 'x' is not a valid branch name`
**Causa:** nome com espaços ou caracteres proibidos.
**Solução:** use hífens e letras; veja [[Convenções de nomes - branches, tags e remotos]].

## Estou em `HEAD detached at ...`
```bash
$ git status
HEAD detached at 3f2a9c1
```
**Se não fez commits:** `git switch -` ou `git switch main`.
**Se fez commits e quer guardá-los:**
```bash
$ git switch -c minha-branch
```
**Se já saiu e viu o aviso "leaving 1 commit behind":**
```bash
$ git branch recuperada 4a5b6c7
```
([[HEAD e detached HEAD]], [[Recuperar commits perdidos]])

## A branch `main` virou `master` (ou vice-versa)
```bash
$ git branch -m master main
$ git push -u origin main
$ git push origin --delete master        # depois de mudar a branch padrão no GitHub
```
Avise a equipe e atualize a branch padrão em **Settings → Branches**.

## Branch some depois de `git fetch --prune`
A branch foi **apagada no remoto**. A local continua existindo. Para listar as órfãs:
```bash
$ git branch -vv | grep ': gone]'
```

## Não vejo a branch do colega
```bash
$ git fetch --all --prune
$ git branch -r
```

## `Your branch is ahead of 'origin/main' by N commits.`
Informativo: você tem commits **não enviados**. `git push`.

## `Your branch and 'origin/main' have diverged`
Os dois lados têm commits novos. `git pull --rebase` (ou merge) ([[Erros de pull e merge]]).

## Perdi uma branch inteira
`git reflog` e `git branch <nome> <hash>` ([[Recuperar commits perdidos]]).

## Mudei de branch e meus arquivos "sumiram"
Eles estão em outra branch. Volte com `git switch -` ou veja `git branch -a`. Nada foi apagado.

Próximo: [[Desempenho e tamanho do repositório]]

---
⬅️ Voltar ao MOC: [[MOC 16 - Solução de Problemas]]
