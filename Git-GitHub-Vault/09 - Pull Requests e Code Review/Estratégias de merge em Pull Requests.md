---
titulo: "Estratégias de merge em Pull Requests"
aliases:
  - "Squash and merge"
  - "Rebase and merge"
  - "Create a merge commit"
tags:
  - "gitgithub"
  - "pull-request"
  - "merge"
  - "rebase"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Fast-forward vs merge commit]]"
  - "[[Squash e fixup]]"
  - "[[Merge vs rebase]]"
  - "[[MOC 10 - Fluxos de Trabalho]]"
---
# Estratégias de merge em Pull Requests

No botão de merge do PR, o GitHub oferece **três estratégias**. Cada uma deixa um histórico diferente na `main`.

## Comparação
| Opção no GitHub | Equivalente no Git | Resultado na `main` |
|---|---|---|
| **Create a merge commit** | `git merge --no-ff` | Mantém **todos** os commits da branch + um commit de merge |
| **Squash and merge** | `git merge --squash` + commit | **Um único commit** com as mudanças do PR |
| **Rebase and merge** | `git rebase` + fast-forward | Os commits da branch **reaplicados** linearmente (novos hashes), sem commit de merge |

```mermaid
gitGraph
    commit id: "A"
    commit id: "B"
    branch feature
    checkout feature
    commit id: "c1"
    commit id: "c2"
    checkout main
    commit id: "C"
    merge feature id: "M (merge commit)"
```
*Merge commit.*

```mermaid
gitGraph
    commit id: "A"
    commit id: "B"
    commit id: "C"
    commit id: "c1+c2 (squash)"
```
*Squash and merge.*

```mermaid
gitGraph
    commit id: "A"
    commit id: "B"
    commit id: "C"
    commit id: "c1'"
    commit id: "c2'"
```
*Rebase and merge.*

## Quando usar cada uma
| Estratégia | Vantagens | Desvantagens | Boa para |
|---|---|---|---|
| **Merge commit** | Preserva o histórico real e a autoria de cada commit; fácil de reverter a feature (`revert -m 1`) | Histórico mais ramificado | Branches com commits bem feitos |
| **Squash and merge** | Histórico limpo: **1 PR = 1 commit**; esconde commits "wip" | Perde commits intermediários e atribuição fina | Maioria das equipes; PRs com muitos ajustes |
| **Rebase and merge** | Histórico linear com commits individuais | Reescreve hashes; mais sensível a conflitos | Equipes que cuidam bem dos commits |

> [!tip] Padrão popular
> **Squash and merge** com título do PR no formato Conventional Commits: o histórico da `main` fica como um *changelog* legível ([[MOC 15 - Boas Práticas]]).

## Configurando
**Settings → General → Pull Requests**
- Marque as estratégias permitidas (é possível deixar só uma).
- Defina a mensagem padrão do commit de squash (título do PR, mensagens dos commits etc.).
- **Automatically delete head branches**: apaga a branch após o merge.
- **Allow auto-merge**: libera o botão abaixo.

## Auto-merge
Com **Enable auto-merge** no PR, o merge ocorre sozinho quando **todas as regras** forem atendidas (aprovações e checks). Requer proteção de branch com checks exigidos ([[Proteção de branch e rulesets]]).

```bash
$ gh pr merge 15 --squash --auto --delete-branch
✓ Pull request #15 will be automatically merged via squash when all requirements are met
```

## Merge pelo terminal (sem o GitHub)
```bash
$ gh pr merge 15 --merge        # merge commit
$ gh pr merge 15 --squash       # squash
$ gh pr merge 15 --rebase       # rebase
```

## Depois do merge
```bash
$ git switch main
$ git pull --ff-only
$ git branch -d feature/busca
```
> [!warning] Squash e `branch -d`
> Como o commit da `main` é **novo**, o Git não reconhece a branch como "integrada" e `git branch -d` reclama. Use `git branch -D feature/busca` depois de confirmar que o PR foi mesclado.

## Merge queue
Para repositórios muito ativos, a **fila de merge** testa cada PR sobre a `main` mais recente antes de integrar, evitando que dois PRs válidos individualmente quebrem a `main` juntos.

Próximo: [[Atualizando e resolvendo conflitos em um PR]]

---
⬅️ Voltar ao MOC: [[MOC 09 - Pull Requests e Code Review]]
