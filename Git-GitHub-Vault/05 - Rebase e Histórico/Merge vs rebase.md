---
titulo: "Merge vs rebase"
aliases:
  - "Rebase ou merge"
  - "Merge ou rebase"
tags:
  - "gitgithub"
  - "rebase"
  - "merge"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[git rebase]]"
  - "[[git merge]]"
  - "[[Reescrita segura do histórico]]"
  - "[[MOC 10 - Fluxos de Trabalho]]"
---
# Merge vs rebase

Os dois comandos resolvem o mesmo problema — **trazer o trabalho de uma branch para outra** — mas deixam **históricos diferentes**.

## Ponto de partida
```mermaid
gitGraph
    commit id: "A"
    commit id: "B"
    branch feature
    checkout feature
    commit id: "C"
    commit id: "D"
    checkout main
    commit id: "E"
```

## Com merge
```bash
$ git switch main
$ git merge feature
```
```mermaid
gitGraph
    commit id: "A"
    commit id: "B"
    branch feature
    checkout feature
    commit id: "C"
    commit id: "D"
    checkout main
    commit id: "E"
    merge feature id: "M"
```
- Preserva o histórico **exatamente como aconteceu**.
- Cria um commit de merge (M).
- Não altera nenhum commit existente.

## Com rebase
```bash
$ git switch feature
$ git rebase main
$ git switch main
$ git merge feature          # fast-forward
```
```mermaid
gitGraph
    commit id: "A"
    commit id: "B"
    commit id: "E"
    commit id: "C'"
    commit id: "D'"
```
- Reaplica C e D **sobre** E, criando commits **novos** (C' e D', com hashes diferentes).
- Histórico **linear**, sem commit de merge.
- **Reescreve** os commits da branch.

## Comparação
| | Merge | Rebase |
|---|---|---|
| Histórico | Fiel, com bifurcações | Linear e limpo |
| Reescreve commits? | Não | **Sim** (novos hashes) |
| Seguro em branches compartilhadas? | Sim | **Não** |
| Conflitos | Resolvidos uma vez | Podem aparecer a cada commit reaplicado |
| Reverter a integração | Simples (`revert -m 1`) | Commit a commit |
| Rastro de "quando entrou" | Commit de merge | Perdido |

## A regra de ouro
> [!warning] Nunca faça rebase de commits que outras pessoas já baixaram
> Rebase **substitui** commits. Quem tem os originais ficará com um histórico divergente do seu, o que gera duplicações e conflitos. Faça rebase apenas em **branches locais, ainda não publicadas**, ou em branches pessoais de feature (e avise a equipe se for preciso forçar o push).

## Quando usar cada um
| Situação | Recomendação |
|---|---|
| Atualizar sua feature com novidades da `main` (branch só sua) | `rebase` (ou merge, por preferência da equipe) |
| Integrar a feature na `main` e registrar que ela existiu | `merge --no-ff` |
| Limpar commits "WIP" antes do PR | `rebase -i` ([[Rebase interativo]]) |
| Branch compartilhada por várias pessoas | `merge` |
| Quer histórico linear na `main` | Rebase + fast-forward, ou *squash/rebase merge* no GitHub |

> [!tip] Convenção da equipe vale mais que preferência pessoal
> Combine uma estratégia e registre-a no guia de contribuição. Veja [[MOC 10 - Fluxos de Trabalho]].

Próximo: [[git rebase]]

---
⬅️ Voltar ao MOC: [[MOC 05 - Rebase e Histórico]]
