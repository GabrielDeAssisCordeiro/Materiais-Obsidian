---
titulo: "Projeto 03: Feature branch com Pull Request"
aliases:
  - "Feature branch e PR"
tags:
  - "gitgithub"
  - "projetos"
  - "pull-request"
  - "github"
  - "issues"
tipo: "projeto"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[MOC 09 - Pull Requests e Code Review]]"
  - "[[Criando um Pull Request]]"
  - "[[GitHub Flow]]"
  - "[[Issues]]"
---
# Projeto 03: Feature branch com Pull Request

> [!abstract] Resumo
> **Nível:** 🟡 intermediário · **Tempo:** 45–60 min · **Você vai praticar:** issue → branch → commits → PR → revisão → *squash and merge* → limpeza, no estilo [[GitHub Flow]].

## 🎯 Objetivo
Executar o ciclo completo de uma contribuição: planejar com uma issue, trabalhar em uma branch, abrir um Pull Request que **fecha a issue** e mesclá-lo.

## ✅ Pré-requisitos
- [[Projeto 01 - Primeiro repositório]] concluído (repositório `meu-primeiro-repo` no GitHub)
- Autenticação funcionando ([[Autenticação - HTTPS vs SSH]])
- (Opcional) GitHub CLI instalado ([[GitHub CLI - gh]])

## 🪜 Passo a passo

