---
titulo: "Gatilhos - on"
aliases:
  - "Eventos do Actions"
  - "on: push"
  - "cron no Actions"
  - "Gatilhos (on)"
tags:
  - "gitgithub"
  - "actions"
tipo: "guia"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Anatomia de um workflow]]"
  - "[[Jobs, steps e runners]]"
  - "[[Segurança de workflows do Actions]]"
---
# Gatilhos - on

A chave `on` define **quando** o workflow roda.

## Formas de escrever
```yaml
on: push                      # um evento
```
```yaml
on: [push, pull_request]      # vários eventos
```
```yaml
on:                           # com filtros
  push:
    branches: [main]
```

## Eventos mais usados
| Evento | Dispara quando... |
|---|---|
| `push` | Há push em branches ou tags |
| `pull_request` | PR é aberto, atualizado ou reaberto |
| `workflow_dispatch` | Alguém clica em **Run workflow** (ou usa a API/`gh`) |
| `schedule` | Chega a hora agendada (cron, em **UTC**) |
| `release` | Uma release é criada/publicada |
| `workflow_call` | Outro workflow o chama ([[Workflows reutilizáveis e actions compostas]]) |
| `issues`, `issue_comment` | Eventos de issues ([[Automações em Issues e Projects]]) |
| `workflow_run` | Outro workflow terminou |

## Filtros por branch, tag e caminho
```yaml
on:
  push:
    branches:
      - main
      - "release/**"
    tags:
      - "v*"
    paths:
      - "src/**"
      - "requirements.txt"
    paths-ignore:
      - "docs/**"
  pull_request:
    types: [opened, synchronize, reopened]
    branches: [main]
```
- `branches`/`tags` aceitam *globs* (`*`, `**`).
- `paths` roda o workflow **só** se esses arquivos mudarem.
- Não misture `paths` com `paths-ignore` no mesmo evento.

## Execução manual com parâmetros
```yaml
on:
  workflow_dispatch:
    inputs:
      ambiente:
        description: Ambiente de destino
        required: true
        default: staging
        type: choice
        options:
          - staging
          - production
      depurar:
        description: Ativar logs extras
        type: boolean
        default: false
jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - run: echo "Destino ${{ inputs.ambiente }} (debug=${{ inputs.depurar }})"
```
Pela linha de comando:
```bash
$ gh workflow run deploy.yml -f ambiente=staging -f depurar=true
✓ Created workflow_dispatch event for deploy.yml at main
```

## Agendamento (cron)
```yaml
on:
  schedule:
    - cron: "30 5 * * 1-5"      # 05:30 UTC, de segunda a sexta
```
Formato: `minuto hora dia-do-mês mês dia-da-semana`.
> [!warning] Horário em UTC e atrasos
> O fuso é **UTC** (Brasília = UTC−3). Execuções agendadas podem **atrasar** em horários de pico, e workflows agendados em repositórios inativos por muito tempo podem ser desativados pelo GitHub.

## `pull_request` vs `push`
| | `push` | `pull_request` |
|---|---|---|
| Código testado | Da branch enviada | **Merge simulado** do PR com a base |
| Permissões em PRs de fork | — | Somente leitura, sem secrets |
| Uso típico | CI na `main`, tags/releases | CI de validação de PR |

> [!warning] `pull_request_target`
> Roda com permissões do repositório base. **Não** execute código do PR nele. Veja [[Segurança de workflows do Actions]].

## Evitar execuções duplicadas
Se o mesmo commit dispara `push` **e** `pull_request`, restrinja:
```yaml
on:
  push:
    branches: [main]
  pull_request:
```
(Push só na `main`; branches de feature rodam via PR.)

## Cancelar execuções antigas
```yaml
concurrency:
  group: ci-${{ github.ref }}
  cancel-in-progress: true
```

Próximo: [[Jobs, steps e runners]]

---
⬅️ Voltar ao MOC: [[MOC 12 - GitHub Actions]]
