---
titulo: "Erros de push"
aliases:
  - "Push rejeitado"
  - "non-fast-forward"
  - "GH006"
tags:
  - "gitgithub"
  - "solucao-de-problemas"
  - "remoto"
tipo: "guia"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[git push]]"
  - "[[Reescrita segura do histórico]]"
  - "[[Branches de rastreamento e upstream]]"
  - "[[Git LFS]]"
---
# Erros de push

## `! [rejected] ... (non-fast-forward)` / `(fetch first)`
```text
 ! [rejected]        main -> main (fetch first)
error: failed to push some refs to 'github.com:anasouza/meu-projeto.git'
hint: Updates were rejected because the remote contains work that you do
hint: not have locally. This is usually caused by another repository pushing
hint: to the same ref. You may want to first integrate the remote changes
hint: (e.g., 'git pull ...') before pushing again.
```
**Causa:** o remoto tem commits que você não tem (alguém enviou antes), ou você reescreveu histórico (rebase/amend).

**Solução**
```bash
$ git pull --rebase        # ou: git pull (merge)
# resolva conflitos, se houver
$ git push
```
Se você **reescreveu** o histórico de **uma branch só sua**: `git push --force-with-lease` ([[Reescrita segura do histórico]]). **Nunca** `--force` na `main`.

## `fatal: The current branch X has no upstream branch.`
```text
fatal: The current branch feature/login has no upstream branch.
To push the current branch and set the remote as upstream, use

    git push --set-upstream origin feature/login
```
**Solução**
```bash
$ git push -u origin feature/login
$ git config --global push.autoSetupRemote true      # evita no futuro
```

## `error: src refspec main does not match any`
```text
error: src refspec main does not match any
error: failed to push some refs to 'github.com:anasouza/meu-projeto.git'
```
**Causa:** não existe branch com esse nome localmente — normalmente **ainda não há commits**, ou a branch se chama `master`.

**Solução**
```bash
$ git log --oneline            # há commits?
$ git branch                   # qual é o nome da branch?
$ git branch -M main           # renomeia para main, se necessário
$ git push -u origin main
```

## `remote: error: GH006: Protected branch update failed`
```text
remote: error: GH006: Protected branch update failed for refs/heads/main.
remote: error: Changes must be made through a pull request.
```
**Causa:** a branch é **protegida**. 

**Solução:** crie uma branch, envie-a e abra um **PR** ([[Proteção de branch e rulesets]]). Se commitou na `main` local por engano:
```bash
$ git branch feature/minha-mudanca        # guarda o commit numa branch
$ git reset --hard origin/main            # main local volta ao remoto
$ git switch feature/minha-mudanca
$ git push -u origin feature/minha-mudanca
```

## `remote: error: GH013: Repository rule violations found` (push protection / rulesets)
```text
remote: error: GH013: Repository rule violations found for refs/heads/main.
remote: - GITHUB PUSH PROTECTION
remote:   Push cannot contain secrets
```
**Causa:** o GitHub detectou um **segredo** no push (ou outra regra do *ruleset* foi violada).

**Solução:** remova o segredo do commit (`git commit --amend` ou `rebase -i`), **revogue-o** e envie de novo ([[Vazamento de segredos e credenciais]]). Para regras de ruleset, leia a mensagem completa: ela diz qual regra falhou.

## `remote: error: GH007: Your push would publish a private email address.`
**Causa:** seus commits usam um e-mail que você marcou como **privado** no GitHub.

**Solução**
```bash
$ git config --global user.email "12345678+anasouza@users.noreply.github.com"
$ git commit --amend --reset-author --no-edit      # último commit
$ git push
```
Para vários commits, use `rebase -i` ([[Configurar identidade]]).

## `remote: error: File X is 120.00 MB; this exceeds GitHub's file size limit of 100.00 MB`
**Causa:** arquivo maior que 100 MB commitado.

**Solução**
- Se o commit **ainda não foi enviado**: `git rm --cached arquivo`, `git commit --amend` (ou `rebase -i`) para tirá-lo do histórico local.
- Para arquivos que devem ser versionados: [[Git LFS]] (`git lfs migrate import`).
- Se já está em vários commits: `git filter-repo` ([[Vazamento de segredos e credenciais]] mostra o uso).

## `error: RPC failed; HTTP 400` / `send-pack: unexpected disconnect while reading sideband packet` / `The remote end hung up unexpectedly`
**Causa:** push muito grande por HTTPS, conexão instável ou limite do servidor.

**Solução**
```bash
$ git config http.postBuffer 524288000       # buffer de 500 MB
$ git push
```
Alternativas: usar SSH, enviar em partes (`git push origin <hash-intermediario>:refs/heads/main`), ou mover arquivos grandes para LFS.

## `error: failed to push some refs` (genérica)
Leia as **linhas acima** dela: ali está o motivo real (rejected, hook, permissão, regra).

## `remote: error: refusing to allow a Personal Access Token to create or update workflow ... without 'workflow' scope`
**Causa:** o push altera `.github/workflows/*` e o token não tem permissão para isso.

**Solução:** use um token com escopo `workflow` (classic) ou permissão *Workflows: Read and write* (fine-grained), ou envie via SSH.

## `error: failed to push some refs ... (hook declined)` / `pre-receive hook declined`
**Causa:** regra do servidor (política da organização, regra de nome de branch, mensagem de commit inválida etc.).

**Solução:** leia as linhas `remote:` que explicam a regra e ajuste (nome da branch, assinatura, padrão de commit).

## Depois de resolver
```bash
$ git status -sb       # ## main...origin/main  (sem ahead/behind)
```

Próximo: [[Erros de pull e merge]]

---
⬅️ Voltar ao MOC: [[MOC 16 - Solução de Problemas]]
