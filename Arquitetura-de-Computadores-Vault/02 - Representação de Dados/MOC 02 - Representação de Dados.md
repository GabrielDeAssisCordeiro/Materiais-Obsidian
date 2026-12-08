---
titulo: "MOC 02 - Representação de Dados"
aliases:
  - "MOC 02"
  - "Representação de Dados"
  - "02 - MOC Representação de Dados"
tags:
  - "arquiteturadecomputadores"
  - "representacao-de-dados"
tipo: "moc"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Home - Arquitetura de Computadores]]"
  - "[[MOC 01 - Introdução e História]]"
  - "[[MOC 03 - Lógica Digital]]"
---

# MOC 02 - Representação de Dados

> [!info] Objetivo
> Entender como números, textos e instruções são codificados em bits, e como o hardware interpreta esses bits.

| Ordem | Nota | Ideia central |
|---|---|---|
| 1 | [[Unidades de informação]] | bit, byte, KB × KiB |
| 2 | [[Sistemas de numeração]] | Bases 2, 8, 10, 16 |
| 3 | [[Conversão entre bases]] | Divisões sucessivas e agrupamento |
| 4 | [[Aritmética binária]] | Soma, subtração, multiplicação |
| 5 | [[Sinal e magnitude e complemento de um]] | Representações antigas com sinal |
| 6 | [[Complemento de dois]] | Padrão para inteiros com sinal |
| 7 | [[Extensão de sinal e overflow]] | Alargar e detectar estouro |
| 8 | [[Operações bit a bit e deslocamentos]] | AND, OR, XOR, shifts, máscaras |
| 9 | [[Ponto flutuante IEEE 754]] | Formato float/double |
| 10 | [[Arredondamento e casos especiais em ponto flutuante]] | NaN, infinito, denormais, erros |
| 11 | [[ASCII e Unicode]] | Texto, UTF-8 |
| 12 | [[Endianness]] | Ordem dos bytes |

```mermaid
flowchart LR
    U[Unidades] --> S[Numeração] --> C[Conversão] --> A[Aritmética binária]
    A --> CD[Complemento de dois] --> O[Overflow]
    CD --> F[IEEE 754]
    S --> T[ASCII/Unicode] --> E[Endianness]
```

↩ [[Home - Arquitetura de Computadores]] · ⬅ [[MOC 01 - Introdução e História]] · ➡ [[MOC 03 - Lógica Digital]]
