---
titulo: "MOC 12 - GitHub Actions"
aliases: []
tags:
  - "gitgithub"
  - "actions"
tipo: "moc"
nivel: "avancado"
criado: "2026-11-18"
relacionados:
  - "[[Home - Git e GitHub]]"
  - "[[MOC 11 - Issues e Projects]]"
  - "[[MOC 13 - Segurança]]"
---
# MOC 12 - GitHub Actions

> [!abstract] Objetivo da pasta
> Automatizar testes, builds, releases e deploys com workflows YAML.

## Notas
| Nota | Conteúdo |
|---|---|
| [[O que é GitHub Actions]] | Conceitos, CI/CD, primeiro workflow |
| [[Anatomia de um workflow]] | Estrutura, `uses`/`run`, contextos |
| [[Gatilhos - on]] | push, PR, cron, manual, filtros |
| [[Jobs, steps e runners]] | `needs`, `if`, runners, services |
| [[Secrets, variáveis e permissões]] | Segredos, `GITHUB_TOKEN`, OIDC |
| [[Cache e artefatos]] | Acelerar e compartilhar resultados |
| [[Matrizes de build]] | Várias combinações de ambiente |
| [[CI na prática - testes e lint]] | Pipelines Python e Node |
| [[CD e deploy com environments]] | Aprovações, deploy e release automática |
| [[Workflows reutilizáveis e actions compostas]] | `workflow_call` e `composite` |
| [[Boas práticas e depuração de workflows]] | Logs, `act`, erros comuns |

Segurança dos workflows: [[Segurança de workflows do Actions]].

## Visão geral
```mermaid
flowchart LR
    E[Evento] --> W[Workflow]
    W --> J1[Job lint]
    W --> J2[Job test matriz]
    J1 --> J3[Job build]
    J2 --> J3
    J3 --> J4[Deploy<br/>environment]
```

## Cola rápida
```bash
gh workflow list
gh workflow run deploy.yml -f ambiente=staging
gh run list --limit 5
gh run view <id> --log-failed
gh run rerun <id> --failed
gh secret set NOME
```

## Checklist de conclusão
- [ ] Criei um workflow de CI que roda em PRs
- [ ] Usei matriz, cache e artefatos
- [ ] Configurei um environment com aprovação
- [ ] Automatizei uma release a partir de uma tag
- [ ] Defini `permissions` mínimas em todos os workflows

> [!tip] Próxima pasta
> Proteja contas, commits e pipelines: [[MOC 13 - Segurança]].

---
⬅️ Voltar à [[Home - Git e GitHub]] · Anterior: [[MOC 11 - Issues e Projects]]
