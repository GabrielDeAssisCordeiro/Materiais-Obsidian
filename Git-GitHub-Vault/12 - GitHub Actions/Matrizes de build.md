---
titulo: "Matrizes de build"
aliases:
  - "Matrix"
  - "strategy matrix"
tags:
  - "gitgithub"
  - "actions"
tipo: "guia"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Jobs, steps e runners]]"
  - "[[Cache e artefatos]]"
  - "[[CI na prática - testes e lint]]"
---
# Matrizes de build

> [!info] Ideia
> Uma **matriz** (`strategy.matrix`) executa o **mesmo job** várias vezes, com combinações de variáveis (sistema operacional, versão da linguagem etc.), sem repetir YAML.

## Exemplo básico
```yaml
name: Testes
on: [push, pull_request]
jobs:
  test:
    runs-on: ${{ matrix.os }}
    strategy:
      matrix:
        os: [ubuntu-latest, windows-latest]
        python-version: ["3.10", "3.11", "3.12"]
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: ${{ matrix.python-version }}
      - run: python --version
```
Gera **6 jobs** (2 sistemas × 3 versões).

```mermaid
flowchart TD
    M[Matriz] --> A[ubuntu + 3.10]
    M --> B[ubuntu + 3.11]
    M --> C[ubuntu + 3.12]
    M --> D[windows + 3.10]
    M --> E[windows + 3.11]
    M --> F[windows + 3.12]
```

## Controles
```yaml
strategy:
  fail-fast: false        # não cancela os demais se um falhar
  max-parallel: 4         # limita execuções simultâneas
  matrix:
    os: [ubuntu-latest, windows-latest]
    node: [18, 20, 22]
    exclude:              # remove combinações
      - os: windows-latest
        node: 18
    include:              # adiciona combinações ou campos extras
      - os: ubuntu-latest
        node: 22
        experimental: true
```
| Chave | Efeito |
|---|---|
| `fail-fast` | Padrão `true`: ao primeiro erro, cancela os outros jobs da matriz |
| `max-parallel` | Quantos jobs rodam ao mesmo tempo |
| `exclude` | Retira combinações específicas |
| `include` | Inclui combinações extras ou atributos |

### Tolerar falhas em combinações experimentais
```yaml
jobs:
  test:
    runs-on: ubuntu-latest
    continue-on-error: ${{ matrix.experimental || false }}
    strategy:
      matrix:
        python-version: ["3.11", "3.12"]
        experimental: [false]
        include:
          - python-version: "3.13"
            experimental: true
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: ${{ matrix.python-version }}
      - run: python --version
```

## Nomes nos checks
Cada combinação vira um check distinto (`test (ubuntu-latest, 3.12)`). Em **proteção de branch** ([[Proteção de branch e rulesets]]), exija os checks que importam — ou use um job final "agregador" que dependa de todos:
```yaml
  todos-ok:
    needs: test
    if: always()
    runs-on: ubuntu-latest
    steps:
      - run: |
          if [ "${{ needs.test.result }}" != "success" ]; then exit 1; fi
```

> [!tip] Cuidado com a cota
> Cada combinação consome minutos. Em repositórios privados, limite a matriz ao que realmente precisa ser suportado.

> [!tip] Artefatos e cache por combinação
> Inclua `${{ matrix.os }}` nos nomes de artefatos e nas chaves de cache ([[Cache e artefatos]]).

Próximo: [[CI na prática - testes e lint]]

---
⬅️ Voltar ao MOC: [[MOC 12 - GitHub Actions]]
