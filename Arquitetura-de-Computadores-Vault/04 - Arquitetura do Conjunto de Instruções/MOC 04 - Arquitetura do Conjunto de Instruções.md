---
titulo: "MOC 04 - Arquitetura do Conjunto de Instruções"
aliases:
  - "MOC 04"
  - "Arquitetura do Conjunto de Instruções"
  - "04 - MOC Arquitetura do Conjunto de Instruções"
tags:
  - "arquiteturadecomputadores"
  - "isa"
tipo: "moc"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Home - Arquitetura de Computadores]]"
  - "[[MOC 03 - Lógica Digital]]"
  - "[[MOC 05 - Linguagem de Máquina e Assembly]]"
---

# MOC 04 - Arquitetura do Conjunto de Instruções

> [!info] Objetivo
> Entender o contrato entre software e hardware: quais instruções existem, como são codificadas e como acessam operandos. Linguagem principal: **RISC-V**, com comparações a **x86** e **ARM**.

| Ordem | Nota | Ideia central |
|---|---|---|
| 1 | [[O que é uma ISA]] | Contrato hardware/software |
| 2 | [[Classes de ISA]] | Pilha, acumulador, registrador-memória, load-store |
| 3 | [[Tamanho e codificação de instruções]] | Fixo × variável |
| 4 | [[Formatos de instrução RISC-V]] | R, I, S, B, U, J |
| 5 | [[Modos de endereçamento]] | Como achar o operando |
| 6 | [[CISC vs RISC]] | Filosofias de projeto |
| 7 | [[Arquitetura x86]] | ISA da Intel/AMD |
| 8 | [[Arquitetura ARM]] | ISA dominante em móveis |
| 9 | [[Arquitetura RISC-V]] | ISA aberta e modular |
| 10 | [[Comparação x86 ARM RISC-V]] | Quadro comparativo |

```mermaid
flowchart LR
    A[O que é ISA] --> B[Classes] --> C[Codificação] --> D[Formatos RISC-V]
    B --> E[Modos de endereçamento]
    A --> F[CISC vs RISC] --> G[x86] & H[ARM] & I[RISC-V] --> J[Comparação]
```

↩ [[Home - Arquitetura de Computadores]] · ⬅ [[MOC 03 - Lógica Digital]] · ➡ [[MOC 05 - Linguagem de Máquina e Assembly]]
