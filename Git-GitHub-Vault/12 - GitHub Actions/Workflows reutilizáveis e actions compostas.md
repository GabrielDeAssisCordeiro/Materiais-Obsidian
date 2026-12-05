---
titulo: "Workflows reutilizáveis e actions compostas"
aliases:
  - "workflow_call"
  - "composite action"
  - "Reutilizar workflows"
tags:
  - "gitgithub"
  - "actions"
tipo: "guia"
nivel: "avancado"
criado: "2026-11-18"
relacionados:
  - "[[Gatilhos - on]]"
  - "[[Anatomia de um workflow]]"
  - "[[Boas práticas e depuração de workflows]]"
---
# Workflows reutilizáveis e actions compostas

Evite copiar e colar YAML entre repositórios. Há duas formas de reaproveitar.

## 1. Workflow reutilizável (`workflow_call`)
Um workflow que **outros workflows chamam** como se fosse um job.

**Definição** — `.github/workflows/build.yml`
```yaml
name: Build reutilizável
on:
  workflow_call:
    inputs:
      python-version:
        description: Versão do Python
        required: false
        type: string
        default: "3.12"
    secrets:
      PYPI_TOKEN:
        required: false
    outputs:
      versao:
        description: Versão construída
        value: ${{ jobs.build.outputs.versao }}

jobs:
  build:
    runs-on: ubuntu-latest
    outputs:
      versao: ${{ steps.v.outputs.versao }}
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: ${{ inputs.python-version }}
      - id: v
        run: echo "versao=1.0.0" >> "$GITHUB_OUTPUT"
      - run: pip install build && python -m build
```

**Chamada** — `.github/workflows/ci.yml`
```yaml
name: CI
on: [push]
jobs:
  construir:
    uses: ./.github/workflows/build.yml
    with:
      python-version: "3.11"
    secrets: inherit

  depois:
    needs: construir
    runs-on: ubuntu-latest
    steps:
      - run: echo "Versão ${{ needs.construir.outputs.versao }}"
```
De **outro repositório**: `uses: organizacao/repo-central/.github/workflows/build.yml@v1`.

| | |
|---|---|
| ✅ Vantagem | Padroniza pipelines na organização |
| ⚠️ Limite | Quem chama não vê os passos internos como jobs separados; há limite de aninhamento |

## 2. Action composta (composite action)
Agrupa **vários passos** em uma action reaproveitável. Arquivo `action.yml` em uma pasta do repositório:

`.github/actions/setup-projeto/action.yml`
```yaml
name: Setup do projeto
description: Instala Python e dependências
inputs:
  python-version:
    description: Versão do Python
    required: false
    default: "3.12"
outputs:
  caminho-cache:
    description: Pasta de cache usada
    value: ${{ steps.cache.outputs.dir }}
runs:
  using: composite
  steps:
    - uses: actions/setup-python@v5
      with:
        python-version: ${{ inputs.python-version }}
        cache: pip
    - id: cache
      run: echo "dir=$(pip cache dir)" >> "$GITHUB_OUTPUT"
      shell: bash
    - run: pip install -r requirements.txt
      shell: bash
```
**Uso**
```yaml
steps:
  - uses: actions/checkout@v4
  - uses: ./.github/actions/setup-projeto
    with:
      python-version: "3.11"
  - run: pytest
```
> [!warning] `shell` é obrigatório em passos `run` de actions compostas.

## Qual escolher?
| Situação | Use |
|---|---|
| Reaproveitar **jobs inteiros** (build, deploy) | Workflow reutilizável |
| Reaproveitar **sequência de passos** dentro de um job | Action composta |
| Lógica complexa em JavaScript/contêiner | Action em JS ou Docker |

## Publicar e versionar
Coloque a action em um repositório próprio, crie uma **tag** `v1` e referencie com `uses: voce/minha-action@v1`. Siga **SemVer** e mantenha a tag principal (`v1`) apontando para a versão mais recente compatível ([[git tag]]).

> [!tip] Comece local
> Use `./.github/...` até estabilizar; depois extraia para um repositório compartilhado.

Próximo: [[Boas práticas e depuração de workflows]]

---
⬅️ Voltar ao MOC: [[MOC 12 - GitHub Actions]]
