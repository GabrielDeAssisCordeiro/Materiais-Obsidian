---
titulo: "MOC 15 - Multiprocessadores e Paralelismo"
aliases:
  - "MOC 15"
  - "Multiprocessadores e Paralelismo"
  - "15 - MOC Multiprocessadores e Paralelismo"
tags:
  - "arquiteturadecomputadores"
  - "paralelismo"
tipo: "moc"
nivel: "avancado"
criado: "2026-11-22"
relacionados:
  - "[[Home - Arquitetura de Computadores]]"
  - "[[MOC 14 - Armazenamento]]"
  - "[[MOC 16 - Arquiteturas Modernas]]"
---

# MOC 15 - Multiprocessadores e Paralelismo

> [!info] Objetivo
> Compreender o paralelismo de **threads** e de **dados**: multicore, memória compartilhada × distribuída, coerência, consistência, sincronização, SIMD, GPUs e como medir o ganho.

| Ordem | Nota | Ideia central |
|---|---|---|
| 1 | [[Taxonomia de Flynn]] | SISD, SIMD, MISD, MIMD |
| 2 | [[Multicore, SMP e NUMA]] | Organização de múltiplos núcleos |
| 3 | [[Memória compartilhada e troca de mensagens]] | Dois modelos de programação |
| 4 | [[Consistência de memória]] | Ordem dos acessos entre threads |
| 5 | [[Sincronização e operações atômicas]] | Locks, `amoswap`, LR/SC |
| 6 | [[SIMD e processamento vetorial]] | Paralelismo de dados |
| 7 | [[GPUs]] | SIMT e milhares de threads |
| 8 | [[Desempenho paralelo e modelo Roofline]] | Eficiência e limites |

Coerência de cache (MESI): ver [[Coerência de cache]].

```mermaid
flowchart LR
    F[Flynn] --> M[Multicore/NUMA] --> C["Coerência (11)"] --> CO[Consistência] --> S[Sincronização]
    F --> SI[SIMD] --> G[GPUs]
    M --> MP[Memória × mensagens]
    S --> D[Desempenho paralelo]
    G --> D
```

↩ [[Home - Arquitetura de Computadores]] · ⬅ [[MOC 14 - Armazenamento]] · ➡ [[MOC 16 - Arquiteturas Modernas]]
