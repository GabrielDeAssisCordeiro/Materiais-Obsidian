---
titulo: "MOC 12 - Memória Virtual"
aliases:
  - "MOC 12"
  - "12 - MOC Memória Virtual"
tags:
  - "arquiteturadecomputadores"
  - "memoria-virtual"
tipo: "moc"
nivel: "avancado"
criado: "2026-11-22"
relacionados:
  - "[[Home - Arquitetura de Computadores]]"
  - "[[MOC 11 - Memória Cache]]"
  - "[[MOC 13 - Entrada e Saída]]"
---

# MOC 12 - Memória Virtual

> [!info] Objetivo
> Entender como cada processo ganha um espaço de endereçamento próprio, como o hardware traduz endereços (MMU, tabelas de páginas, TLB) e o que ocorre em uma falta de página.

| Ordem | Nota | Ideia central |
|---|---|---|
| 1 | [[Conceito de memória virtual]] | Endereço virtual × físico, motivação |
| 2 | [[Paginação - Arquitetura de Computadores]] | Páginas, quadros, VPN e offset |
| 3 | [[Tabelas de páginas]] | PTE, multinível, RISC-V Sv32/Sv39 |
| 4 | [[TLB]] | Cache de traduções, EAT, VIPT |
| 5 | [[Falta de página e substituição de páginas]] | Page fault, FIFO/LRU/Clock, thrashing |
| 6 | [[Segmentação - Arquitetura de Computadores]] | Base + limite |
| 7 | [[Proteção e compartilhamento de memória]] | Bits de permissão, COW, ASLR |
| 8 | [[Exemplo de tradução de endereço completa]] | Passo a passo com TLB e 2 níveis |

```mermaid
flowchart LR
    C[Conceito] --> P[Paginação] --> T[Tabelas de páginas] --> TLB
    T --> F[Falta de página]
    C --> S[Segmentação]
    P --> PR[Proteção]
    TLB --> E[Exemplo completo]
    F --> E
```

↩ [[Home - Arquitetura de Computadores]] · ⬅ [[MOC 11 - Memória Cache]] · ➡ [[MOC 13 - Entrada e Saída]]
