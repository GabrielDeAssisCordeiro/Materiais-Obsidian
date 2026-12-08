---
titulo: "MOC 01 - Introdução e História"
aliases:
  - "MOC 01"
  - "Introdução e História"
  - "01 - MOC Introdução e História"
tags:
  - "arquiteturadecomputadores"
  - "introducao"
tipo: "moc"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Home - Arquitetura de Computadores]]"
  - "[[MOC 02 - Representação de Dados]]"
---

# MOC 01 - Introdução e História

> [!info] Objetivo da pasta
> Entender **de onde vem** o computador moderno, **como ele é organizado em alto nível** e **por que** as decisões de projeto (memória única, hierarquia, paralelismo) existem.

## Mapa de notas

| Ordem | Nota | Ideia central |
|---|---|---|
| 1 | [[Arquitetura vs Organização de Computadores]] | O que o programador vê × como o hardware implementa |
| 2 | [[Componentes básicos de um computador]] | CPU, memória, E/S e barramentos |
| 3 | [[Gerações de computadores]] | Válvulas → transistores → CIs → microprocessadores → multicore |
| 4 | [[Linha do tempo da computação]] | Marcos de 1642 a 2020 |
| 5 | [[Lei de Moore]] | Dobro de transistores em intervalos regulares |
| 6 | [[Fim da escala de Dennard]] | Por que o clock parou de subir |
| 7 | [[Arquitetura de von Neumann]] | Programa armazenado, memória única |
| 8 | [[Arquitetura Harvard]] | Memórias separadas de instruções e dados |
| 9 | [[von Neumann vs Harvard]] | Comparação e Harvard modificada |
| 10 | [[Gargalo de von Neumann]] | Limite de largura de banda CPU↔memória |
| 11 | [[Níveis de abstração]] | Da aplicação aos transistores |

## Fluxo de estudo

```mermaid
flowchart LR
    A[Arquitetura vs Organização] --> B[Componentes básicos]
    B --> C[Gerações]
    C --> D[Linha do tempo]
    D --> E[Lei de Moore]
    E --> F[Fim de Dennard]
    B --> G[von Neumann]
    G --> H[Harvard]
    H --> I[Comparação]
    G --> J[Gargalo]
    B --> K[Níveis de abstração]
```

## Navegação
- ↩ [[Home - Arquitetura de Computadores]]
- ➡ Próxima pasta: [[MOC 02 - Representação de Dados]]
