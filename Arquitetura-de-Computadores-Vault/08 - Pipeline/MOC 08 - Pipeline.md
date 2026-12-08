---
titulo: "MOC 08 - Pipeline"
aliases:
  - "MOC 08"
  - "Pipeline"
  - "08 - MOC Pipeline"
tags:
  - "arquiteturadecomputadores"
  - "pipeline"
tipo: "moc"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Home - Arquitetura de Computadores]]"
  - "[[MOC 07 - Desempenho]]"
  - "[[MOC 09 - Paralelismo no Nível de Instrução]]"
---

# MOC 08 - Pipeline

> [!info] Objetivo
> Entender como sobrepor a execução de instruções aumenta a vazão, quais **hazards** atrapalham e como forwarding e predição de desvios os reduzem.

| Ordem | Nota | Ideia central |
|---|---|---|
| 1 | [[Conceito de pipeline]] | Sobreposição, speedup ideal |
| 2 | [[Pipeline de 5 estágios RISC-V]] | IF, ID, EX, MEM, WB e registradores de pipeline |
| 3 | [[Hazards estruturais]] | Conflito por recurso |
| 4 | [[Hazards de dados]] | RAW, load-use, escalonamento |
| 5 | [[Forwarding]] | Adiantamento de resultados |
| 6 | [[Hazards de controle]] | Desvios e penalidades |
| 7 | [[Predição de desvios]] | 1 bit, 2 bits, BTB |
| 8 | [[Desempenho do pipeline]] | CPI com stalls; pipelines profundos |
| 9 | [[Exemplo de rastreio de pipeline]] | Diagrama ciclo a ciclo completo |

```mermaid
flowchart LR
    C[Conceito] --> P5[5 estágios] --> H1[Estruturais] & H2[Dados] & H3[Controle]
    H2 --> F[Forwarding]
    H3 --> PD[Predição]
    F --> D[Desempenho]
    PD --> D --> E[Exemplo completo]
```

↩ [[Home - Arquitetura de Computadores]] · ⬅ [[MOC 07 - Desempenho]] · ➡ [[MOC 09 - Paralelismo no Nível de Instrução]]
