---
titulo: "Criando um Pull Request"
aliases:
  - "Abrir Pull Request"
  - "gh pr create"
tags:
  - "gitgithub"
  - "pull-request"
  - "github"
tipo: "guia"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[Pull Requests - conceito e fluxo]]"
  - "[[Boas práticas para Pull Requests]]"
  - "[[Templates de Pull Request]]"
  - "[[GitHub CLI - gh]]"
---
# Criando um Pull Request

## 1. Prepare a branch
```bash
$ git switch main
$ git pull --ff-only
$ git switch -c feature/busca
# ... edita, testa, commita ...
$ git add -p
$ git commit -m "Adiciona busca por nome"
$ git push -u origin feature/busca
remote:
remote: Create a pull request for 'feature/busca' on GitHub by visiting:
remote:      https://github.com/anasouza/meu-projeto/pull/new/feature/busca
remote:
To github.com:anasouza/meu-projeto.git
 * [new branch]      feature/busca -> feature/busca
branch 'feature/busca' set up to track 'origin/feature/busca'.
```
O próprio `push` imprime o link para abrir o PR.

## 2. Abra o PR pela interface
1. Na página do repositório, clique em **Compare & pull request** (faixa amarela) ou vá em **Pull requests → New pull request**.
2. Confira **base** (`main`) e **compare** (`feature/busca`).
3. Escreva **título** e **descrição** ([[Boas práticas para Pull Requests]]).
4. Na lateral: **Reviewers**, **Assignees**, **Labels**, **Projects**, **Milestone**.
5. Use **Create pull request** ou, no menu da seta, **Create draft pull request**.

## 3. Ou pela linha de comando
```bash
$ gh pr create --title "Adiciona busca por nome" \
               --body "Implementa busca por nome na tela inicial. Closes #12" \
               --base main --reviewer maria
Creating pull request for feature/busca into main in anasouza/meu-projeto

https://github.com/anasouza/meu-projeto/pull/15
```
| Opção | Efeito |
|---|---|
| `--fill` | Título e corpo a partir dos commits |
| `--draft` | Cria como rascunho |
| `--reviewer`, `--assignee`, `--label` | Metadados |
| `--web` | Abre o formulário no navegador |

## Fechar issues automaticamente
Palavras-chave na **descrição do PR** (ou em mensagens de commit que chegam à branch padrão):
```text
Closes #12
Fixes #12
Resolves #12
```
Quando o PR é mesclado na branch padrão, a issue **#12** é fechada. Veja [[MOC 11 - Issues e Projects]].

## Draft e "Ready for review"
- **Draft**: não pode ser mesclado; sinaliza trabalho em andamento; não notifica revisores obrigatórios (CODEOWNERS) até ficar pronto.
- Quando terminar: botão **Ready for review** (ou `gh pr ready`).

## Acompanhando
```bash
$ gh pr status
$ gh pr checks 15
$ gh pr view 15 --comments
```

## Erros comuns
> [!warning] "There isn't anything to compare"
> A branch `compare` não tem commits novos em relação à `base`, ou você escolheu as branches ao contrário. Confira com `git log main..feature/busca`.

> [!warning] "Can't automatically merge"
> Há conflitos com a base. Resolva ([[Atualizando e resolvendo conflitos em um PR]]).

> [!warning] PR aberto para a branch errada
> Mude a base em **Edit** (ao lado do título) em vez de fechar e recriar.

> [!warning] Incluí commits que não eram meus
> A branch partiu de outra branch/versão antiga da `main`. Reaplique com `git rebase --onto main <base-antiga>` ([[git rebase]]).

## Dicas
> [!tip] Revise o seu próprio PR primeiro
> Leia a aba **Files changed** antes de pedir revisão: você achará erros bobos e comentará pontos sutis.

> [!tip] Um PR, um propósito
> Evita PRs gigantes e revisões demoradas.

Próximo: [[Code review]]

---
⬅️ Voltar ao MOC: [[MOC 09 - Pull Requests e Code Review]]
