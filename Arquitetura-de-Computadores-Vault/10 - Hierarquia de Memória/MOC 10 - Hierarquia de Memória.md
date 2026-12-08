---
titulo: "MOC 10 - Hierarquia de Memória"
aliases:
  - "MOC 10"
  - "10 - MOC Hierarquia de Memória"
tags:
  - "arquiteturadecomputadores"
  - "memoria"
tipo: "moc"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Home - Arquitetura de Computadores]]"
  - "[[MOC 09 - Paralelismo no Nível de Instrução]]"
  - "[[MOC 11 - Memória Cache]]"
  - "[[Hierarquia de Memória.canvas]]"
---

# MOC 10 - Hierarquia de Memória

> [!info] Objetivo
> Entender por que existe uma hierarquia de memórias, como a **localidade** a torna eficaz e como funcionam SRAM, DRAM, ROM e flash.

| Ordem | Nota | Ideia central |
|---|---|---|
| 1 | [[Hierarquia de memória]] | Pirâmide: velocidade × capacidade × custo |
| 2 | [[Princípio da localidade]] | Temporal e espacial |
| 3 | [[SRAM e DRAM]] | Células, refresh, organização |
| 4 | [[Evolução da DRAM e largura de banda]] | SDRAM, DDR, GDDR, HBM |
| 5 | [[ROM e memória flash]] | Memórias não voláteis |
| 6 | [[Organização de memória e interleaving]] | Bancos, decodificação, intercalação |

Mapa visual: [[Hierarquia de Memória.canvas]]

```mermaid
flowchart TB
    R["Registradores"] --> L1["Cache L1"] --> L2["Cache L2"] --> L3["Cache L3"] --> D["DRAM"] --> S["SSD"] --> H["HDD / nuvem"]
```

↩ [[Home - Arquitetura de Computadores]] · ⬅ [[MOC 09 - Paralelismo no Nível de Instrução]] · ➡ [[MOC 11 - Memória Cache]]
