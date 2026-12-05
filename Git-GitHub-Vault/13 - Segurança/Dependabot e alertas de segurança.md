---
titulo: "Dependabot e alertas de segurança"
aliases:
  - "dependabot.yml"
  - "Alertas de dependências"
tags:
  - "gitgithub"
  - "seguranca"
  - "actions"
tipo: "guia"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Visão geral de segurança no Git e GitHub]]"
  - "[[Boas práticas e depuração de workflows]]"
  - "[[Code scanning, advisories e política de segurança]]"
  - "[[Integração com SAST e SCA - Semgrep SonarQube Dependabot e Snyk]]"
---
# Dependabot e alertas de segurança

> [!info] Por que importa
> A maior parte do código de um projeto moderno vem de **dependências**. Uma biblioteca vulnerável compromete todo o sistema. O **Dependabot** monitora e ajuda a mantê-las atualizadas.

## Três recursos
| Recurso | O que faz |
|---|---|
| **Dependabot alerts** | Avisa quando uma dependência tem vulnerabilidade conhecida (banco de advisories do GitHub) |
| **Dependabot security updates** | Abre **PRs automáticos** que corrigem a vulnerabilidade |
| **Dependabot version updates** | Abre PRs **periódicos** para atualizar versões, mesmo sem vulnerabilidade |

## Ativando
**Settings → Code security** (ou *Advanced Security*):
- **Dependency graph** (grafo de dependências)
- **Dependabot alerts**
- **Dependabot security updates**

Os alertas aparecem na aba **Security → Dependabot**, com severidade (*low, moderate, high, critical*) e a versão corrigida.

## Atualizações de versão: `dependabot.yml`
`.github/dependabot.yml`
```yaml
version: 2
updates:
  - package-ecosystem: "pip"
    directory: "/"
    schedule:
      interval: "weekly"
      day: "monday"
    open-pull-requests-limit: 5
    labels:
      - "dependencies"
    groups:
      minor-and-patch:
        update-types:
          - "minor"
          - "patch"

  - package-ecosystem: "npm"
    directory: "/"
    schedule:
      interval: "weekly"

  - package-ecosystem: "github-actions"
    directory: "/"
    schedule:
      interval: "weekly"
```
| Chave | Significado |
|---|---|
| `package-ecosystem` | `pip`, `npm`, `maven`, `gradle`, `docker`, `github-actions`, `composer`, `nuget`, `cargo`, `gomod`... |
| `directory` | Onde está o arquivo de dependências (`/` = raiz) |
| `schedule.interval` | `daily`, `weekly`, `monthly` |
| `open-pull-requests-limit` | Máximo de PRs abertos |
| `groups` | Agrupa várias atualizações em um só PR (menos ruído) |
| `labels`, `reviewers`, `ignore` | Metadados e exceções |

> [!tip] Inclua `github-actions`
> Mantém as actions dos seus workflows atualizadas ([[Boas práticas e depuração de workflows]]).

## Fluxo de um PR do Dependabot
```mermaid
flowchart LR
    A[Nova versão ou vulnerabilidade] --> B[Dependabot abre PR]
    B --> C[CI roda]
    C --> D{Testes passam?}
    D -- Sim --> E[Revisar e mesclar]
    D -- Não --> F[Investigar ou ignorar]
```
Comandos úteis nos comentários do PR: `@dependabot rebase`, `@dependabot recreate`, `@dependabot ignore this minor version`.

## Auto-merge de atualizações seguras
```yaml
name: Auto-merge do Dependabot
on: pull_request

permissions:
  contents: write
  pull-requests: write

jobs:
  dependabot:
    runs-on: ubuntu-latest
    if: github.actor == 'dependabot[bot]'
    steps:
      - name: Habilitar auto-merge
        run: gh pr merge --auto --squash "$PR_URL"
        env:
          PR_URL: ${{ github.event.pull_request.html_url }}
          GH_TOKEN: ${{ secrets.GITHUB_TOKEN }}
```
O merge só ocorre quando os **checks obrigatórios** passam ([[Estratégias de merge em Pull Requests]]). Use com **testes confiáveis**, ou restrinja a atualizações de *patch*.

## Outras práticas
- **Lockfiles** versionados (`package-lock.json`, `poetry.lock`): builds reproduzíveis.
- Auditoria local: `npm audit`, `pip-audit`.
- Revise **licenças** das dependências novas ([[Licenças de código aberto]]).
- Evite dependências abandonadas ou com um único mantenedor para código crítico.

> [!warning] PRs de atualização também precisam de revisão
> Leia as notas de versão e o diff, principalmente em atualizações *major*.

## Veja também

- [[Integração com SAST e SCA - Semgrep SonarQube Dependabot e Snyk]]

Próximo: [[Segurança de workflows do Actions]]

---
⬅️ Voltar ao MOC: [[MOC 13 - Segurança]]
