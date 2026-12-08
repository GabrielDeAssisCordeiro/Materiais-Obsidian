---
titulo: "O que é uma ISA"
aliases:
  - "ISA"
  - "Instruction Set Architecture"
  - "Conjunto de instruções"
tags:
  - "arquiteturadecomputadores"
  - "isa"
  - "fundamentos"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Arquitetura vs Organização de Computadores]]"
  - "[[Classes de ISA]]"
  - "[[Níveis de abstração]]"
---

# O que é uma ISA

## Definição
A **ISA** (*Instruction Set Architecture*) é a interface entre software e hardware: define as **instruções**, **registradores**, **tipos de dados**, **modos de endereçamento**, **modelo de memória** e **tratamento de exceções/E/S** visíveis ao programador. É a parte "arquitetura" da distinção em [[Arquitetura vs Organização de Computadores]].

## Como funciona
Elementos de uma ISA:

| Elemento | Exemplo (RISC-V RV32I) |
|---|---|
| Registradores | 32 de 32 bits (`x0`–`x31`), `x0`=0 |
| Tipos de dados | byte, halfword, word |
| Instruções | aritméticas, lógicas, memória, desvio |
| Modos de endereçamento | base + deslocamento, imediato, PC-relativo |
| Formato | 32 bits fixos |
| Modelo de memória | endereçável por byte, little-endian |
| Exceções | `ecall`, `ebreak`, interrupções |

```mermaid
flowchart TB
    SW["Software (compilador, SO)"] --> ISA{{"ISA"}}
    ISA --> H1["Microarquitetura A"]
    ISA --> H2["Microarquitetura B"]
```

Princípios de projeto de uma boa ISA: poucos formatos regulares, operandos em registradores, imediatos curtos, compatibilidade futura e facilidade para o compilador.

> [!tip] Compatibilidade binária
> Programas compilados para uma ISA rodam em **qualquer** implementação dela (ex.: um binário x86-64 roda em Intel e AMD).

## Exemplo resolvido
**Mesma ISA, microarquiteturas diferentes.** Dois chips RISC-V RV32I executam `add x5,x6,x7` (`0x007302B3`). O chip A leva 5 ciclos (multiciclo); o chip B, 1 ciclo em pipeline. O resultado em `x5` é idêntico — só o tempo difere.

## Erros comuns
> [!warning] Cuidado
> - Confundir ISA com linguagem assembly: assembly é a **notação textual** da ISA.
> - Dizer que "ARM é um chip": ARM é uma ISA (e uma empresa); chips são implementações.

## Dicas de prova
> [!question] Como cai
> "O que faz parte da ISA?" → registradores visíveis, instruções, endereçamento. "O que **não** faz parte?" → tamanho da cache, profundidade do pipeline.

## Resumo
ISA = contrato visível ao software. Muitas implementações podem cumprir o mesmo contrato.

↩ [[MOC 04 - Arquitetura do Conjunto de Instruções]] · Próximo: [[Classes de ISA]]
