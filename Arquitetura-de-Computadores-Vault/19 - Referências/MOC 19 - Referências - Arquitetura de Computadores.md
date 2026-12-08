---
titulo: "MOC 19 - Referências - Arquitetura de Computadores"
aliases: []
tags:
  - "arquiteturadecomputadores"
  - "referencia"
tipo: "moc"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Home - Arquitetura de Computadores]]"
  - "[[MOC 18 - Exercícios - Arquitetura de Computadores]]"
  - "[[MOC - Templates]]"
---

# MOC 19 - Referências - Arquitetura de Computadores

> [!info] Objetivo da pasta
> Material de **consulta rápida**: cheatsheets de fórmulas, tabelas de conversão, referência de instruções, bibliografia e ferramentas.

| Nota | Conteúdo |
|---|---|
| [[Cheat Sheet - Representação de dados e lógica]] | Fórmulas de bases, complemento de dois, IEEE 754, portas, somadores, flip-flops |
| [[Cheat Sheet - Desempenho, memória e armazenamento]] | Fórmulas de CPI, Amdahl, AMAT, cache, TLB, PCIe, HDD/SSD, RAID |
| [[Cheat Sheet - Pipeline, ILP e paralelismo]] | Hazards, forwarding, OoO, renomeação, MESI, consistência, Roofline |
| [[Tabela - Conversões e potências de 2]] | Hex/bin/oct, potências de 2, KiB × KB, endereços, tempo × ciclos, ASCII |
| [[Referência - Instruções RISC-V RV32IM]] | Opcodes, funct3/funct7, pseudoinstruções, registradores ABI, codificações |
| [[Referência - Comparação de assembly x86 ARM RISC-V]] | Equivalências de instruções, registradores, convenções de chamada |
| [[Tabela - Latências e ordens de grandeza]] | Latências, bandas, energia por operação, capacidades |
| [[Bibliografia e leituras]] | Livros, artigos clássicos, manuais, cursos |
| [[Links e ferramentas]] | Simuladores, benchmarks, ferramentas de linha de comando |

```mermaid
flowchart LR
    T[Teoria: pastas 01-16] --> C[Cheatsheets]
    C --> E["Exercícios (18)"]
    C --> P["Projetos (17)"]
    R[Referências e tabelas] --> P
    B[Bibliografia e links] --> T
```

> [!tip] Como usar
> Durante exercícios e provas, abra os **cheatsheets**; durante os projetos, as **referências** (RISC-V, comparação com x86/ARM) e as **tabelas**. Para aprofundar, use a **bibliografia**.

Vocabulário: [[Glossário]] · Modelos de nota: [[MOC - Templates]]

↩ [[Home - Arquitetura de Computadores]] · ⬅ [[MOC 18 - Exercícios - Arquitetura de Computadores]] · ➡ [[MOC - Templates]]
