---
titulo: "MOC 04 - Branches e Merge"
aliases: []
tags:
  - "gitgithub"
  - "branches"
  - "merge"
tipo: "moc"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[Home - Git e GitHub]]"
  - "[[MOC 03 - Fluxo Básico]]"
  - "[[MOC 05 - Rebase e Histórico]]"
---
# MOC 04 - Branches e Merge

> [!abstract] Objetivo da pasta
> Trabalhar em linhas paralelas de desenvolvimento e depois integrá-las, inclusive resolvendo conflitos.

## Notas
| Nota | Conteúdo |
|---|---|
| [[git branch]] | Listar, criar, renomear e apagar branches |
| [[git switch]] | Trocar de branch (e criar com `-c`) |
| [[git checkout - legado]] | Tradução dos usos antigos para switch/restore |
| [[HEAD e detached HEAD]] | Onde você está no histórico e como não perder commits |
| [[git merge]] | Integrar branches |
| [[Fast-forward vs merge commit]] | Os dois resultados possíveis de um merge |
| [[Resolvendo conflitos de merge]] | Passo a passo para conflitos |

## Visão geral
```mermaid
flowchart LR
    A[Criar branch<br/>git switch -c] --> B[Commitar<br/>na branch]
    B --> C[Voltar à main<br/>git switch main]
    C --> D[git merge]
    D --> E{Conflito?}
    E -- Não --> F[Pronto]
    E -- Sim --> G[Resolver<br/>add + commit]
    G --> F
```

## Cola rápida
```bash
git switch -c feature/x      # cria e entra
git switch main              # volta
git merge feature/x          # integra
git merge --abort            # desiste (se conflito)
git branch -d feature/x      # apaga branch integrada
git log --oneline --graph --all
```

## Checklist de conclusão
- [ ] Criei e apaguei branches sem medo
- [ ] Sei dizer se um merge será fast-forward ou terá commit de merge
- [ ] Resolvi um conflito de ponta a ponta
- [ ] Sei o que fazer em HEAD destacado

> [!tip] Próxima pasta
> Para um histórico mais limpo, veja [[MOC 05 - Rebase e Histórico]]. Para compartilhar branches, [[MOC 07 - Repositórios Remotos]].

---
⬅️ Voltar à [[Home - Git e GitHub]] · Anterior: [[MOC 03 - Fluxo Básico]]
