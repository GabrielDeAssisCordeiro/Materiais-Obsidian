---
titulo: "Home - Git e GitHub"
aliases: []
tags:
  - "gitgithub"
  - "git"
tipo: "moc"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[Índice - Git e GitHub]]"
  - "[[Trilha de aprendizado - Git e GitHub]]"
  - "[[Glossário]]"
  - "[[Mapa geral de Git.canvas]]"
  - "[[Fluxo de colaboração no GitHub.canvas]]"
---
# Home - Git e GitHub

> [!abstract] Do zero ao avançado
> Este vault leva você de "nunca usei controle de versão" até fluxos profissionais com **Git** e **GitHub**: teoria, comandos, exemplos com saída esperada, diagramas, exercícios com gabarito e 10+ projetos práticos.

## 🚦 Comece aqui
1. Escolha uma trilha em [[Trilha de aprendizado - Git e GitHub]].
2. Consulte o [[Glossário]] sempre que um termo novo aparecer.

## 🗺️ Mapa do conteúdo
| Pasta | O que você aprende | Nível |
|---|---|---|
| [[MOC 01 - Fundamentos]] | Controle de versão, história, Git vs GitHub, instalação | 🟢 Iniciante |
| [[MOC 02 - Configuração]] | `git config`, identidade, editor, aliases, line endings | 🟢 Iniciante |
| [[MOC 03 - Fluxo Básico]] | `init`, `clone`, `add`, `commit`, `diff`, `log`, `.gitignore`, pasta `.git` | 🟢 Iniciante |
| [[MOC 04 - Branches e Merge]] | Branches, merge, fast-forward, conflitos | 🟢 Iniciante |
| [[MOC 05 - Rebase e Histórico]] | Rebase, rebase interativo, squash, amend | 🟡 Intermediário |
| [[MOC 06 - Desfazendo Mudanças]] | `restore`, `reset`, `revert`, `reflog` | 🟡 Intermediário |
| [[MOC 07 - Repositórios Remotos]] | `remote`, `fetch`, `pull`, `push`, tags, releases | 🟢 Iniciante |
| [[MOC 08 - GitHub Fundamentos]] | Conta, repositórios, README, licenças, forks, Pages | 🟢 Iniciante |
| [[MOC 09 - Pull Requests e Code Review]] | PRs, revisão, templates, CODEOWNERS, proteção de branch | 🟡 Intermediário |
| [[MOC 10 - Fluxos de Trabalho]] | GitHub Flow, Git Flow, trunk-based | 🟡 Intermediário |
| [[MOC 11 - Issues e Projects]] | Issues, labels, milestones, Projects | 🟡 Intermediário |
| [[MOC 12 - GitHub Actions]] | Workflows, jobs, runners, secrets, CI/CD | 🔴 Avançado |
| [[MOC 13 - Segurança]] | SSH, GPG, tokens, Dependabot, 2FA | 🔴 Avançado |
| [[MOC 14 - Git Avançado]] | `stash`, `cherry-pick`, `bisect`, `worktree`, hooks, LFS | 🔴 Avançado |
| [[MOC 15 - Boas Práticas]] | Conventional Commits, SemVer, equipe, monorepo | 🟡 Intermediário |
| [[MOC 16 - Solução de Problemas]] | Erros comuns e como resolver | 🟡 Intermediário |
| [[MOC 17 - Projetos Práticos]] | 10+ projetos do simples ao complexo | 🟢→🔴 |
| [[MOC 18 - Exercícios]] | Exercícios por nível, com gabarito | 🟢→🔴 |
| [[MOC 19 - Referências]] | Cheatsheets, referência de comandos e de configuração, links oficiais | — |
| [[MOC - Anexos]] | Canvases e bases de todos os materiais do repositório | — |
| [[MOC - Templates]] | Modelos de nota: conceito, comando, exercício, projeto | — |

## 🗺️ Mapas visuais (Canvas)
- [[Mapa geral de Git.canvas]] — todas as pastas do vault em uma única visão, na ordem de estudo
- [[Fluxo de colaboração no GitHub.canvas]] — da issue à release, com os ciclos de revisão e CI

## 🧭 Legenda dos callouts
> [!tip] Dica
> Atalhos e boas práticas.

> [!warning] Atenção
> Armadilhas e ações destrutivas.

> [!example] Exemplo
> Demonstrações com saída esperada.

> [!info] Contexto
> Informações de apoio.

## 🔗 Fluxo de aprendizado
```mermaid
flowchart LR
    A[Fundamentos] --> B[Configuração]
    B --> C[Fluxo básico]
    C --> D[Branches e merge]
    D --> E[Remotos e GitHub]
    E --> F[Pull Requests]
    F --> G[Actions e Segurança]
    D --> H[Rebase e Desfazer]
    H --> I[Git avançado]
```
