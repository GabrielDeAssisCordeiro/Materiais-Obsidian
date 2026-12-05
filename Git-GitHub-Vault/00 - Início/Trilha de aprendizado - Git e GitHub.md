---
titulo: "Trilha de aprendizado - Git e GitHub"
aliases:
  - "Roteiros de estudo"
  - "Trilhas"
  - "Trilhas de estudo"
tags:
  - "gitgithub"
  - "git"
tipo: "trilha"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[Home - Git e GitHub]]"
  - "[[Glossário]]"
  - "[[Índice - Git e GitHub]]"
  - "[[As três áreas do Git]]"
  - "[[Como o Git pensa - snapshots]]"
---
# Trilha de aprendizado - Git e GitHub

> [!abstract] Escolha o seu caminho
> Todas as trilhas usam as mesmas notas; muda a **ordem** e a **profundidade**. Marque as caixas conforme avançar.

## Visão geral
| Trilha | Para quem | Pastas | Carga estimada |
|---|---|---|---|
| ⚡ Relâmpago | Precisa usar Git hoje | 01, 02, 03, 07 | 1 dia |
| 🟢 Iniciante | Nunca usou Git | 01 → 04, 07, 08 | 2 semanas |
| 🟡 Colaborador | Trabalha em equipe | 04 → 11, 15 | 3 semanas |
| 🔴 Avançada / DevOps | Quer automatizar e dominar o Git por dentro | 05, 06, 12 → 14, 16 | 4 semanas |

```mermaid
flowchart TD
    S([Início]) --> F[01 Fundamentos]
    F --> C[02 Configuração]
    C --> B[03 Fluxo básico]
    B --> BR[04 Branches e merge]
    BR --> R[07 Remotos]
    R --> G[08 GitHub]
    G --> PR[09 Pull Requests]
    PR --> W[10 Fluxos de trabalho]
    W --> A[12 Actions]
    BR --> RB[05 Rebase]
    RB --> U[06 Desfazendo]
    U --> AV[14 Git avançado]
```

## ⚡ Trilha relâmpago (1 dia)
- [ ] [[MOC 01 - Fundamentos]] — instale o Git e verifique
- [ ] [[MOC 02 - Configuração]] — nome, e-mail, editor
- [ ] [[MOC 03 - Fluxo Básico]] — `add`, `commit`, `log`
- [ ] [[MOC 07 - Repositórios Remotos]] — `clone`, `push`, `pull`

## 🟢 Trilha iniciante (2 semanas)
**Semana 1 — Git local**
- [ ] [[MOC 01 - Fundamentos]]
- [ ] [[MOC 02 - Configuração]]
- [ ] [[MOC 03 - Fluxo Básico]]
- [ ] [[MOC 04 - Branches e Merge]]

**Semana 2 — Git na nuvem**
- [ ] [[MOC 07 - Repositórios Remotos]]
- [ ] [[MOC 08 - GitHub Fundamentos]]
- [ ] Projeto "Primeiro repositório" em [[MOC 17 - Projetos Práticos]]
- [ ] Exercícios de nível iniciante em [[MOC 18 - Exercícios]]

## 🟡 Trilha colaborador (3 semanas)
- [ ] Revisão de [[MOC 04 - Branches e Merge]] (foco em conflitos)
- [ ] [[MOC 05 - Rebase e Histórico]]
- [ ] [[MOC 06 - Desfazendo Mudanças]]
- [ ] [[MOC 09 - Pull Requests e Code Review]]
- [ ] [[MOC 10 - Fluxos de Trabalho]]
- [ ] [[MOC 11 - Issues e Projects]]
- [ ] [[MOC 15 - Boas Práticas]]
- [ ] Projetos de feature branch com PR e contribuição via fork

## 🔴 Trilha avançada / DevOps (4 semanas)
- [ ] [[MOC 14 - Git Avançado]] — `bisect`, `worktree`, hooks, submodules, LFS
- [ ] [[MOC 12 - GitHub Actions]] — CI/CD, cache, matrizes, secrets
- [ ] [[MOC 13 - Segurança]] — SSH, commits assinados, tokens, Dependabot
- [ ] [[MOC 16 - Solução de Problemas]]
- [ ] Projetos de pipeline de CI, releases automatizadas e Pages

> [!tip] Ritmo
> Prefira 30–45 minutos por dia, praticando, a uma maratona de um dia. Git é habilidade motora: se aprende fazendo.

> [!warning] Não pule os Fundamentos
> A [[As três áreas do Git|noção das três áreas]] e a ideia de [[Como o Git pensa - snapshots|snapshots]] explicam 80% do comportamento que parece "estranho" depois.

Veja também: [[Home - Git e GitHub]], [[Glossário]].

---
⬅️ Voltar ao MOC: [[Índice - Git e GitHub]]
