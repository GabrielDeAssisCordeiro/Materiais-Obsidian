---
titulo: "MOC 03 - Lógica Digital"
aliases:
  - "MOC 03"
  - "Lógica Digital"
  - "03 - MOC Lógica Digital"
tags:
  - "arquiteturadecomputadores"
  - "logica-digital"
tipo: "moc"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Home - Arquitetura de Computadores]]"
  - "[[MOC 02 - Representação de Dados]]"
  - "[[MOC 04 - Arquitetura do Conjunto de Instruções]]"
---

# MOC 03 - Lógica Digital

> [!info] Objetivo
> Construir, a partir de portas lógicas, os blocos que formam o processador: somadores, multiplexadores, registradores, máquinas de estados e a ULA.

| Ordem | Nota | Ideia central |
|---|---|---|
| 1 | [[Portas lógicas]] | AND, OR, NOT, NAND, NOR, XOR |
| 2 | [[Álgebra booleana]] | Leis, De Morgan, simplificação |
| 3 | [[Mapas de Karnaugh]] | Simplificação visual |
| 4 | [[Circuitos combinacionais e sequenciais]] | Sem memória × com memória |
| 5 | [[Multiplexadores e decodificadores]] | Seleção e decodificação |
| 6 | [[Meio somador e somador completo]] | Soma de 1 bit |
| 7 | [[Somador de n bits e carry-lookahead]] | Soma de palavras e atraso |
| 8 | [[Latches e flip-flops]] | Memória de 1 bit e temporização |
| 9 | [[Registradores e contadores]] | Armazenar e contar |
| 10 | [[Máquinas de estados finitos]] | Controle sequencial |
| 11 | [[Unidade Lógica e Aritmética - ULA]] | Operações e flags |

```mermaid
flowchart LR
    P[Portas] --> B[Álgebra booleana] --> K[Karnaugh] --> C[Combinacionais]
    C --> M[MUX/Decodificador]
    C --> S[Somadores] --> ULA
    P --> L[Latches/Flip-flops] --> R[Registradores] --> FSM
    M --> ULA
    R --> ULA
```

↩ [[Home - Arquitetura de Computadores]] · ⬅ [[MOC 02 - Representação de Dados]] · ➡ [[MOC 04 - Arquitetura do Conjunto de Instruções]]
