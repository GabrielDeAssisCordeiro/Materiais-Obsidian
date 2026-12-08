---
titulo: "MOC 07 - Desempenho"
aliases:
  - "MOC 07"
  - "07 - MOC Desempenho"
tags:
  - "arquiteturadecomputadores"
  - "desempenho"
tipo: "moc"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Home - Arquitetura de Computadores]]"
  - "[[MOC 06 - Processador]]"
  - "[[MOC 08 - Pipeline]]"
---

# MOC 07 - Desempenho

> [!info] Objetivo
> Medir, comparar e prever desempenho com as equações certas — e saber as armadilhas das métricas populares.

| Ordem | Nota | Ideia central |
|---|---|---|
| 1 | [[Métricas de desempenho]] | Tempo, latência, throughput, speedup |
| 2 | [[Equação de desempenho da CPU]] | $T = IC \times CPI \times T_{clk}$ |
| 3 | [[CPI e IPC]] | CPI médio ponderado |
| 4 | [[MIPS e FLOPS]] | Métricas de taxa e suas armadilhas |
| 5 | [[Lei de Amdahl]] | Limite do speedup (e Gustafson) |
| 6 | [[Benchmarks]] | SPEC, média geométrica |
| 7 | [[Clock, potência e energia]] | $P = \alpha C V^2 f$, DVFS, energia |

```mermaid
flowchart LR
    M[Métricas] --> E["T = IC × CPI × Tclk"] --> C[CPI/IPC] --> MF[MIPS/FLOPS]
    E --> A[Amdahl] --> B[Benchmarks]
    E --> P[Potência e energia]
```

↩ [[Home - Arquitetura de Computadores]] · ⬅ [[MOC 06 - Processador]] · ➡ [[MOC 08 - Pipeline]]
