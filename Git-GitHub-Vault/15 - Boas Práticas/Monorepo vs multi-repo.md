---
titulo: "Monorepo vs multi-repo"
aliases:
  - "Monorepo"
  - "Polyrepo"
  - "Multi-repo"
tags:
  - "gitgithub"
  - "boas-praticas"
  - "git-avancado"
tipo: "conceito"
nivel: "avancado"
criado: "2026-11-18"
relacionados:
  - "[[Sparse-checkout e clones parciais]]"
  - "[[CODEOWNERS]]"
  - "[[Submódulos do Git]]"
  - "[[Gatilhos - on]]"
---
# Monorepo vs multi-repo

> [!info] Duas formas de organizar código
> **Monorepo**: vários projetos/serviços em **um único repositório**. **Multi-repo** (polyrepo): **um repositório por projeto**.

```mermaid
flowchart LR
    subgraph MONO[Monorepo]
        direction TB
        M0[(repo)] --> A[services/api]
        M0 --> B[services/web]
        M0 --> C[libs/shared]
    end
    subgraph MULTI[Multi-repo]
        direction TB
        R1[(api)]
        R2[(web)]
        R3[(shared)]
    end
```

## Comparação
| | **Monorepo** | **Multi-repo** |
|---|---|---|
| Mudanças entre projetos | **Um PR/commit atômico** altera biblioteca e consumidores | Vários PRs coordenados |
| Reuso de código | Direto (mesmo repositório) | Via pacotes versionados |
| Versionamento | Geralmente **uma versão** ou por pasta | **Independente** por projeto |
| Descoberta e busca | Tudo em um lugar | Espalhado |
| Controle de acesso | Mais difícil (granular por pasta) | Natural (por repositório) |
| CI | Precisa **filtrar o que mudou** | Simples, um pipeline por repo |
| Tamanho do clone | Pode ficar **enorme** | Pequeno |
| Autonomia das equipes | Menor (regras comuns) | Maior |
| Refatoração ampla | **Fácil** | Difícil e demorada |

## Quando escolher cada um
| Prefira **monorepo** se... | Prefira **multi-repo** se... |
|---|---|
| Os projetos mudam **juntos** com frequência | Projetos são **independentes** |
| Uma equipe (ou poucas) cuida de tudo | Equipes **autônomas**, ciclos de release diferentes |
| Quer padronizar ferramentas e CI | Precisa de **permissões** separadas por projeto |
| Quer refatorações amplas atômicas | Código aberto (bibliotecas) publicado separadamente |

## Fazendo o monorepo funcionar

### 1. CI que roda só o necessário
```yaml
name: CI da API
on:
  pull_request:
    paths:
      - "services/api/**"
      - "libs/shared/**"
      - ".github/workflows/api.yml"
jobs:
  test:
    runs-on: ubuntu-latest
    defaults:
      run:
        working-directory: services/api
    steps:
      - uses: actions/checkout@v4
      - run: echo "testes da API"
```
> [!warning] Checks obrigatórios e `paths`
> Se um check exigido for filtrado por `paths` e não rodar, o PR fica **pendente para sempre**. Use um job "agregador" que sempre execute, ou regras adequadas ([[Proteção de branch e rulesets]]).

### 2. Responsáveis por pasta
```text
/services/api/    @org/time-backend
/services/web/    @org/time-frontend
/libs/shared/     @org/plataforma
```
([[CODEOWNERS]])

### 3. Clones eficientes
```bash
$ git clone --filter=blob:none --sparse https://github.com/org/monorepo.git
$ git sparse-checkout set services/api libs/shared
```
([[Sparse-checkout e clones parciais]])

### 4. Versões e tags por componente
```text
api/v1.4.0
web/v3.2.1
```
Ferramentas de monorepo (Nx, Turborepo, Bazel, Pants, Lerna) ajudam com **grafo de dependências**, **cache de build** e **execução apenas do afetado**.

## Fazendo o multi-repo funcionar
- **Pacotes versionados** (SemVer) para o código compartilhado ([[Versionamento semântico e changelog]]).
- **Templates de repositório** e **workflows reutilizáveis** na organização ([[Workflows reutilizáveis e actions compostas]]).
- Repositório `.github` da organização com padrões comuns.
- **Dependabot** para manter as dependências entre repositórios atualizadas ([[Dependabot e alertas de segurança]]).
- Se for realmente necessário, [[Submódulos do Git|submódulos]] (com ressalvas).

## Armadilhas
> [!warning] Monorepo sem ferramentas
> Sem filtragem e cache, o CI fica lento e caro.

> [!warning] Multi-repo com acoplamento forte
> Se cada mudança exige 4 PRs em repositórios diferentes, os projetos provavelmente deveriam estar juntos.

> [!tip] Não é decisão eterna
> É possível migrar nos dois sentidos (com `git filter-repo`, preservando histórico). Comece pelo que a equipe consegue operar bem.

Próximo: [[Automatizando convenções]]

---
⬅️ Voltar ao MOC: [[MOC 15 - Boas Práticas]]
