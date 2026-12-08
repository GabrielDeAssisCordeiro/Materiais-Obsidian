---
titulo: "Sistemas de numeração"
aliases:
  - "Bases numéricas"
  - "Binário"
  - "Hexadecimal"
  - "Octal"
tags:
  - "arquiteturadecomputadores"
  - "representacao-de-dados"
  - "fundamentos"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Conversão entre bases]]"
  - "[[Aritmética binária]]"
  - "[[Unidades de informação]]"
---

# Sistemas de numeração

## Definição
Sistema **posicional** de base $b$: cada dígito $d_i$ vale $d_i \cdot b^{i}$, onde $i$ é a posição (0 à direita da vírgula).

$$N = \sum_{i=-m}^{n-1} d_i \, b^{i}$$

## Como funciona

| Base | Nome | Dígitos | Uso |
|---|---|---|---|
| 2 | Binário | 0–1 | Hardware |
| 8 | Octal | 0–7 | Permissões Unix |
| 10 | Decimal | 0–9 | Humanos |
| 16 | Hexadecimal | 0–9, A–F | Endereços, instruções |

Cada dígito hexadecimal = **4 bits** (um *nibble*); cada octal = 3 bits.

| Dec | Bin | Hex | Dec | Bin | Hex |
|---|---|---|---|---|---|
| 0 | 0000 | 0 | 8 | 1000 | 8 |
| 1 | 0001 | 1 | 9 | 1001 | 9 |
| 2 | 0010 | 2 | 10 | 1010 | A |
| 3 | 0011 | 3 | 11 | 1011 | B |
| 4 | 0100 | 4 | 12 | 1100 | C |
| 5 | 0101 | 5 | 13 | 1101 | D |
| 6 | 0110 | 6 | 14 | 1110 | E |
| 7 | 0111 | 7 | 15 | 1111 | F |

Notação: `0b1011`, `0o17`, `0xB6` (prefixos usados em Python, C e assembly).

## Exemplo resolvido
$1011\,0110_2$ em decimal:

$$1\cdot128+0\cdot64+1\cdot32+1\cdot16+0\cdot8+1\cdot4+1\cdot2+0\cdot1 = 128+32+16+4+2 = 182$$

Em hexadecimal: $1011\,0110 \to \text{B}\,6 = \text{0xB6}$ ($11\cdot16+6=182$ ✓).

## Erros comuns
> [!warning] Cuidado
> - Ler `0x10` como dez: é **16**.
> - Esquecer que a posição começa em 0 (o bit menos significativo vale $b^0$).

## Dicas de prova
> [!question] Como cai
> Decore as potências de 2 até $2^{10}$: 1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024.

## Resumo
Valor = soma de dígito × base$^{posição}$. Hex agrupa 4 bits; octal agrupa 3.

↩ [[MOC 02 - Representação de Dados]] · Próximo: [[Conversão entre bases]]