### 1. Crie a issue
No GitHub: **Issues → New issue**.
- **Título:** `Adicionar página SOBRE.md`
- **Descrição:** `Criar um arquivo SOBRE.md com uma breve apresentação do projeto.`
- Anote o número (ex.: **#1**).

Ou pelo terminal:
```bash
$ gh issue create --title "Adicionar página SOBRE.md" --body "Criar SOBRE.md com uma breve apresentação."
https://github.com/SEU-USUARIO/meu-primeiro-repo/issues/1
```

### 2. Atualize a `main` e crie a branch
```bash
$ cd meu-primeiro-repo
$ git switch main
$ git pull --ff-only
Already up to date.
$ git switch -c feature/1-pagina-sobre
Switched to a new branch 'feature/1-pagina-sobre'
```
(O nome segue [[Convenções de nomes - branches, tags e remotos]].)

### 3. Implemente em commits pequenos
```bash
$ printf "# Sobre\n\nEste repositório registra meus estudos de Git e GitHub.\n" > SOBRE.md
$ git add SOBRE.md
$ git commit -m "docs: adiciona página SOBRE.md"
[feature/1-pagina-sobre 5e6f7a8] docs: adiciona página SOBRE.md
 1 file changed, 3 insertions(+)
 create mode 100644 SOBRE.md

$ printf "\n## Autora\nAna Souza, estudante de desenvolvimento.\n" >> SOBRE.md
$ git commit -am "docs: inclui seção de autoria no SOBRE"
[feature/1-pagina-sobre 6f7a8b9] docs: inclui seção de autoria no SOBRE
 1 file changed, 3 insertions(+)

$ printf "\nVeja também a [página sobre](SOBRE.md).\n" >> README.md
$ git commit -am "docs: linka SOBRE no README"
```

### 4. Envie a branch
```bash
$ git push -u origin feature/1-pagina-sobre
remote: Create a pull request for 'feature/1-pagina-sobre' on GitHub by visiting:
remote:      https://github.com/SEU-USUARIO/meu-primeiro-repo/pull/new/feature/1-pagina-sobre
To github.com:SEU-USUARIO/meu-primeiro-repo.git
 * [new branch]      feature/1-pagina-sobre -> feature/1-pagina-sobre
branch 'feature/1-pagina-sobre' set up to track 'origin/feature/1-pagina-sobre'.
```

### 5. Abra o Pull Request
**Pelo site:** clique em **Compare & pull request**.
- **Título:** `docs: adiciona página SOBRE`
- **Descrição:**
```markdown
## O que muda
Adiciona `SOBRE.md` com apresentação e autoria, e linka no README.

## Como testar
Abrir `SOBRE.md` e conferir o link a partir do README.

Closes #1
```
**Ou pelo terminal:**
```bash
$ gh pr create --title "docs: adiciona página SOBRE" --body "Adiciona SOBRE.md. Closes #1" --base main
Creating pull request for feature/1-pagina-sobre into main in SEU-USUARIO/meu-primeiro-repo

https://github.com/SEU-USUARIO/meu-primeiro-repo/pull/2
```

### 6. Faça a sua própria revisão
Na aba **Files changed**:
- Passe o mouse sobre uma linha e clique em **+** para deixar um comentário (ex.: "Talvez detalhar mais aqui").
- Use **Add single comment** ou **Start a review**.
- Responda ao comentário com um novo commit:
```bash
$ printf "\nEste projeto faz parte do meu portfólio.\n" >> SOBRE.md
$ git commit -am "docs: detalha o objetivo do projeto"
$ git push
```
O PR se atualiza sozinho; clique em **Resolve conversation**.
> [!note] Sobre aprovar o próprio PR
> O GitHub não permite **aprovar** o próprio PR. Para treinar a aprovação, peça a alguém (ou use uma segunda conta de testes). Em repositórios pessoais sem regras, você pode mesclar mesmo assim.

### 7. Mescle com *squash*
Clique em **Squash and merge**, revise a mensagem (ex.: `docs: adiciona página SOBRE (#2)`) e confirme. Em seguida clique em **Delete branch**.

Ou:
```bash
$ gh pr merge 2 --squash --delete-branch
✓ Squashed and merged pull request #2 (docs: adiciona página SOBRE)
```

### 8. Sincronize e limpe
```bash
$ git switch main
$ git pull --ff-only
Updating c3d4e5f..7a8b9c0
Fast-forward
 README.md | 2 ++
 SOBRE.md  | 7 +++++++
 2 files changed, 9 insertions(+)
 create mode 100644 SOBRE.md
$ git log --oneline -3
7a8b9c0 (HEAD -> main, origin/main) docs: adiciona página SOBRE (#2)
c3d4e5f Documenta como usar o projeto
b2c3d4e Adiciona .gitignore
$ git branch -D feature/1-pagina-sobre
Deleted branch feature/1-pagina-sobre (was 8b9c0d1).
$ git fetch --prune
```
> [!note] Por que `-D`?
> Com *squash*, o Git não reconhece a branch como integrada e `-d` recusa. Como o PR foi mesclado, `-D` é seguro ([[Estratégias de merge em Pull Requests]]).

## 🏁 Resultado esperado
- A issue **#1** aparece **fechada automaticamente** e vinculada ao PR.
- O PR **#2** está **Merged**, com a branch apagada.
- A `main` tem **um** commit novo (o squash), e `git status` mostra `up to date`.
- Seu histórico de atividade no PR contém comentário(s) e commit(s) de ajuste.

## 🚀 Desafio extra
1. Crie `.github/pull_request_template.md` e abra outro PR com o template ([[Templates de Pull Request]]).
2. Abra um PR como **draft** e depois marque **Ready for review**.
3. Proteja a `main` exigindo PR ([[Proteção de branch e rulesets]]) e tente `git push origin main` para ver o erro `GH006`.
4. Convide uma pessoa colega como colaboradora e peça revisão.
5. Troque a estratégia para **Rebase and merge** em outro PR e compare o histórico.
6. Faça o mesmo ciclo usando só o `gh` ([[Cheat Sheet - GitHub CLI]]).

## ❓ Se algo deu errado
- "There isn't anything to compare" → [[Criando um Pull Request]]
- Conflitos no PR → [[Atualizando e resolvendo conflitos em um PR]]
- Push recusado na `main` → [[Erros de push]]

## ☑️ Checklist
- [ ] Issue criada e fechada via `Closes #N`
- [ ] Branch com nome padronizado
- [ ] PR com descrição clara
- [ ] Comentário de revisão respondido
- [ ] Merge com squash e branch apagada

Próximo projeto: [[Projeto 04 - Limpar histórico com rebase interativo]]

---
⬅️ Voltar ao MOC: [[MOC 17 - Projetos Práticos]]
