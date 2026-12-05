---
titulo: "Erros de pull e merge"
aliases:
  - "Divergent branches"
  - "Conflito no pull"
  - "unrelated histories"
tags:
  - "gitgithub"
  - "solucao-de-problemas"
  - "remoto"
  - "merge"
tipo: "guia"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[git pull]]"
  - "[[git merge]]"
  - "[[Resolvendo conflitos de merge]]"
  - "[[Guia de diagnóstico]]"
---
# Erros de pull e merge

## `hint: You have divergent branches and need to specify how to reconcile them.`
```text
hint: You have divergent branches and need to specify how to reconcile them.
hint: You can do so by running one of the following commands sometime before
hint: your next pull:
hint:
hint:   git config pull.rebase false  # merge
hint:   git config pull.rebase true   # rebase
hint:   git config pull.ff only       # fast-forward only
fatal: Need to specify how to reconcile divergent branches.
```
**Causa:** sua branch e a remota têm commits diferentes e o Git precisa saber como combiná-los.

**Solução**
```bash
$ git pull --no-rebase        # merge desta vez
$ git pull --rebase           # rebase desta vez
$ git config --global pull.rebase false     # defina o padrão (ou true / ff only)
```
Veja [[Merge vs rebase]].

## `error: Your local changes to the following files would be overwritten by merge`
```text
error: Your local changes to the following files would be overwritten by merge:
	app.py
Please commit your changes or stash them before you merge.
Aborting
```
**Causa:** há edições não commitadas nos mesmos arquivos que o pull alteraria.

**Solução**
```bash
$ git stash
$ git pull
$ git stash pop           # pode gerar conflitos; resolva
```
Ou `git pull --autostash`; ou faça commit antes ([[git stash]]).

## `CONFLICT (content): Merge conflict in ...`
**Causa:** as duas versões alteraram a mesma região.

**Solução:** resolver conflito: editar, `git add`, `git commit` (ou `git merge --continue`). Para desistir: `git merge --abort` ([[Resolvendo conflitos de merge]]).

## `error: You have not concluded your merge (MERGE_HEAD exists).`
```text
error: You have not concluded your merge (MERGE_HEAD exists).
hint: Please, commit your changes before merging.
fatal: Exiting because of unfinished merge.
```
**Causa:** há um merge anterior **parado** com conflitos.

**Solução**
```bash
$ git status                 # veja os arquivos em conflito
# resolva + git add + git commit
$ git merge --abort          # ou desista do merge anterior
```

## `fatal: Exiting because of an unresolved conflict.` / `Pulling is not possible because you have unmerged files.`
**Causa:** arquivos com conflito ainda marcados como "unmerged".

**Solução:** edite os arquivos, `git add <arquivo>` em cada um; depois `git commit`.

## `fatal: refusing to merge unrelated histories`
**Causa:** os dois históricos não têm ancestral comum (ex.: repositório local novo + repositório do GitHub criado com README).

**Solução** (se for intencional):
```bash
$ git pull origin main --allow-unrelated-histories
```
Resolva eventuais conflitos (geralmente em `README.md` e `.gitignore`), commite e envie.

## `fatal: Not possible to fast-forward, aborting.`
**Causa:** `pull.ff only` (ou `--ff-only`) ativo, mas as branches divergiram.

**Solução:** `git pull --rebase` ou `git merge` explicitamente.

## `fatal: couldn't find remote ref X` / `fatal: 'origin' does not appear to be a git repository`
**Causa:** a branch não existe no remoto, ou o remoto não está configurado.

**Solução**
```bash
$ git remote -v
$ git ls-remote --heads origin       # branches disponíveis no remoto
$ git fetch origin
```

## `There is no tracking information for the current branch.`
**Solução**
```bash
$ git branch --set-upstream-to=origin/main main
```
([[Branches de rastreamento e upstream]])

## `Automatic merge failed; fix conflicts and then commit the result.` depois de um `git pull`
É o mesmo que um conflito de merge. Siga [[Resolvendo conflitos de merge]]. Se quiser **voltar ao estado anterior ao pull**:
```bash
$ git merge --abort
# ou, se o merge já foi concluído e você quer desfazer:
$ git reset --hard ORIG_HEAD
```

## Arquivos "modificados" sem que eu tenha mexido (após pull)
**Causas comuns:** diferenças de **fim de linha** (CRLF/LF) ou de **permissões** (`filemode`).
```bash
$ git diff --stat                       # tamanho das mudanças
$ git ls-files --eol                    # veja os fins de linha
$ git config core.fileMode false        # se for só permissão (WSL/Windows)
```
Veja [[Line endings e .gitattributes]].

## Prevenção
- `git fetch` + `git log main..origin/main` antes de integrar.
- `pull.rebase` ou `pull.ff` configurado.
- Diretório limpo antes do pull (`git status`).
- Branches curtas e integração frequente.

Próximo: [[Erros de rebase]]

---
⬅️ Voltar ao MOC: [[MOC 16 - Solução de Problemas]]
