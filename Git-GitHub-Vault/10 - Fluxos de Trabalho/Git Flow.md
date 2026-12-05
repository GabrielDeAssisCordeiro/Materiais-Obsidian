---
titulo: "Git Flow"
aliases:
  - "Gitflow"
  - "git-flow"
tags:
  - "gitgithub"
  - "workflow"
  - "release"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Hotfixes e release branches]]"
  - "[[GitHub Flow]]"
  - "[[Visão geral dos fluxos de trabalho]]"
  - "[[git tag]]"
---
# Git Flow

> [!info] Origem
> Proposto por Vincent Driessen em 2010. Define **dois ramos permanentes** e três tipos de ramos de apoio. Foi pensado para software com **versões numeradas** e ciclos de lançamento.

> [!note] Nota do próprio autor
> O autor registrou depois que, para software de **entrega contínua** (web apps), um fluxo mais simples como o [[GitHub Flow]] costuma ser melhor. Git Flow faz mais sentido quando você mantém **múltiplas versões** em produção.

## Ramos
| Ramo | Vida | Origem | Destino |
|---|---|---|---|
| **`main`** | Permanente | — | Contém só o que foi lançado (cada commit = versão com tag) |
| **`develop`** | Permanente | `main` | Integração do próximo lançamento |
| **`feature/*`** | Curta | `develop` | `develop` |
| **`release/*`** | Curta | `develop` | `main` **e** `develop` |
| **`hotfix/*`** | Curta | `main` | `main` **e** `develop` |

```mermaid
gitGraph
    commit id: "v1.0.0" tag: "v1.0.0"
    branch develop
    checkout develop
    commit id: "dev 1"
    branch feature-login
    checkout feature-login
    commit id: "login"
    checkout develop
    merge feature-login id: "merge login"
    branch release-1-1-0
    checkout release-1-1-0
    commit id: "ajustes finais"
    checkout main
    merge release-1-1-0 id: "v1.1.0" tag: "v1.1.0"
    checkout develop
    merge release-1-1-0 id: "volta p/ develop"
    checkout main
    branch hotfix-1-1-1
    checkout hotfix-1-1-1
    commit id: "correção urgente"
    checkout main
    merge hotfix-1-1-1 id: "v1.1.1" tag: "v1.1.1"
    checkout develop
    merge hotfix-1-1-1 id: "hotfix em develop"
```

## Passo a passo com Git "puro"
**Preparação**
```bash
$ git switch -c develop main
$ git push -u origin develop
```

**Feature**
```bash
$ git switch -c feature/login develop
# ... commits ...
$ git switch develop
$ git merge --no-ff feature/login
$ git branch -d feature/login
```

**Release**
```bash
$ git switch -c release/1.1.0 develop
# só correções de bugs, versão, changelog
$ git switch main
$ git merge --no-ff release/1.1.0
$ git tag -a v1.1.0 -m "Versão 1.1.0"
$ git switch develop
$ git merge --no-ff release/1.1.0
$ git branch -d release/1.1.0
$ git push origin main develop --tags
```

**Hotfix**
```bash
$ git switch -c hotfix/1.1.1 main
# correção
$ git switch main
$ git merge --no-ff hotfix/1.1.1
$ git tag -a v1.1.1 -m "Hotfix 1.1.1"
$ git switch develop
$ git merge --no-ff hotfix/1.1.1
$ git branch -d hotfix/1.1.1
```
O `--no-ff` preserva o registro de que a branch existiu ([[Fast-forward vs merge commit]]).

## Extensão `git flow`
Existe a extensão `git-flow` (comandos como `git flow feature start`), que automatiza esses passos. A edição AVH mais popular está **arquivada/sem manutenção**; muitas equipes preferem executar os comandos Git diretamente (ou usar scripts próprios).

## Vantagens e desvantagens
| Vantagens | Desvantagens |
|---|---|
| Estrutura clara para lançamentos versionados | Mais branches e mais cerimônia |
| Suporta preparação de releases e hotfixes | `develop` pode ficar muito distante de `main` |
| Bom com equipes grandes e releases planejadas | Integração tardia gera conflitos grandes |
| | Atrapalha entrega contínua |

> [!tip] Quando escolher
> Software empacotado (apps, bibliotecas, firmware), com **versões em suporte simultâneo** e ciclos de release.

Próximo: [[Trunk-based development]]

---
⬅️ Voltar ao MOC: [[MOC 10 - Fluxos de Trabalho]]
