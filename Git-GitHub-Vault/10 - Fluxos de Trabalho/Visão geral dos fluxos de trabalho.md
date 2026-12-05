---
titulo: "Visão geral dos fluxos de trabalho"
aliases:
  - "Workflows Git"
  - "Modelos de branching"
tags:
  - "gitgithub"
  - "workflow"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[GitHub Flow]]"
  - "[[Git Flow]]"
  - "[[Trunk-based development]]"
  - "[[Escolhendo fluxo e estratégia de merge]]"
---
# Visão geral dos fluxos de trabalho

> [!info] O que é um fluxo de trabalho (workflow)
> É o **acordo da equipe** sobre **como usar branches, commits, PRs e releases**. O Git não impõe nenhum: ele permite todos. Sem acordo, cada pessoa faz de um jeito e o repositório vira bagunça.

## Os modelos mais conhecidos
| Fluxo | Ideia central | Branches de longa vida | Melhor para |
|---|---|---|---|
| **GitHub Flow** | `main` sempre implantável; tudo via branch curta + PR | Só `main` | Web apps e times com entrega contínua |
| **Git Flow** | `main` + `develop` + `feature/`, `release/`, `hotfix/` | `main` e `develop` | Software com **versões** lançadas em ciclos |
| **Trunk-based** | Todos integram **na `main` com frequência** (branches de horas/1–2 dias) | Só o tronco | Equipes maduras com CI forte e *feature flags* |
| **Forking workflow** | Cada pessoa trabalha no **seu fork** e envia PRs ao original | Só `main` no original | Open source e contribuição externa |

## Comparação visual
```mermaid
flowchart LR
    subgraph GF[GitHub Flow]
        direction TB
        a1[main] --- a2[feature curta] --- a3[PR e merge]
    end
    subgraph GI[Git Flow]
        direction TB
        b1[main] --- b2[develop] --- b3[feature / release / hotfix]
    end
    subgraph TB[Trunk-based]
        direction TB
        c1[trunk] --- c2[branches de horas] --- c3[feature flags]
    end
```

## O que todo fluxo precisa definir
1. **Branch principal:** nome (`main`) e se é protegida ([[Proteção de branch e rulesets]]).
2. **Nome de branches:** `feature/`, `bugfix/`, `hotfix/`, `release/`.
3. **Como integrar:** merge commit, squash ou rebase ([[Estratégias de merge em Pull Requests]]).
4. **Revisão:** quantas aprovações, quem revisa ([[CODEOWNERS]]).
5. **Testes:** o que roda no CI antes de mesclar ([[MOC 12 - GitHub Actions]]).
6. **Releases:** como versionar e publicar ([[Releases com tags e GitHub Releases]]).
7. **Hotfixes:** como corrigir produção rapidamente ([[Hotfixes e release branches]]).

## Sinais de que o fluxo não está funcionando
- Branches de feature que duram semanas.
- Conflitos enormes a cada merge.
- Ninguém sabe o que está em produção.
- `main` quebrada com frequência.
- Medo de fazer deploy.

> [!tip] Documente
> Escreva o fluxo no `CONTRIBUTING.md` ([[Arquivos de saúde da comunidade]]). Um fluxo simples **seguido** vale mais que um sofisticado ignorado.

Próximo: [[GitHub Flow]]

---
⬅️ Voltar ao MOC: [[MOC 10 - Fluxos de Trabalho]]
