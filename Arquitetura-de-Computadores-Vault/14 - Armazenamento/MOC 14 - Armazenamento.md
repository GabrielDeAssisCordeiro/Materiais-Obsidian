---
titulo: "MOC 14 - Armazenamento"
aliases:
  - "MOC 14"
  - "Armazenamento"
  - "14 - MOC Armazenamento"
tags:
  - "arquiteturadecomputadores"
  - "armazenamento"
tipo: "moc"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Home - Arquitetura de Computadores]]"
  - "[[MOC 13 - Entrada e Saída]]"
  - "[[MOC 15 - Multiprocessadores e Paralelismo]]"
---

# MOC 14 - Armazenamento

> [!info] Objetivo
> Compreender como dados persistentes são guardados e acessados: discos magnéticos, SSDs, interfaces, RAID, organização lógica e confiabilidade.

| Ordem | Nota | Ideia central |
|---|---|---|
| 1 | [[Visão geral de armazenamento]] | Camadas, tipos e comparação |
| 2 | [[HDD]] | Geometria, seek, rotação |
| 3 | [[SSD]] | NAND, FTL, GC, desgaste |
| 4 | [[Interfaces de armazenamento SATA SAS e NVMe]] | Protocolos e velocidades |
| 5 | [[RAID]] | Redundância e desempenho |
| 6 | [[Organização lógica e sistemas de arquivos]] | LBA, partições, inodes |
| 7 | [[Confiabilidade e disponibilidade]] | MTTF, ECC, URE |

```mermaid
flowchart LR
    V[Visão geral] --> H[HDD] & S[SSD]
    H --> I[Interfaces]
    S --> I
    H --> R[RAID]
    S --> R
    I --> F[Sistemas de arquivos]
    R --> C[Confiabilidade]
```

↩ [[Home - Arquitetura de Computadores]] · ⬅ [[MOC 13 - Entrada e Saída]] · ➡ [[MOC 15 - Multiprocessadores e Paralelismo]]
