---
titulo: "MOC 09 - Pull Requests e Code Review"
aliases: []
tags:
  - "gitgithub"
  - "pull-request"
tipo: "moc"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Home - Git e GitHub]]"
  - "[[MOC 08 - GitHub Fundamentos]]"
  - "[[MOC 10 - Fluxos de Trabalho]]"
---
# MOC 09 - Pull Requests e Code Review

> [!abstract] Objetivo da pasta
> Colaborar com segurança: abrir PRs, revisar código, automatizar responsabilidades e proteger branches importantes.

## Notas
| Nota | Conteúdo |
|---|---|
| [[Pull Requests - conceito e fluxo]] | O que é um PR, anatomia, estados |
| [[Criando um Pull Request]] | Pela interface e pelo `gh` |
| [[Code review]] | Como revisar e ser revisado |
| [[Boas práticas para Pull Requests]] | Tamanho, descrição, checklist |
| [[Templates de Pull Request]] | `pull_request_template.md` |
| [[CODEOWNERS]] | Donos automáticos do código |
| [[Proteção de branch e rulesets]] | Exigir revisão e CI |
| [[Estratégias de merge em Pull Requests]] | Merge commit, squash, rebase |
| [[Atualizando e resolvendo conflitos em um PR]] | Manter o PR em dia |

## Ciclo de vida do PR
```mermaid
flowchart LR
    A[Branch] --> B[Abrir PR]
    B --> C[CI + Revisão]
    C --> D{Aprovado?}
    D -- Não --> E[Ajustes]
    E --> C
    D -- Sim --> F[Merge]
    F --> G[Apagar branch]
```

## Cola rápida
```bash
git switch -c feature/x && git push -u origin feature/x
gh pr create --fill --draft
gh pr checkout 15
gh pr review 15 --approve
gh pr merge 15 --squash --delete-branch
```

## Checklist de conclusão
- [ ] Abri um PR com boa descrição e `Closes #N`
- [ ] Revisei um PR com comentários e sugestões
- [ ] Criei um template de PR e um `CODEOWNERS`
- [ ] Protegi a `main` exigindo PR e CI
- [ ] Sei escolher entre merge commit, squash e rebase

> [!tip] Próxima pasta
> Como equipes organizam branches e releases: [[MOC 10 - Fluxos de Trabalho]].

---
⬅️ Voltar à [[Home - Git e GitHub]] · Anterior: [[MOC 08 - GitHub Fundamentos]]
