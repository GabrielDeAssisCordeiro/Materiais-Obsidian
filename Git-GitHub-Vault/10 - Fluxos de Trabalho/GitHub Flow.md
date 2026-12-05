---
titulo: "GitHub Flow"
aliases:
  - "GitHub flow"
tags:
  - "gitgithub"
  - "workflow"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[Visão geral dos fluxos de trabalho]]"
  - "[[Pull Requests - conceito e fluxo]]"
  - "[[Estratégias de merge em Pull Requests]]"
---
# GitHub Flow

> [!info] Resumo
> Fluxo **leve e baseado em branches**: a `main` está **sempre pronta para ser implantada**; qualquer mudança nasce em uma **branch curta**, passa por **Pull Request** e volta para a `main`.

## As 6 etapas
```mermaid
flowchart LR
    A["1. Criar branch<br/>a partir da main"] --> B["2. Commitar<br/>mudanças"]
    B --> C["3. Abrir<br/>Pull Request"]
    C --> D["4. Revisão e<br/>ajustes"]
    D --> E["5. Merge<br/>na main"]
    E --> F["6. Apagar<br/>a branch"]
```

## No histórico
```mermaid
gitGraph
    commit id: "v1"
    branch feature-login
    checkout feature-login
    commit id: "login 1"
    commit id: "login 2"
    checkout main
    commit id: "fix typo"
    merge feature-login id: "PR #12"
    branch feature-busca
    checkout feature-busca
    commit id: "busca"
    checkout main
    merge feature-busca id: "PR #13"
```

## Comandos
```bash
# 1. Partir da main atualizada
$ git switch main && git pull --ff-only
$ git switch -c feature/login

# 2. Trabalhar
$ git add -p && git commit -m "Adiciona formulário de login"
$ git push -u origin feature/login

# 3. Abrir PR (site ou gh)
$ gh pr create --fill

# 4. Ajustar conforme a revisão
$ git commit -am "Aplica feedback" && git push

# 5. Merge (após aprovação e CI verde)
$ gh pr merge --squash --delete-branch

# 6. Atualizar o local
$ git switch main && git pull --ff-only
```

## Regras de ouro
1. **A `main` sempre funciona** (CI verde).
2. Branches têm **nomes descritivos**.
3. **Commits frequentes** e push regular.
4. **Abra o PR cedo** (pode ser *draft*) para receber feedback.
5. **Só se mescla com revisão** e testes passando.
6. **Implante logo após o merge** (ou automaticamente).

## Vantagens e limites
| Vantagens | Limites |
|---|---|
| Simples de aprender e explicar | Não define como lidar com **várias versões** em suporte |
| Ótimo com CI/CD | Exige testes automatizados confiáveis |
| Histórico fácil de entender | Funcionalidades incompletas precisam de *feature flags* ou branches curtas |

> [!tip] Combine com proteção de branch
> Exija PR, revisão e checks na `main` ([[Proteção de branch e rulesets]]).

> [!note] Estratégia de merge
> A maioria das equipes usa **Squash and merge** com GitHub Flow, resultando em 1 commit por PR.

Próximo: [[Git Flow]]

---
⬅️ Voltar ao MOC: [[MOC 10 - Fluxos de Trabalho]]
