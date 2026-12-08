---
titulo: "MOC 11 - Memória Cache"
aliases:
  - "MOC 11"
  - "Memória Cache"
  - "11 - MOC Memória Cache"
tags:
  - "arquiteturadecomputadores"
  - "cache"
  - "memoria"
tipo: "moc"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Home - Arquitetura de Computadores]]"
  - "[[MOC 10 - Hierarquia de Memória]]"
  - "[[MOC 12 - Memória Virtual]]"
---

# MOC 11 - Memória Cache

> [!info] Objetivo
> Dominar a anatomia da cache (tag, índice, offset), os três mapeamentos, políticas de substituição e escrita, cálculo de AMAT e coerência.

| Ordem | Nota | Ideia central |
|---|---|---|
| 1 | [[Conceitos básicos de cache]] | Bloco, acerto, falta, penalidade |
| 2 | [[Cache de mapeamento direto]] | 1 posição possível por bloco |
| 3 | [[Cache totalmente associativa]] | Qualquer posição |
| 4 | [[Cache associativa por conjunto]] | N vias — o compromisso |
| 5 | [[Tipos de faltas de cache]] | Os 3 Cs |
| 6 | [[Políticas de substituição]] | LRU, FIFO, aleatória |
| 7 | [[Políticas de escrita]] | Write-through × write-back |
| 8 | [[AMAT e caches multinível]] | Tempo médio de acesso e L1/L2/L3 |
| 9 | [[Coerência de cache]] | Snooping, MESI |
| 10 | [[Otimizações de cache]] | Bloco, prefetch, blocking |
| 11 | [[Exemplo de simulação de cache]] | Traço de acessos passo a passo |

```mermaid
flowchart LR
    B[Conceitos] --> D[Direto] --> A[Associativas] --> C[3 Cs] --> S[Substituição] --> E[Escrita]
    E --> M[AMAT] --> CO[Coerência] --> O[Otimizações] --> X[Simulação]
```

↩ [[Home - Arquitetura de Computadores]] · ⬅ [[MOC 10 - Hierarquia de Memória]] · ➡ [[MOC 12 - Memória Virtual]]
