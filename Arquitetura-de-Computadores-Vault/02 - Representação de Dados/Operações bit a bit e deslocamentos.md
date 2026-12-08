---
titulo: "Operações bit a bit e deslocamentos"
aliases:
  - "Bitwise"
  - "Shifts"
  - "Máscaras de bits"
tags:
  - "arquiteturadecomputadores"
  - "representacao-de-dados"
  - "calculo"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Complemento de dois]]"
  - "[[Portas lógicas]]"
  - "[[Unidade Lógica e Aritmética - ULA]]"
---

# Operações bit a bit e deslocamentos

## Definição
Operações aplicadas a cada bit independentemente (AND, OR, XOR, NOT) e deslocamentos que movem os bits da palavra.

## Como funciona

| Operação | C | RISC-V | Uso típico |
|---|---|---|---|
| AND | `a & b` | `and` | Máscara, zerar bits |
| OR | `a \| b` | `or` | Ligar bits |
| XOR | `a ^ b` | `xor` | Inverter bits, comparar |
| NOT | `~a` | `xori rd, rs, -1` | Inverter tudo |
| Desloc. lógico esq. | `a << k` | `sll` | $\times 2^k$ |
| Desloc. lógico dir. | `a >> k` (sem sinal) | `srl` | $\div 2^k$ sem sinal |
| Desloc. aritmético dir. | `a >> k` (com sinal, na prática) | `sra` | $\div 2^k$ com sinal (arredonda p/ $-\infty$) |

> [!tip] Padrões úteis
> - Extrair bits: `(x >> p) & mascara`.
> - Ligar bit $k$: `x | (1 << k)`; desligar: `x & ~(1 << k)`; alternar: `x ^ (1 << k)`.
> - $x \,\&\, (x-1)$ zera o bit 1 menos significativo.

## Exemplo resolvido
$x = \text{0xB6} = 1011\,0110$.
- Nibble alto: `(x >> 4) & 0xF` = `1011` = `0xB`.
- Nibble baixo: `x & 0x0F` = `0110` = `0x6`.
- `x << 1` (8 bits) $= 0110\,1100$ (bit 1 perdido).
- Aritmético: $-8 = 1111\,1000$; `>> 1` → $1111\,1100 = -4$ ✓. Lógico: $1111\,1000 \to 0111\,1100 = 124$.

Multiplicar por 10 sem `mul`: $x\cdot10 = (x \ll 3) + (x \ll 1)$ — para $x=7$: $56+14=70$ ✓.

## Erros comuns
> [!warning] Cuidado
> - Usar `&&` em vez de `&` (lógico × bit a bit).
> - Deslocamento lógico em número negativo: destrói o sinal.
> - Dividir por shift um número negativo ímpar: $-7 \gg 1 = -4$ (e não $-3$).

## Dicas de prova
> [!question] Como cai
> "Que operação zera os 4 bits altos de um byte?" → `& 0x0F`.

## Resumo
AND mascara, OR liga, XOR inverte; shift esq. = $\times 2^k$; shift dir. aritmético preserva o sinal.

↩ [[MOC 02 - Representação de Dados]] · Próximo: [[Ponto flutuante IEEE 754]]
