---
titulo: "Unidades de informação"
aliases:
  - "bit"
  - "byte"
  - "KiB"
  - "MiB"
  - "GiB"
  - "palavra"
tags:
  - "arquiteturadecomputadores"
  - "representacao-de-dados"
  - "fundamentos"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Sistemas de numeração]]"
  - "[[Endianness]]"
  - "[[Componentes básicos de um computador]]"
---

# Unidades de informação

## Definição
- **Bit**: menor unidade; 0 ou 1.
- **Byte**: 8 bits; menor unidade endereçável na maioria das arquiteturas.
- **Palavra (word)**: tamanho natural de dados da arquitetura (RISC-V RV32: 32 bits; RV64: 64 bits). Em RISC-V: *halfword* = 16, *word* = 32, *doubleword* = 64 bits.

## Como funciona
Com $n$ bits representam-se $2^n$ valores distintos.

| Prefixo decimal (SI) | Valor | Prefixo binário (IEC) | Valor |
|---|---|---|---|
| kB | $10^3$ | KiB | $2^{10}=1\,024$ |
| MB | $10^6$ | MiB | $2^{20}$ |
| GB | $10^9$ | GiB | $2^{30}$ |
| TB | $10^{12}$ | TiB | $2^{40}$ |

> [!tip] Endereços
> Um barramento de $n$ bits de endereço acessa $2^n$ bytes (se cada endereço guarda 1 byte).

## Exemplo resolvido
Disco de $512$ GB (decimal) visto pelo sistema em GiB:

$$\frac{512\times 10^{9}}{2^{30}} = \frac{512\times 10^{9}}{1\,073\,741\,824} \approx 476{,}84 \text{ GiB}$$

Espaço de endereçamento de 32 bits: $2^{32}$ B $=2^{2}\cdot 2^{30}$ B $=4$ GiB.

## Erros comuns
> [!warning] Cuidado
> - Confundir **b** (bit) e **B** (byte): 100 Mb/s ≈ 12,5 MB/s.
> - Misturar GB e GiB: a diferença chega a $\approx 7{,}4\%$ em giga.

## Dicas de prova
> [!question] Como cai
> "Quantos bits de endereço para 64 KiB?" → $64\text{ KiB}=2^{16}$ B → 16 bits.

## Resumo
8 bits = 1 byte; $n$ bits → $2^n$ combinações; use KiB/MiB/GiB para potências de 2.

↩ [[MOC 02 - Representação de Dados]] · Próximo: [[Sistemas de numeração]]
