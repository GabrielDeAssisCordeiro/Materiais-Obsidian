---
titulo: "Automatizando convenções"
aliases:
  - "commitlint"
  - "release-please"
  - "Automatizar convenções"
tags:
  - "gitgithub"
  - "boas-praticas"
  - "actions"
  - "release"
tipo: "guia"
nivel: "avancado"
criado: "2026-11-18"
relacionados:
  - "[[Conventional Commits]]"
  - "[[Git hooks]]"
  - "[[Versionamento semântico e changelog]]"
  - "[[MOC 12 - GitHub Actions]]"
---
# Automatizando convenções

Convenções que dependem de **memória** não duram. Automatize em **três camadas**: no seu computador, no PR e no CI.

```mermaid
flowchart LR
    A["Local<br/>hooks (commit-msg, pre-commit)"] --> B["PR<br/>valida título e checks"]
    B --> C["CI<br/>commitlint / lint / testes"]
    C --> D["Release<br/>changelog + tag automáticos"]
```

## 1. Local: commitlint + Husky (projetos Node)
```bash
$ npm install --save-dev @commitlint/cli @commitlint/config-conventional husky
$ npx husky init
```
`commitlint.config.js`
```javascript
module.exports = {
  extends: ["@commitlint/config-conventional"],
  rules: {
    "subject-case": [0],
    "header-max-length": [2, "always", 72],
  },
};
```
`.husky/commit-msg`
```bash
npx --no -- commitlint --edit "$1"
```
Resultado ao errar:
```text
$ git commit -m "arrumei umas coisas"
⧗   input: arrumei umas coisas
✖   subject may not be empty [subject-empty]
✖   type may not be empty [type-empty]
```

## 1b. Local: framework `pre-commit` (qualquer linguagem)
`.pre-commit-config.yaml`
```yaml
repos:
  - repo: https://github.com/compilerla/conventional-pre-commit
    rev: v3.4.0
    hooks:
      - id: conventional-pre-commit
        stages: [commit-msg]
  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v4.6.0
    hooks:
      - id: end-of-file-fixer
      - id: trailing-whitespace
```
```bash
$ pre-commit install --hook-type commit-msg --hook-type pre-commit
```
Mais sobre hooks em [[Git hooks]].

## 2. Pull Request: validar o título
Com **Squash and merge**, o título do PR vira a mensagem na `main`.
`.github/workflows/pr-title.yml`
```yaml
name: Validar título do PR
on:
  pull_request:
    types: [opened, edited, synchronize, reopened]
permissions:
  pull-requests: read
jobs:
  title:
    runs-on: ubuntu-latest
    steps:
      - uses: amannn/action-semantic-pull-request@v5
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
```
Torne o check **obrigatório** na proteção da branch ([[Proteção de branch e rulesets]]).

## 3. CI: validar todos os commits do PR
```yaml
name: Commitlint
on: pull_request
permissions:
  contents: read
jobs:
  commitlint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with:
          fetch-depth: 0
      - uses: actions/setup-node@v4
        with:
          node-version: 20
      - run: npm ci
      - run: npx commitlint --from "origin/${{ github.base_ref }}" --to HEAD --verbose
```

## 4. Release e changelog automáticos
**release-please** (Google) lê os Conventional Commits, mantém um **PR de release** com changelog e versão; ao mesclar, cria a **tag** e a **GitHub Release**.
`.github/workflows/release-please.yml`
```yaml
name: release-please
on:
  push:
    branches: [main]
permissions:
  contents: write
  pull-requests: write
jobs:
  release-please:
    runs-on: ubuntu-latest
    steps:
      - uses: googleapis/release-please-action@v4
        with:
          release-type: python
```
```mermaid
flowchart LR
    A["Commits feat/fix<br/>na main"] --> B["release-please abre<br/>PR 'chore(main): release 1.5.0'"]
    B --> C["Merge do PR de release"]
    C --> D["Tag v1.5.0 + GitHub Release<br/>+ CHANGELOG.md"]
```
Alternativas: **semantic-release**, **git-cliff**, **changesets** (Node). Veja [[Versionamento semântico e changelog]] e [[Releases com tags e GitHub Releases]].

## 5. Outras automações úteis
| Automação | Ferramenta |
|---|---|
| Formatar código | `black`, `prettier`, `gofmt` no hook/CI |
| Linters | `ruff`, `eslint` ([[CI na prática - testes e lint]]) |
| Rotular PRs | `actions/labeler` ([[Automações em Issues e Projects]]) |
| Atualizar dependências | Dependabot ([[Dependabot e alertas de segurança]]) |
| Bloquear segredos | `gitleaks`, push protection ([[Vazamento de segredos e credenciais]]) |
| Aprovar/mesclar automaticamente | Auto-merge com checks obrigatórios |

> [!warning] Hooks locais são conveniência, não garantia
> Podem ser pulados com `--no-verify`. Repita as validações importantes no **CI** e torne-as **obrigatórias**.

> [!tip] Introduza aos poucos
> Comece com o título do PR e o formatador. Cada regra nova deve ter benefício claro para a equipe.

Próximo: [[Checklist de repositório saudável]]

---
⬅️ Voltar ao MOC: [[MOC 15 - Boas Práticas]]
