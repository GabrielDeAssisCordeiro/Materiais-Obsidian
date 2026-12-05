---
titulo: "Fast-forward vs merge commit"
aliases:
  - "ff vs no-ff"
  - "Tipos de merge"
tags:
  - "gitgithub"
  - "branches"
  - "merge"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[git merge]]"
  - "[[Resolvendo conflitos de merge]]"
  - "[[MOC 10 - Fluxos de Trabalho]]"
---
# Fast-forward vs merge commit

O `git merge` pode produzir dois resultados diferentes, dependendo de como as branches evoluíram.

## 1. Fast-forward
Acontece quando a branch que **recebe** não andou desde que a outra foi criada. O Git apenas **move o ponteiro** para frente; não há commit novo.

**Antes**
```mermaid
gitGraph
    commit id: "A"
    commit id: "B"
    branch feature
    checkout feature
    commit id: "C"
    commit id: "D"
    checkout main
```
(`main` está em B; `feature` está à frente, em D.)

**Depois de `git merge feature`**
```mermaid
gitGraph
    commit id: "A"
    commit id: "B"
    commit id: "C"
    commit id: "D"
```
`main` simplesmente passou a apontar para D. O histórico fica **linear**.

## 2. Merge commit (três vias)
Acontece quando as **duas** branches têm commits novos. O Git cria um **commit de merge** com **dois pais**.

**Antes**
```mermaid
gitGraph
    commit id: "A"
    commit id: "B"
    branch feature
    checkout feature
    commit id: "C"
    checkout main
    commit id: "D"
```

**Depois de `git merge feature` em `main`**
```mermaid
gitGraph
    commit id: "A"
    commit id: "B"
    branch feature
    checkout feature
    commit id: "C"
    checkout main
    commit id: "D"
    merge feature id: "M"
```
O commit **M** une as duas linhas. Ele guarda a informação de que houve uma integração.

## Comparação
| | Fast-forward | Merge commit |
|---|---|---|
| Commit extra | Não | Sim (M) |
| Histórico | Linear | Com bifurcações visíveis |
| Rastro da branch | Some | Fica registrado |
| Quando ocorre | `main` não mudou | Ambas mudaram |
| Forçar o comportamento | `--ff-only` | `--no-ff` |

## Qual usar?
- **Quer registrar que a feature existiu como unidade**: `--no-ff`. Facilita reverter a feature inteira (`git revert -m 1 <merge>`).
- **Quer histórico linear**: `--ff-only`, geralmente depois de um rebase ([[MOC 05 - Rebase e Histórico]]).
- **Quer um commit só por feature**: `--squash`.

```bash
# Configurar o padrão: nunca criar merge sem querer
$ git config --global merge.ff only
```

> [!info] No GitHub
> Os botões de merge do Pull Request mapeiam essas estratégias: *Create a merge commit* (`--no-ff`), *Squash and merge* (`--squash`) e *Rebase and merge* (rebase + fast-forward). Veja [[MOC 10 - Fluxos de Trabalho]].

> [!tip] Reconhecendo na saída
> Linha `Fast-forward` na saída do merge = sem commit novo. Linha `Merge made by the 'ort' strategy.` = merge commit criado.

Próximo: [[Resolvendo conflitos de merge]]

---
⬅️ Voltar ao MOC: [[MOC 04 - Branches e Merge]]
