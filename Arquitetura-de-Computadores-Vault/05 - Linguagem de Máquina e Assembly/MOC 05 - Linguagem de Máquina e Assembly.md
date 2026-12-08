---
titulo: "MOC 05 - Linguagem de Máquina e Assembly"
aliases:
  - "MOC 05"
  - "Linguagem de Máquina e Assembly"
  - "05 - MOC Linguagem de Máquina e Assembly"
tags:
  - "arquiteturadecomputadores"
  - "assembly"
  - "riscv"
tipo: "moc"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Home - Arquitetura de Computadores]]"
  - "[[MOC 04 - Arquitetura do Conjunto de Instruções]]"
  - "[[MOC 06 - Processador]]"
---

# MOC 05 - Linguagem de Máquina e Assembly

> [!info] Objetivo
> Programar em assembly **RISC-V** (RV32I + M), entender registradores, memória, desvios, funções, pilha e recursão, e comparar com x86 e ARM.

| Ordem | Nota | Ideia central |
|---|---|---|
| 1 | [[Registradores RISC-V e convenção ABI]] | Nomes e papéis dos 32 registradores |
| 2 | [[Instruções aritméticas e lógicas em RISC-V]] | `add`, `addi`, `and`, shifts, `mul` |
| 3 | [[Acesso à memória em RISC-V]] | `lw`, `sw`, `lb`, vetores |
| 4 | [[Desvios e laços em RISC-V]] | `if`, `while`, `for` |
| 5 | [[Chamadas de função em RISC-V]] | `jal`, `ret`, argumentos, salvamento |
| 6 | [[Pilha e quadro de pilha]] | Prólogo, epílogo, mapa de memória |
| 7 | [[Recursão em assembly]] | Fatorial passo a passo |
| 8 | [[Pseudoinstruções e chamadas de sistema]] | `li`, `la`, `mv`, `ecall` |
| 9 | [[Do assembly ao binário]] | Montador, ligador, carregador |
| 10 | [[Exemplos de programas em RISC-V]] | Soma, máximo, strlen, Fibonacci |
| 11 | [[Assembly RISC-V x86 e ARM lado a lado]] | Mesmo C, três ISAs |
| 12 | [[Ferramentas para praticar assembly]] | RARS, Venus, Ripes, GCC |

```mermaid
flowchart LR
    R[Registradores] --> A[Aritmética] --> M[Memória] --> D[Desvios]
    D --> F[Funções] --> P[Pilha] --> REC[Recursão]
    A --> PS[Pseudoinstruções] --> B[Binário] --> EX[Exemplos] --> CMP[x86/ARM] 
    EX --> T[Ferramentas]
```

↩ [[Home - Arquitetura de Computadores]] · ⬅ [[MOC 04 - Arquitetura do Conjunto de Instruções]] · ➡ [[MOC 06 - Processador]]
