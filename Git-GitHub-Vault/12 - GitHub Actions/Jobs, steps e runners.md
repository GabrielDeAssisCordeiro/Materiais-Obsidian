---
titulo: "Jobs, steps e runners"
aliases:
  - "Jobs"
  - "Runners"
  - "needs"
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
  - "[[Secrets, variáveis e permissões]]"
---
# Jobs, steps e runners

## Jobs em paralelo e em sequência
Por padrão, **jobs rodam em paralelo**, cada um em um runner limpo. Use `needs` para criar dependências:

```yaml
name: Pipeline
on: [push]
jobs:
  lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: echo "lint ok"

  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: echo "testes ok"

  build:
    needs: [lint, test]          # só roda depois dos dois
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: echo "build ok"
```
```mermaid
flowchart LR
    L[lint] --> B[build]
    T[test] --> B
```

> [!warning] Cada job tem um ambiente novo
> Arquivos criados em um job **não existem** em outro. Para passar arquivos, use **artefatos**; para passar valores, use **outputs** ([[Cache e artefatos]]).

## Saídas entre jobs
```yaml
jobs:
  versao:
    runs-on: ubuntu-latest
    outputs:
      numero: ${{ steps.calc.outputs.numero }}
    steps:
      - id: calc
        run: echo "numero=1.5.0" >> "$GITHUB_OUTPUT"

  usar:
    needs: versao
    runs-on: ubuntu-latest
    steps:
      - run: echo "Versão ${{ needs.versao.outputs.numero }}"
```

## Condições (`if`)
```yaml
jobs:
  deploy:
    if: github.ref == 'refs/heads/main' && github.event_name == 'push'
    runs-on: ubuntu-latest
    steps:
      - run: echo "Só na main"
      - if: failure()
        run: echo "Algo falhou antes"
      - if: always()
        run: echo "Roda sempre (limpeza)"
```
Funções de status: `success()` (padrão), `failure()`, `always()`, `cancelled()`.

## Runners
| Runner | Observação |
|---|---|
| `ubuntu-latest` | Linux; o mais comum e econômico |
| `ubuntu-24.04`, `ubuntu-22.04` | Versão fixa do Ubuntu |
| `windows-latest` | Windows Server |
| `macos-latest` | macOS (Apple Silicon); consome mais a cota |
| `self-hosted` | Máquina **sua**, registrada no repositório/organização |

> [!note] `-latest` muda com o tempo
> Para reprodutibilidade, fixe a versão (`ubuntu-24.04`).

> [!warning] Runners próprios em repositórios públicos
> Um PR de fork pode executar código no **seu** servidor. Evite `self-hosted` em repositórios públicos ([[Segurança de workflows do Actions]]).

## Outros recursos de job
```yaml
jobs:
  integracao:
    runs-on: ubuntu-latest
    timeout-minutes: 15
    defaults:
      run:
        shell: bash
        working-directory: app
    services:
      postgres:
        image: postgres:16
        env:
          POSTGRES_PASSWORD: teste
        ports: ["5432:5432"]
        options: >-
          --health-cmd pg_isready
          --health-interval 10s
          --health-timeout 5s
          --health-retries 5
    steps:
      - uses: actions/checkout@v4
      - run: echo "Postgres em localhost:5432"
```
- `timeout-minutes`: evita jobs presos consumindo cota (padrão: 360).
- `services`: contêineres auxiliares (bancos, filas).
- `container`: roda o job **dentro** de uma imagem Docker.

## Ver o resultado
```bash
$ gh run list
$ gh run view 9876543210 --log-failed
$ gh run watch
```

Próximo: [[Secrets, variáveis e permissões]]

---
⬅️ Voltar ao MOC: [[MOC 12 - GitHub Actions]]
