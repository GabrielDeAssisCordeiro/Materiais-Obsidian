---
titulo: "Anatomia de um workflow"
aliases:
  - "Sintaxe do workflow"
  - "YAML de workflow"
tags:
  - "gitgithub"
  - "actions"
  - "workflow"
tipo: "guia"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[O que é GitHub Actions]]"
  - "[[Gatilhos - on]]"
  - "[[Jobs, steps e runners]]"
---
# Anatomia de um workflow

## Exemplo completo e comentado
`.github/workflows/ci.yml`
```yaml
name: CI                         # nome exibido na aba Actions

on:                              # QUANDO executar
  push:
    branches: [main]
  pull_request:
    branches: [main]

permissions:                     # permissões do GITHUB_TOKEN (menor privilégio)
  contents: read

env:                             # variáveis para todos os jobs
  PYTHONUNBUFFERED: "1"

jobs:                            # O QUE executar
  test:                          # id do job
    name: Testes                 # nome exibido
    runs-on: ubuntu-latest       # ONDE executar (runner)
    timeout-minutes: 10
    steps:
      - name: Baixar o código
        uses: actions/checkout@v4

      - name: Configurar Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.12"
          cache: pip

      - name: Instalar dependências
        run: pip install -r requirements.txt

      - name: Rodar testes
        run: pytest -q
```

## Blocos principais
| Chave | Função |
|---|---|
| `name` | Nome do workflow |
| `on` | Eventos que disparam ([[Gatilhos - on]]) |
| `permissions` | Permissões do `GITHUB_TOKEN` |
| `env` | Variáveis de ambiente (workflow, job ou step) |
| `defaults` | Valores padrão (ex.: `run.shell`, `run.working-directory`) |
| `concurrency` | Evita execuções simultâneas do mesmo grupo |
| `jobs` | Conjunto de jobs |
| `jobs.<id>.runs-on` | Tipo de máquina |
| `jobs.<id>.steps` | Lista de passos |
| `steps[*].uses` | Executa uma **action** |
| `steps[*].run` | Executa um **comando** de shell |
| `steps[*].with` | Parâmetros da action |
| `steps[*].env` | Variáveis só deste passo |
| `steps[*].if` | Condição para rodar o passo |
| `steps[*].id` | Identificador para ler saídas |

## `uses` vs `run`
```yaml
steps:
  - uses: actions/checkout@v4          # action pronta, com versão
    with:
      fetch-depth: 0                   # baixa todo o histórico
  - run: |                             # vários comandos de shell
      echo "Linha 1"
      echo "Linha 2"
```
- `uses: dono/repo@versão` — a versão pode ser tag (`v4`), branch ou **SHA** completo (mais seguro; veja [[Boas práticas e depuração de workflows]]).
- Sem `actions/checkout`, o runner **não tem** o código do repositório.

## Contextos e expressões
Expressões usam `${{ ... }}`.
| Contexto | Exemplos |
|---|---|
| `github` | `github.repository`, `github.ref_name`, `github.sha`, `github.actor`, `github.event_name` |
| `env` | `env.PYTHONUNBUFFERED` |
| `secrets` | `secrets.MEU_TOKEN` ([[Secrets, variáveis e permissões]]) |
| `vars` | `vars.AMBIENTE` |
| `runner` | `runner.os` |
| `matrix` | `matrix.python-version` ([[Matrizes de build]]) |
| `steps` / `needs` | Saídas de passos e jobs |

```yaml
steps:
  - run: echo "Branch ${{ github.ref_name }} em ${{ runner.os }}"
  - if: github.event_name == 'push' && github.ref == 'refs/heads/main'
    run: echo "Só roda em push na main"
```

## Saídas entre passos
```yaml
steps:
  - id: versao
    run: echo "numero=1.4.2" >> "$GITHUB_OUTPUT"
  - run: echo "Versão ${{ steps.versao.outputs.numero }}"
```
Arquivos especiais: `$GITHUB_OUTPUT` (saídas), `$GITHUB_ENV` (variáveis para os próximos passos), `$GITHUB_PATH` (PATH), `$GITHUB_STEP_SUMMARY` (resumo em Markdown na página da execução).

## Validando o YAML
> [!warning] YAML é sensível à indentação
> Use **2 espaços**, nunca tabulação. Um erro de recuo faz o GitHub rejeitar o workflow ("Invalid workflow file").

> [!tip] Ferramentas
> A extensão do VS Code *GitHub Actions* e o utilitário `actionlint` apontam erros antes do push.

Próximo: [[Gatilhos - on]]

---
⬅️ Voltar ao MOC: [[MOC 12 - GitHub Actions]]
