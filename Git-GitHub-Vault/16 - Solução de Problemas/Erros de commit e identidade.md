---
titulo: "Erros de commit e identidade"
aliases:
  - "Author identity unknown"
  - "Commit abortado"
tags:
  - "gitgithub"
  - "solucao-de-problemas"
  - "commit"
  - "configuracao"
tipo: "guia"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[git commit]]"
  - "[[Configurar identidade]]"
  - "[[Configurar o editor padrão]]"
  - "[[Git hooks]]"
---
# Erros de commit e identidade

## `Author identity unknown` / `unable to auto-detect email address`
```text
Author identity unknown

*** Please tell me who you are.

Run

  git config --global user.email "you@example.com"
  git config --global user.name "Your Name"

fatal: unable to auto-detect email address (got 'ana@pc.(none)')
```
**Solução**
```bash
$ git config --global user.name "Ana Souza"
$ git config --global user.email "ana@exemplo.com"
```
([[Configurar identidade]])

## `nothing to commit, working tree clean`
**Causa:** não há mudanças. Verifique se salvou o arquivo, se está na pasta/branch certa e se ele não está no `.gitignore`.
```bash
$ git status --ignored
$ git check-ignore -v arquivo
```

## `no changes added to commit (use "git add" and/or "git commit -a")`
**Causa:** há modificações, mas **nenhuma foi preparada**.
**Solução:** `git add <arquivos>` (ou `git commit -am "msg"` para arquivos já rastreados).

## `Aborting commit due to empty commit message.`
**Causas:** mensagem vazia (só comentários `#`) ou o editor **não esperou** (falta `--wait` no VS Code).
**Solução:** escreva a mensagem ou ajuste o editor:
```bash
$ git config --global core.editor "code --wait"
```
([[Configurar o editor padrão]])

## O editor abre e fico preso (Vim)
Pressione `Esc`, digite `:wq` e `Enter` (salvar e sair) ou `:q!` (sair sem salvar). Para evitar: `git commit -m "mensagem"` ou configure outro editor.

## `error: gpg failed to sign the data` / `fatal: failed to write commit object`
**Causas:** GPG não configurado, falta `GPG_TTY`, chave expirada ou ID errado.
**Solução**
```bash
$ export GPG_TTY=$(tty)
$ gpg --list-secret-keys --keyid-format=long
$ git config --global user.signingkey <ID-da-chave>
```
Para commitar **sem assinar** temporariamente: `git -c commit.gpgsign=false commit -m "msg"`. Veja [[Commits assinados com GPG]] e [[Commits assinados com SSH]].

## Hook bloqueou o commit
```text
Remova marcadores de conflito/console.log antes de commitar.
```
**Causa:** um hook (`pre-commit` ou `commit-msg`) falhou.
**Solução:** corrija o que o hook indica. Em último caso, `git commit --no-verify` (mas o CI ainda cobrará) ([[Git hooks]]).

## `fatal: cannot do a partial commit during a merge.`
**Causa:** durante um merge com conflitos, você tentou `git commit arquivo`.
**Solução:** resolva tudo, `git add` e rode `git commit` **sem** caminhos.

## `error: pathspec '...' did not match any file(s) known to git`
**Causa:** nome do arquivo errado/inexistente ou arquivo ainda não rastreado.
**Solução:** confira com `git status`; para arquivos novos, `git add` antes.

## Commit saiu com autor/e-mail errado
```bash
$ git commit --amend --reset-author --no-edit        # último commit, não publicado
```
Para vários commits: `git rebase -i` ou `git filter-repo --mailmap` ([[Reescrita segura do histórico]]).

## Esqueci algo no último commit
```bash
$ git add arquivo-esquecido
$ git commit --amend --no-edit
```
([[git commit --amend]])

## Commitei na branch errada
```bash
$ git branch correta           # a nova branch guarda o commit
$ git reset --hard HEAD~1      # a atual volta um commit (apenas se NÃO publicou)
$ git switch correta
```
([[Guia - como desfazer cada situação]])

## Commitei um arquivo que não devia (ou um segredo)
- Ainda **local**: `git rm --cached arquivo` + `git commit --amend`.
- Já **publicado**, se for segredo: **revogue** e siga [[Vazamento de segredos e credenciais]].

## Mensagem de commit com acentos aparece estranha (`Ã§Ã£`)
**Causa:** codificação diferente no terminal/editor.
**Solução:** use UTF-8 no terminal e `git config --global i18n.commitEncoding utf-8`.

## `warning: LF will be replaced by CRLF`
Aviso informativo sobre fim de linha. Veja [[Line endings e .gitattributes]].

Próximo: [[Erros de repositório e arquivos]]

---
⬅️ Voltar ao MOC: [[MOC 16 - Solução de Problemas]]
