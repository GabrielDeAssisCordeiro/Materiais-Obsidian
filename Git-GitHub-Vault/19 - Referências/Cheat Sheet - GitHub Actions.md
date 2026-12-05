---
titulo: "Cheat Sheet - GitHub Actions"
aliases:
  - "Cheatsheet Actions"
  - "Cheatsheet - GitHub Actions"
tags:
  - "gitgithub"
  - "referencia"
  - "cheat-sheet"
  - "actions"
tipo: "referencia"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Cheat Sheet - GitHub CLI]]"
  - "[[Anatomia de um workflow]]"
  - "[[Gatilhos - on]]"
---
# Cheat Sheet - GitHub Actions

## Esqueleto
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

## Gatilhos
| Evento | Observação |
|---|---|
| `push` / `pull_request` | Filtros: `branches`, `tags`, `paths` |
| `workflow_dispatch` | Manual, com `inputs` |
| `schedule` | `cron` em UTC |
| `release` | `types: [published]` |
| `workflow_call` | Workflow reutilizável |
| `issues`, `issue_comment` | Automação de issues |

## Contextos mais usados
| Expressão | Valor |
|---|---|
| `${{ github.sha }}` | Commit |
| `${{ github.ref_name }}` | Nome da branch/tag |
| `${{ github.actor }}` | Quem disparou |
| `${{ github.event_name }}` | Evento |
| `${{ runner.os }}` | Sistema do runner |
| `${{ secrets.NOME }}` / `${{ vars.NOME }}` | Segredos / variáveis |
| `${{ matrix.x }}` | Valor da matriz |
| `${{ needs.job.outputs.x }}` | Saída de outro job |
| `${{ steps.id.outputs.x }}` | Saída de um passo |

## Peças comuns
Cada trecho abaixo é um fragmento válido para colar no lugar certo do workflow.

**Condição em um passo**
```yaml
- if: github.ref == 'refs/heads/main'
  run: echo "só na main"
```

**Saída de um passo, usada no seguinte**
```yaml
- id: v
  run: echo "versao=1.0.0" >> "$GITHUB_OUTPUT"
- run: echo "${{ steps.v.outputs.versao }}"
```

**Matriz (dentro do job)**
```yaml
strategy:
  fail-fast: false
  matrix:
    os: [ubuntu-latest, windows-latest]
    python-version: ["3.11", "3.12"]
```

**Dependência entre jobs**
```yaml
needs: [lint, test]
```

**Ambiente com aprovação**
```yaml
environment:
  name: production
```

**Artefato**
```yaml
- uses: actions/upload-artifact@v4
  with:
    name: pacote
    path: dist/
```

**Cache manual**
```yaml
- uses: actions/cache@v4
  with:
    path: ~/.cache/pip
    key: pip-${{ runner.os }}-${{ hashFiles('requirements.txt') }}
```

## Permissões (`GITHUB_TOKEN`)
```yaml
permissions:
  contents: read          # padrão seguro
  pull-requests: write    # eleve só onde precisa
  id-token: write         # OIDC
```

## Segurança em 5 linhas
1. `permissions` mínimas.
2. Nunca `${{ github.event... }}` direto em `run:`; use `env`.
3. Sem `pull_request_target` executando código do PR.
4. Fixe actions de terceiros (SHA).
5. Segredos por *environment*; prefira OIDC.

## Depuração
```bash
gh run list
gh run view <id> --log-failed
gh run rerun <id> --failed
actionlint
act -j test
```

Detalhes: [[MOC 12 - GitHub Actions]] · [[Segurança de workflows do Actions]]

---
⬅️ Voltar ao MOC: [[MOC 19 - Referências]]
