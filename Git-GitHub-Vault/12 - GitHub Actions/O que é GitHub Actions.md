---
titulo: "O que é GitHub Actions"
aliases:
  - "Actions"
  - "CI/CD no GitHub"
tags:
  - "gitgithub"
  - "actions"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Anatomia de um workflow]]"
  - "[[Gatilhos - on]]"
  - "[[Jobs, steps e runners]]"
  - "[[MOC 11 - Issues e Projects]]"
  - "[[GitHub Actions]]"
---
# O que é GitHub Actions

> [!info] Definição
> **GitHub Actions** é a plataforma de **automação e CI/CD** do GitHub. Você descreve **o que fazer e quando** em arquivos **YAML** dentro do repositório; o GitHub executa em máquinas virtuais (*runners*) sempre que um **evento** acontece (push, PR, agenda, clique manual...).

## CI e CD
| Sigla | Significado | Exemplo |
|---|---|---|
| **CI** | Integração Contínua | A cada push/PR: instalar, **testar**, rodar *linter*, *build* |
| **CD** | Entrega/Implantação Contínua | Após aprovação: **publicar** versão, fazer deploy |

```mermaid
flowchart LR
    A[Push / PR] --> B[Build]
    B --> C[Testes]
    C --> D[Lint / Análise]
    D --> E{main?}
    E -- Sim --> F[Deploy / Release]
    E -- Não --> G[Resultado no PR ✅/❌]
```

## Vocabulário
| Termo | O que é |
|---|---|
| **Workflow** | Um arquivo YAML em `.github/workflows/` com um processo automatizado |
| **Event (evento)** | O que dispara o workflow (`push`, `pull_request`, `schedule`...) |
| **Job** | Conjunto de passos executado em **um runner**; jobs rodam em paralelo por padrão |
| **Step (passo)** | Uma tarefa: um comando (`run`) ou uma action (`uses`) |
| **Action** | Componente reutilizável (ex.: `actions/checkout`) |
| **Runner** | Máquina que executa o job (Ubuntu, Windows, macOS ou própria) |
| **Artifact** | Arquivo gerado por um job e guardado/compartilhado |
| **Secret** | Valor sensível guardado de forma criptografada |

## Hierarquia
```mermaid
flowchart TD
    W[Workflow<br/>.github/workflows/ci.yml] --> E[Evento: on]
    W --> J1[Job: lint]
    W --> J2[Job: test]
    J1 --> S1[Step: checkout]
    J1 --> S2[Step: ruff check .]
    J2 --> S3[Step: checkout]
    J2 --> S4[Step: pytest]
```

## O que dá para automatizar
- Testes e *build* a cada PR
- Publicação de pacotes e imagens Docker
- Deploy em servidores e nuvem
- Criação de **releases** a partir de tags
- Rotulagem de PRs, fechamento de issues inativas ([[Automações em Issues e Projects]])
- Tarefas agendadas (relatórios, backups, verificação de links)

## Primeiro workflow (olá, mundo)
`.github/workflows/ola.yml`
```yaml
name: Olá mundo
on: [push]
jobs:
  saudacao:
    runs-on: ubuntu-latest
    steps:
      - run: echo "Olá, GitHub Actions!"
```
Depois de `git push`, abra a aba **Actions** do repositório e veja a execução.

```bash
$ gh run list --limit 1
STATUS  TITLE         WORKFLOW     BRANCH  EVENT  ID
✓       Adiciona ola  Olá mundo    main    push   9876543210
```

## Custos e limites
- Repositórios **públicos**: runners hospedados pelo GitHub gratuitos.
- Repositórios **privados**: há uma cota mensal de minutos gratuitos que depende do plano; acima dela, cobra-se por uso.
- Runners Linux são os mais baratos; Windows e macOS consomem a cota mais rápido.

Confira os valores atuais em [docs.github.com](https://docs.github.com/actions).

> [!tip] Onde ficam os arquivos
> Sempre em `.github/workflows/` e com extensão `.yml` ou `.yaml`. Cada arquivo é um workflow independente.

## Veja também

- [[GitHub Actions]]

Próximo: [[Anatomia de um workflow]]

---
⬅️ Voltar ao MOC: [[MOC 12 - GitHub Actions]]
