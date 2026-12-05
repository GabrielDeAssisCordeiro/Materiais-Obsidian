---
titulo: "Projeto 07: Pipeline de CI com GitHub Actions"
aliases:
  - "CI com Actions"
tags:
  - "gitgithub"
  - "projetos"
  - "actions"
tipo: "projeto"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[MOC 12 - GitHub Actions]]"
  - "[[CI na prática - testes e lint]]"
  - "[[Matrizes de build]]"
  - "[[Proteção de branch e rulesets]]"
---
# Projeto 07: Pipeline de CI com GitHub Actions

> [!abstract] Resumo
> **Nível:** 🟡 intermediário · **Tempo:** 60 min · **Você vai praticar:** workflow YAML, testes automáticos em PRs, matriz de versões, cache, badge e check obrigatório.

## 🎯 Objetivo
Criar um projeto Python simples com testes e um workflow que **roda os testes a cada push e Pull Request**, bloqueando integrações quebradas.

## ✅ Pré-requisitos
- Python 3 e `pip` instalados (`python3 --version`)
- Repositório no GitHub ([[Criando um repositório no GitHub]])
- Leitura de [[Anatomia de um workflow]] e [[CI na prática - testes e lint]]

## 🪜 Passo a passo

### 1. Crie o projeto
```bash
$ mkdir calculadora-ci && cd calculadora-ci
$ git init -b main
$ python3 -m venv .venv
$ printf ".venv/\n__pycache__/\n.pytest_cache/\n" > .gitignore
```
**`calc.py`**
```python
def soma(a, b):
    return a + b


def subtrai(a, b):
    return a - b


def divide(a, b):
    if b == 0:
        raise ValueError("divisão por zero")
    return a / b
```
**`test_calc.py`**
```python
import pytest

from calc import divide, soma, subtrai


def test_soma():
    assert soma(2, 3) == 5


def test_subtrai():
    assert subtrai(5, 3) == 2


def test_divide():
    assert divide(10, 2) == 5


def test_divide_por_zero():
    with pytest.raises(ValueError):
        divide(1, 0)
```
**`requirements.txt`**
```text
pytest>=8.0
```

### 2. Rode os testes localmente
```bash
$ source .venv/bin/activate          # Windows: .venv\Scripts\activate
$ pip install -r requirements.txt
$ pytest -q
....                                                                     [100%]
4 passed in 0.02s
```
> [!tip] Primeiro local, depois CI
> Se não passa na sua máquina, não passará no CI.

### 3. Escreva o workflow
`.github/workflows/ci.yml`
```yaml
name: CI

on:
  push:
    branches: [main]
  pull_request:

permissions:
  contents: read

concurrency:
  group: ci-${{ github.ref }}
  cancel-in-progress: true

jobs:
  test:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
          cache: pip
      - run: pip install -r requirements.txt
      - run: pytest -q
```

### 4. Publique e acompanhe
```bash
$ git add .
$ git commit -m "ci: adiciona projeto com testes e workflow"
$ gh repo create calculadora-ci --public --source=. --remote=origin --push
```
(Sem o `gh`: crie o repositório vazio no site, `git remote add origin ...` e `git push -u origin main`.)

Abra a aba **Actions**: o workflow **CI** deve ficar verde ✅. Pelo terminal:
```bash
$ gh run list --limit 1
STATUS  TITLE                                       WORKFLOW  BRANCH  EVENT  ID
✓       ci: adiciona projeto com testes e workflow  CI        main    push   9876543210
$ gh run watch
```

### 5. Quebre o teste de propósito (via PR)
```bash
$ git switch -c fix/subtracao-errada
```
Edite `calc.py` e troque `a - b` por `a + b` na função `subtrai`.
```bash
$ git commit -am "fix: altera subtração (com erro proposital)"
$ git push -u origin fix/subtracao-errada
$ gh pr create --fill
```
No PR, o check **test** aparece ❌. Leia o log:
```bash
$ gh pr checks
test  fail  12s  https://github.com/SEU-USUARIO/calculadora-ci/actions/runs/...
$ gh run view --log-failed
...
E   assert 8 == 2
```
Corrija o erro, `git commit -am "fix: restaura subtração"` e `git push`: o PR volta a ✅.

### 6. Adicione uma matriz de versões
Troque o job por:
```yaml
jobs:
  test:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    strategy:
      fail-fast: false
      matrix:
        python-version: ["3.11", "3.12", "3.13"]
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: ${{ matrix.python-version }}
          cache: pip
      - run: pip install -r requirements.txt
      - run: pytest -q
```
Os checks aparecem como `test (3.11)`, `test (3.12)`, `test (3.13)` ([[Matrizes de build]]).

### 7. Adicione um *linter*
Acrescente um job paralelo:
```yaml
  lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install ruff
      - run: ruff check .
```

### 8. Badge no README
```markdown
# Calculadora CI

![CI](https://github.com/SEU-USUARIO/calculadora-ci/actions/workflows/ci.yml/badge.svg)
```

### 9. Torne o CI obrigatório
**Settings → Branches → Add branch protection rule** (ou *Rules → Rulesets*) para `main`:
- ✅ *Require a pull request before merging*
- ✅ *Require status checks to pass* → selecione `test (3.12)` e `lint` ([[Proteção de branch e rulesets]])

Agora um PR com testes quebrados **não pode ser mesclado**.

## 🏁 Resultado esperado
- Aba **Actions** com execuções verdes na `main` e vermelhas no PR quebrado (depois corrigido).
- O badge do README mostrando **passing**.
- O botão de merge do PR **bloqueado** enquanto o check estiver falhando.
- Cache do `pip` sendo restaurado nas execuções seguintes (passo `Post Run actions/setup-python`).

## 🚀 Desafio extra
1. Gere **cobertura** com `pytest --cov=calc --cov-report=xml` e envie `coverage.xml` como **artefato** ([[Cache e artefatos]]).
2. Faça o workflow rodar também em `windows-latest` (matriz por SO).
3. Adicione `workflow_dispatch` e execute manualmente com `gh workflow run ci.yml`.
4. Valide o YAML com `actionlint`.
5. Crie um **workflow reutilizável** com os passos de setup ([[Workflows reutilizáveis e actions compostas]]).
6. Adicione o ecossistema `github-actions` ao Dependabot ([[Dependabot e alertas de segurança]]).

## ❓ Se algo deu errado
- Workflow não aparece → [[Problemas no GitHub, Actions e Pages]]
- `Invalid workflow file` → indentação; valide com `actionlint`
- Check obrigatório "Waiting for status to be reported" → rode o workflow ao menos uma vez e confira o nome do job

## ☑️ Checklist
- [ ] Testes passam localmente e no CI
- [ ] Vi um PR falhar e o corrigi
- [ ] Matriz e cache funcionando
- [ ] Badge no README
- [ ] Check obrigatório configurado

Próximo projeto: [[Projeto 08 - Publicar site com GitHub Pages]]

---
⬅️ Voltar ao MOC: [[MOC 17 - Projetos Práticos]]
