---
titulo: "Trunk-based development"
aliases:
  - "TBD"
  - "Desenvolvimento baseado em tronco"
tags:
  - "gitgithub"
  - "workflow"
  - "actions"
tipo: "conceito"
nivel: "avancado"
criado: "2026-11-18"
relacionados:
  - "[[GitHub Flow]]"
  - "[[Git Flow]]"
  - "[[MOC 12 - GitHub Actions]]"
  - "[[Visão geral dos fluxos de trabalho]]"
---
# Trunk-based development

> [!info] Ideia
> Todo mundo integra no **tronco** (`main`/*trunk*) **o tempo todo**. Em vez de branches de feature que vivem semanas, usam-se **branches muito curtas** (horas ou, no máximo, um ou dois dias) ou até commits diretos no tronco, apoiados por **testes automáticos fortes** e **feature flags**.

## Princípios
1. **Integração contínua de verdade:** integrar no mínimo uma vez por dia.
2. **Branches curtas:** pequenas, revisadas rápido, mescladas e apagadas.
3. **Tronco sempre verde:** quebrou? A prioridade número 1 é consertar.
4. **Mudanças pequenas e incrementais.**
5. **Código incompleto escondido** atrás de *feature flags*.
6. **Revisão ágil:** PRs pequenos, revisados em horas.

```mermaid
gitGraph
    commit id: "a"
    branch fix-1
    checkout fix-1
    commit id: "pequena mudança"
    checkout main
    merge fix-1 id: "PR 1h"
    branch feat-2
    checkout feat-2
    commit id: "outra mudança"
    checkout main
    merge feat-2 id: "PR 3h"
    commit id: "direto no tronco"
```

## Feature flags
Uma **flag** é um interruptor no código que ativa/desativa uma funcionalidade sem novo deploy.
```python
if flags.is_enabled("nova_busca", user):
    return busca_nova(termo)
return busca_antiga(termo)
```
Permite **mesclar código inacabado** com segurança, liberar para 5% dos usuários e desligar rápido em caso de problema.

> [!warning] Limpe as flags
> Flags esquecidas viram dívida técnica. Remova-as depois da liberação total.

## Releases no trunk-based
| Estratégia | Como |
|---|---|
| **A partir do tronco** | Cada commit verde pode ir à produção (entrega contínua) |
| **Release branches curtas** | Cria-se `release/1.4` a partir do tronco; **correções** entram no tronco e são *cherry-picked* para a release ([[MOC 14 - Git Avançado]]) |

## Pré-requisitos
| Requisito | Por quê |
|---|---|
| **CI rápido e confiável** | Feedback em minutos ([[MOC 12 - GitHub Actions]]) |
| **Boa cobertura de testes** | Segurança para integrar sem medo |
| **Feature flags** | Separar *deploy* de *release* |
| **Cultura de PRs pequenos** | Revisão ágil |
| **Observabilidade e rollback** | Corrigir rápido |

## Comparação com GitHub Flow
| | Trunk-based | GitHub Flow |
|---|---|---|
| Duração da branch | Horas até ~2 dias | Dias (mas curta) |
| Commit direto no tronco | Aceito em equipes pequenas/maduras | Não (sempre PR) |
| Feature flags | Essenciais | Opcionais |
| Exigência de CI | Muito alta | Alta |

## Prática com Git
```bash
$ git switch main && git pull --ff-only
$ git switch -c ajusta-validacao
$ git commit -am "Valida e-mail vazio"
$ git push -u origin ajusta-validacao
$ gh pr create --fill
# revisão rápida → squash merge → branch apagada
```

> [!tip] Comece aos poucos
> Reduza o tempo de vida das branches e o tamanho dos PRs. Isso já dá a maior parte do benefício.

Próximo: [[Forking workflow]]

---
⬅️ Voltar ao MOC: [[MOC 10 - Fluxos de Trabalho]]
