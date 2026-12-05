---
titulo: "GitHub vs GitLab vs Bitbucket"
aliases:
  - "Plataformas Git"
  - "Alternativas ao GitHub"
tags:
  - "gitgithub"
  - "fundamentos"
  - "github"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[Git vs GitHub]]"
  - "[[Repositório local e remoto]]"
  - "[[MOC 08 - GitHub Fundamentos]]"
---
# GitHub vs GitLab vs Bitbucket

Todos hospedam repositórios **Git**. O que muda é o ecossistema ao redor. Como você aprende Git, o conhecimento serve para qualquer um deles.

| | **GitHub** | **GitLab** | **Bitbucket** |
|---|---|---|---|
| Empresa | Microsoft (desde 2018) | GitLab Inc. | Atlassian |
| Ponto forte | Maior comunidade open source; ecossistema de integrações | Plataforma DevOps integrada; autohospedagem (self-managed) | Integração nativa com Jira e outros produtos Atlassian |
| Revisão de código | *Pull Request* | *Merge Request* | *Pull Request* |
| CI/CD nativo | GitHub Actions | GitLab CI/CD | Bitbucket Pipelines |
| Hospedar no seu servidor | Possível (GitHub Enterprise Server) | Possível, inclusive em edição de código aberto | Possível (Data Center) |
| Quando escolher | Open source, portfólio, equipes que querem o padrão de mercado | Quem quer tudo em uma plataforma ou precisa de self-hosting | Times que já vivem no Jira/Confluence |

> [!info] Outras opções
> **Gitea**, **Forgejo** e **Azure DevOps Repos** também são comuns, principalmente em empresas e instalações próprias.

> [!warning] Recursos, planos e limites mudam
> Preços, cotas e funcionalidades gratuitas variam com o tempo. Consulte sempre as páginas oficiais antes de decidir: [github.com](https://github.com), [gitlab.com](https://gitlab.com), [bitbucket.org](https://bitbucket.org).

## Por que este material foca no GitHub?
- É o serviço mais usado para open source e portfólios.
- A maior parte dos conceitos (fork, PR, issues, CI) tem equivalente nos outros.
- Você pode ter **mais de um remoto** no mesmo repositório e usar vários serviços ao mesmo tempo.

```mermaid
flowchart LR
    L[(Seu repositório local)] -- push --> GH[(GitHub)]
    L -- push --> GL[(GitLab)]
    L -- push --> BB[(Bitbucket)]
```

> [!tip] Vocabulário
> "Pull Request" (GitHub/Bitbucket) e "Merge Request" (GitLab) são o mesmo conceito: um pedido para integrar uma branch em outra, com revisão.

Próximo: [[Repositório local e remoto]]

---
⬅️ Voltar ao MOC: [[MOC 01 - Fundamentos]]
