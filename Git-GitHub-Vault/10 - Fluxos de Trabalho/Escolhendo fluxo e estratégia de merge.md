---
titulo: "Escolhendo fluxo e estratégia de merge"
aliases:
  - "Qual fluxo usar"
  - "Decisão de fluxo"
tags:
  - "gitgithub"
  - "workflow"
  - "merge"
tipo: "guia"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Visão geral dos fluxos de trabalho]]"
  - "[[Estratégias de merge em Pull Requests]]"
  - "[[GitHub Flow]]"
  - "[[Git Flow]]"
  - "[[Trunk-based development]]"
---
# Escolhendo fluxo e estratégia de merge

## Perguntas-guia
| Pergunta | Se a resposta for... | Tende a... |
|---|---|---|
| Você publica **versões numeradas** e mantém várias em suporte? | Sim | [[Git Flow]] ou release branches |
| Faz deploy **várias vezes ao dia**? | Sim | [[GitHub Flow]] ou [[Trunk-based development]] |
| A equipe tem **CI robusto e feature flags**? | Sim | Trunk-based |
| Recebe contribuições de **pessoas externas**? | Sim | [[Forking workflow]] |
| A equipe é **pequena (1–5 pessoas)**? | Sim | GitHub Flow (simples) |
| O projeto é **grande, com muitos times**? | Sim | Trunk-based + CODEOWNERS, ou Git Flow adaptado |

```mermaid
flowchart TD
    A{Entrega contínua?} -- Sim --> B{CI forte +<br/>feature flags?}
    B -- Sim --> T[Trunk-based]
    B -- Não --> G[GitHub Flow]
    A -- Não --> C{Várias versões<br/>em suporte?}
    C -- Sim --> GF[Git Flow / release branches]
    C -- Não --> G
    G --> E{Contribuição<br/>externa?}
    T --> E
    GF --> E
    E -- Sim --> FK[+ Forking workflow]
```

## Estratégia de merge por situação
| Situação | Sugestão | Motivo |
|---|---|---|
| PRs com muitos commits "wip" | **Squash and merge** | Histórico limpo |
| Commits já bem organizados e atômicos | **Rebase and merge** ou **merge commit** | Preserva cada passo |
| Branches longas com várias pessoas | **Merge commit** | Rastro de integração e menos reescrita |
| Quer histórico linear | **Squash** ou **rebase and merge** + *linear history* | Facilita `bisect` e leitura |
| Release branches e hotfixes | **Merge commit** (`--no-ff`) | Documenta o que entrou |

Detalhes em [[Estratégias de merge em Pull Requests]].

## Modelo de decisão (exemplo de acordo da equipe)
```markdown
## Fluxo do projeto
- Modelo: GitHub Flow.
- Branches: `feature/`, `bugfix/`, `hotfix/`; sempre a partir da `main`.
- PR obrigatório, 1 aprovação, CI verde ([[Proteção de branch e rulesets]]).
- Merge: **Squash and merge**; título no padrão Conventional Commits.
- Releases: tag `vX.Y.Z` anotada na `main`; GitHub Release automática.
- Hotfix: branch a partir da tag em produção; PR direto na `main`.
```

> [!tip] Revise o fluxo a cada trimestre
> Se a equipe cresceu, ou o produto mudou, o fluxo ideal também muda.

> [!tip] Consistência vence perfeição
> O melhor fluxo é o que **todos seguem**. Documente em [[Arquivos de saúde da comunidade|CONTRIBUTING.md]] e automatize o que puder.

Próximo: [[MOC 11 - Issues e Projects]]

---
⬅️ Voltar ao MOC: [[MOC 10 - Fluxos de Trabalho]]
