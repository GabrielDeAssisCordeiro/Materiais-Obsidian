---
titulo: "Convenções de nomes: branches, tags e remotos"
aliases:
  - "Nomear branches"
  - "Naming conventions"
  - "Convenções de nomes: branches, tags e remotos"
tags:
  - "gitgithub"
  - "boas-praticas"
  - "branches"
  - "release"
tipo: "guia"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[git branch]]"
  - "[[git tag]]"
  - "[[git remote]]"
  - "[[Conventional Commits]]"
---
# Convenções de nomes: branches, tags e remotos

Nomes consistentes tornam o repositório **autoexplicativo** e facilitam automações (filtros em Actions, regras de proteção, listas de PRs).

## Regras técnicas do Git para nomes de ref
O Git recusa nomes de branch/tag que:
- contenham **espaços**, `~`, `^`, `:`, `?`, `*`, `[` ou `\`;
- contenham `..` ou `@{`;
- comecem ou terminem com `/`, ou terminem com `.` ou `.lock`;
- sejam só `@`.

```bash
$ git check-ref-format --branch "feature/busca por nome"
fatal: 'feature/busca por nome' is not a valid branch name
$ git check-ref-format --branch "feature/busca-por-nome"
feature/busca-por-nome
```

## Branches
**Padrão sugerido:** `<tipo>/<id-da-issue>-<descrição-curta>`
```text
feature/12-busca-por-nome
bugfix/14-erro-acento-login
hotfix/pagamento-duplicado
release/1.5
docs/atualiza-guia-instalacao
chore/atualiza-dependencias
```
| Prefixo | Uso |
|---|---|
| `feature/` | Nova funcionalidade |
| `bugfix/` ou `fix/` | Correção de bug |
| `hotfix/` | Correção urgente em produção |
| `release/` | Preparação de versão |
| `docs/`, `chore/`, `refactor/`, `test/`, `ci/` | Demais tipos |

**Boas práticas**
- **Minúsculas** e **hífens** (evite maiúsculas, acentos, espaços e `_` misturado).
- **Curto e descritivo**; inclua o **número da issue** quando existir (o GitHub vincula).
- Nomes **efêmeros**: apague a branch após o merge.
- Evite nomes genéricos (`teste`, `minha-branch`, `novo`).
- Uma branch de longa vida precisa de **dono** e **objetivo** claros (`main`, `develop`, `release/*`).

> [!warning] Conflito `feature` vs `feature/x`
> Não é possível ter uma branch chamada `feature` **e** outra `feature/x`: o Git usa pastas internamente. Evite nomes que sejam prefixo de outros.

## Tags
- **`vMAIOR.MENOR.PATCH`**: `v1.5.0`.
- Pré-lançamentos: `v2.0.0-rc.1`.
- Tags de componente em monorepos: `api/v1.2.0`, `web/v3.0.1`.
- Sempre **anotadas** em releases ([[git tag]]); nunca mova uma tag publicada.

## Remotos
| Nome | Significado |
|---|---|
| `origin` | Seu repositório principal (ou seu fork) |
| `upstream` | O repositório original de um fork |
| `backup`, `gitlab`, `deploy` | Destinos adicionais com função clara |

## Nomes de repositórios no GitHub
- Minúsculas com hífens: `calculadora-python`, `api-pagamentos`.
- Curto, descritivo e **pesquisável**; adicione *topics* e descrição.
- Evite versões no nome (`projeto-v2`): use tags e branches.

## Nomes de commits e PRs
Veja [[Mensagens de commit]] e [[Conventional Commits]]. O título do PR segue o mesmo padrão.

## Usando os nomes a favor
**Filtros em workflows**
```yaml
on:
  push:
    branches:
      - main
      - "release/**"
    tags:
      - "v*"
```
**Regras de proteção** com padrões (`release/*`, `main`) ([[Proteção de branch e rulesets]]).

**Rótulos automáticos** a partir do prefixo da branch (via Actions) ([[Automações em Issues e Projects]]).

> [!tip] Documente
> Coloque a convenção no `CONTRIBUTING.md` e, se possível, valide no CI.

Próximo: [[Colaboração em equipe]]

---
⬅️ Voltar ao MOC: [[MOC 15 - Boas Práticas]]
