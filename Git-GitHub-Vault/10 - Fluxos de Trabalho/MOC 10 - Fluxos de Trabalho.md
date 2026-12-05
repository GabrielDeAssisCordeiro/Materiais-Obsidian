---
titulo: "MOC 10 - Fluxos de Trabalho"
aliases: []
tags:
  - "gitgithub"
  - "workflow"
tipo: "moc"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Home - Git e GitHub]]"
  - "[[MOC 09 - Pull Requests e Code Review]]"
  - "[[MOC 11 - Issues e Projects]]"
  - "[[Fluxo de colaboração no GitHub.canvas]]"
---
# MOC 10 - Fluxos de Trabalho

> [!abstract] Objetivo da pasta
> Entender os principais modelos de colaboração com Git e escolher (e documentar) o ideal para a sua equipe.

## Notas
| Nota | Conteúdo |
|---|---|
| [[Visão geral dos fluxos de trabalho]] | Comparação e o que definir |
| [[GitHub Flow]] | Branch curta + PR + merge |
| [[Git Flow]] | `develop`, `feature`, `release`, `hotfix` |
| [[Trunk-based development]] | Integração diária e feature flags |
| [[Forking workflow]] | Fork + PR para open source |
| [[Hotfixes e release branches]] | Estabilizar versões e corrigir produção |
| [[Escolhendo fluxo e estratégia de merge]] | Árvore de decisão |

## Mapa visual
Veja o ciclo completo no canvas [[Fluxo de colaboração no GitHub.canvas]].

## Comparativo rápido
| | GitHub Flow | Git Flow | Trunk-based | Forking |
|---|---|---|---|---|
| Complexidade | Baixa | Alta | Média | Média |
| Releases versionadas | Fácil com tags | Nativo | Via tags/branches | Mantenedor decide |
| Exige CI forte | Sim | Recomendado | **Essencial** | Recomendado |

## Checklist de conclusão
- [ ] Sei descrever as etapas do GitHub Flow
- [ ] Sei o que são `develop`, `release/*` e `hotfix/*`
- [ ] Entendo por que trunk-based exige feature flags e CI forte
- [ ] Contribuí a um projeto via fork
- [ ] Escrevi um acordo de fluxo para um projeto meu

> [!tip] Próxima pasta
> Planeje e acompanhe o trabalho: [[MOC 11 - Issues e Projects]].

---
⬅️ Voltar à [[Home - Git e GitHub]] · Anterior: [[MOC 09 - Pull Requests e Code Review]]
