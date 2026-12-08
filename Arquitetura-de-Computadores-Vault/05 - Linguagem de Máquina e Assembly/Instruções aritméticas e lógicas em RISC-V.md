---
titulo: "Instruções aritméticas e lógicas em RISC-V"
aliases:
  - "sub"
  - "addi"
  - "and"
  - "or"
  - "sll"
  - "srl"
  - "sra"
  - "slt"
tags:
  - "arquiteturadecomputadores"
  - "assembly"
  - "riscv"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Operações bit a bit e deslocamentos]]"
  - "[[Formatos de instrução RISC-V]]"
  - "[[Unidade Lógica e Aritmética - ULA]]"
---

# Instruções aritméticas e lógicas em RISC-V

## Definição
Instruções que operam **somente em registradores** (e imediatos de 12 bits), no formato `op rd, rs1, rs2` ou `op rd, rs1, imm`.

## Como funciona

| Instrução | Efeito | Observação |
|---|---|---|
| `add rd, rs1, rs2` | $rd = rs1 + rs2$ | Sem exceção de overflow |
| `sub rd, rs1, rs2` | $rd = rs1 - rs2$ | |
| `addi rd, rs1, imm` | $rd = rs1 + imm$ | imm de 12 bits com sinal; não existe `subi` (use `addi` com negativo) |
| `and / or / xor` (`andi/ori/xori`) | bit a bit | |
| `sll / srl / sra` (`slli/srli/srai`) | deslocamento lógico esq., lógico dir., aritmético dir. | |
| `slt / sltu` (`slti/sltiu`) | $rd = (rs1 < rs2)\ ?\ 1:0$ | com e sem sinal |
| `lui rd, imm20` | $rd = imm20 \ll 12$ | constantes grandes |
| `mul, mulh, div, divu, rem` | extensão **M** | |

Exemplos de C → RISC-V:

| C | RISC-V |
|---|---|
| `f = g + h` | `add f, g, h` |
| `f = g - 7` | `addi f, g, -7` |
| `f = g * 8` | `slli f, g, 3` |
| `f = g / 4` (com sinal, ≥0) | `srai f, g, 2` |
| `f = g & 0xFF` | `andi f, g, 0xFF` |
| `f = ~g` | `xori f, g, -1` |
| `f = -g` | `sub f, zero, g` |

## Exemplo resolvido
**C:** `f = (g + h) - (i + j);` (`g,h,i,j` em `a0–a3`)
```
add t0, a0, a1
add t1, a2, a3
sub a4, t0, t1
```
Com $g=5,h=3,i=2,j=1$: $t0=8$, $t1=3$, $f=5$.

**Multiplicar por 10 sem `mul`:** $x\times10 = (x\ll3)+(x\ll1)$
```
slli t0, a0, 3     # 8x
slli t1, a0, 1     # 2x
add  a0, t0, t1    # 10x
```
Para $x=7$: $56+14=70$ ✓.

**`slt` para comparação:** `slt t0, a0, a1` com $a0=-1$, $a1=1$ → 1 (com sinal); `sltu` → 0 (pois $-1$ sem sinal é $4\,294\,967\,295$).

## Erros comuns
> [!warning] Cuidado
> - Procurar `subi`: não existe.
> - Imediato fora de $[-2048, 2047]$ em `addi`: use `lui`+`addi` (ou `li`).
> - Usar `srl` em número negativo quando se queria `sra`.
> - Esperar *trap* em overflow: `add` ignora o estouro.

## Dicas de prova
> [!question] Como cai
> Traduzir uma expressão C para assembly com o **menor número** de instruções e temporários.

## Resumo
Três operandos, só registradores/imediato de 12 bits; `slli` multiplica por $2^k$; `slt` compara; `lui` carrega os 20 bits altos.

↩ [[MOC 05 - Linguagem de Máquina e Assembly]] · Próximo: [[Acesso à memória em RISC-V]]
