---
titulo: "CI na prática: testes e lint"
aliases:
  - "CI Python"
  - "CI Node"
  - "CI na prática: testes e lint"
tags:
  - "gitgithub"
  - "actions"
tipo: "guia"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Anatomia de um workflow]]"
  - "[[Matrizes de build]]"
  - "[[Cache e artefatos]]"
  - "[[Proteção de branch e rulesets]]"
---
# CI na prática: testes e lint

Dois pipelines completos e prontos para adaptar. Ambos rodam em **push na `main`** e em **Pull Requests**.

## Python (pytest + ruff)
`.github/workflows/ci-python.yml`
```yaml
name: CI Python
on:
  push:
    branches: [main]
  pull_request:

permissions:
  contents: read

concurrency:
  group: ci-python-${{ github.ref }}
  cancel-in-progress: true

jobs:
  lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
          cache: pip
      - run: pip install ruff
      - run: ruff check .

  test:
    runs-on: ubuntu-latest
    needs: lint
    strategy:
      fail-fast: false
      matrix:
        python-version: ["3.11", "3.12"]
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: ${{ matrix.python-version }}
          cache: pip
      - run: pip install -r requirements.txt pytest pytest-cov
      - run: pytest --cov=src --cov-report=xml -q
      - uses: actions/upload-artifact@v4
        with:
          name: cobertura-${{ matrix.python-version }}
          path: coverage.xml
```

## Node.js (ESLint + testes)
`.github/workflows/ci-node.yml`
```yaml
name: CI Node
on:
  push:
    branches: [main]
  pull_request:

permissions:
  contents: read

jobs:
  build-test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        node-version: [20, 22]
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: ${{ matrix.node-version }}
          cache: npm
      - run: npm ci
      - run: npm run lint
      - run: npm test
      - run: npm run build --if-present
```

## Como ler o resultado
No PR, a seção **Checks** mostra ✅/❌ por job. Clique em **Details** para ver o log passo a passo. Pelo terminal:
```bash
$ gh pr checks 15
✓  lint                  22s
✓  test (3.11)           41s
✓  test (3.12)           39s
$ gh run view --log-failed
```

## Distintivo (badge) no README
```markdown
![CI](https://github.com/anasouza/meu-projeto/actions/workflows/ci-python.yml/badge.svg)
```
Ele mostra *passing* ou *failing* ([[README e Markdown no GitHub]]).

## Exigir o CI antes do merge
Em **Branch protection/Rulesets**, marque **Require status checks to pass** e selecione `lint` e `test` ([[Proteção de branch e rulesets]]).

> [!warning] O check só aparece depois de rodar uma vez
> Para ser selecionado nas regras, o job precisa ter executado ao menos uma vez no repositório.

## O que um bom CI faz
1. **Rápido** (minutos): use cache e execuções paralelas.
2. **Confiável**: sem testes instáveis (*flaky*).
3. **Claro**: falhou, a mensagem diz o que consertar.
4. **Obrigatório** para integrar na `main`.

> [!tip] Reproduza localmente
> Rode os mesmos comandos do workflow na sua máquina antes do push (ou use a ferramenta `act`, citada em [[Boas práticas e depuração de workflows]]).

> [!example] Projeto prático
> Monte esse pipeline passo a passo em [[MOC 17 - Projetos Práticos]].

Próximo: [[CD e deploy com environments]]

---
⬅️ Voltar ao MOC: [[MOC 12 - GitHub Actions]]
