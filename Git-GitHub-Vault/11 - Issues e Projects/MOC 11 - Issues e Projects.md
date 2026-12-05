---
titulo: "MOC 11 - Issues e Projects"
aliases: []
tags:
  - "gitgithub"
  - "issues"
tipo: "moc"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Home - Git e GitHub]]"
  - "[[MOC 10 - Fluxos de Trabalho]]"
  - "[[MOC 12 - GitHub Actions]]"
---
# MOC 11 - Issues e Projects

> [!abstract] Objetivo da pasta
> Planejar, organizar e acompanhar o trabalho com issues, labels, milestones, Projects e automações.

## Notas
| Nota | Conteúdo |
|---|---|
| [[Issues]] | Anatomia, boas práticas, vínculos com PRs |
| [[Templates de issue]] | Markdown e issue forms (YAML) |
| [[Labels]] | Categorizar e filtrar |
| [[Milestones]] | Metas e versões |
| [[GitHub Projects]] | Tabela, quadro e roadmap |
| [[Automações em Issues e Projects]] | Workflows para labels, projetos e inativos |
| [[Triagem e Discussions]] | Processo de triagem e fórum |

## Do problema à entrega
```mermaid
flowchart LR
    I[Issue] --> L[Labels]
    L --> M[Milestone]
    M --> P[Project]
    P --> B[Branch]
    B --> PR["PR (Closes #N)"]
    PR --> D[Issue fechada<br/>e card Done]
```

## Cola rápida
```bash
gh issue create --title "Titulo" --label bug
gh issue list --label bug --state open
gh label create "prioridade: alta" --color D93F0B
gh issue edit 12 --milestone "v1.2.0"
gh project item-add 1 --owner @me --url <url-da-issue>
```

## Checklist de conclusão
- [ ] Abri e fechei uma issue via PR com `Closes #N`
- [ ] Criei templates de issue (um deles em YAML)
- [ ] Defini um conjunto enxuto de labels
- [ ] Montei um Project com visões Board e Table
- [ ] Automatizei ao menos uma tarefa (labeler ou stale)

> [!tip] Próxima pasta
> Automatize testes e entregas: [[MOC 12 - GitHub Actions]].

---
⬅️ Voltar à [[Home - Git e GitHub]] · Anterior: [[MOC 10 - Fluxos de Trabalho]]
