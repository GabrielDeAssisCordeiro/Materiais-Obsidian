---
titulo: "Formatos de instrução RISC-V"
aliases:
  - "Formato R"
  - "Formato I"
  - "Formato S"
  - "Formato B"
  - "Formato U"
  - "Formato J"
  - "Codificação RISC-V"
tags:
  - "arquiteturadecomputadores"
  - "isa"
  - "riscv"
  - "calculo"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Arquitetura RISC-V]]"
  - "[[Tamanho e codificação de instruções]]"
  - "[[Desvios e laços em RISC-V]]"
---

# Formatos de instrução RISC-V

## Definição
O RISC-V base usa instruções de **32 bits** em seis formatos. O opcode ocupa sempre os bits 6–0 e `rd`, `rs1`, `rs2` ficam sempre nas mesmas posições (**regularidade**), simplificando a decodificação.

## Como funciona

| Fmt | 31–25 | 24–20 | 19–15 | 14–12 | 11–7 | 6–0 | Uso |
|---|---|---|---|---|---|---|---|
| **R** | funct7 | rs2 | rs1 | funct3 | rd | opcode | aritmética reg-reg |
| **I** | imm[11:0] (31–20) | | rs1 | funct3 | rd | opcode | imediatos, `lw`, `jalr` |
| **S** | imm[11:5] | rs2 | rs1 | funct3 | imm[4:0] | opcode | `sw`, `sb` |
| **B** | imm[12\|10:5] | rs2 | rs1 | funct3 | imm[4:1\|11] | opcode | desvios condicionais |
| **U** | imm[31:12] (31–12) | | | | rd | opcode | `lui`, `auipc` |
| **J** | imm[20\|10:1\|11\|19:12] (31–12) | | | | rd | opcode | `jal` |

Principais opcodes: `0110011` (R), `0010011` (I-aritm.), `0000011` (load), `0100011` (store), `1100011` (branch), `1101111` (`jal`), `1100111` (`jalr`), `0110111` (`lui`), `0010111` (`auipc`), `1110011` (`ecall`).

- Imediato de I/S: 12 bits com sinal ($-2048$ a $+2047$).
- Desvio (B): deslocamento de 13 bits (bit 0 = 0), alcance $\pm4$ KiB em relação ao PC.
- `jal` (J): 21 bits, alcance $\pm1$ MiB.
- O bit de sinal do imediato fica **sempre no bit 31** (extensão de sinal rápida).

```mermaid
flowchart LR
    subgraph R["Tipo R (32 bits)"]
        f7["funct7 (7)"] --- rs2["rs2 (5)"] --- rs1["rs1 (5)"] --- f3["funct3 (3)"] --- rd["rd (5)"] --- op["opcode (7)"]
    end
```

## Exemplo resolvido
**Codificar `add x5, x6, x7`** (R): funct7=`0000000`, rs2=7=`00111`, rs1=6=`00110`, funct3=`000`, rd=5=`00101`, opcode=`0110011`.
`0000000 00111 00110 000 00101 0110011` = `0x007302B3`.
`sub x5,x6,x7` muda só funct7 para `0100000` → `0x407302B3`.

**Decodificar `0xFFF30293`:** opcode `0010011` (I-aritm.); rd=5; funct3=0 (`addi`); rs1=6; imm=`0xFFF` = $-1$ → `addi x5, x6, -1`.

**Loads e stores:**
- `lw x5, 8(x6)` (I) → `0x00832283`.
- `sw x5, 12(x6)` (S): imm=12 dividido em `imm[11:5]=0` e `imm[4:0]=01100` → `0x00532623`.

**Desvio e salto:** `beq x5, x6, 16` → `0x00628863`; `jal x1, 2048` → `0x001000EF`.

**Constante de 32 bits:** `0x12345678` = `lui x5, 0x12345` (`0x123452B7`) + `addi x5, x5, 0x678`. Quando os 12 bits baixos têm o bit 11 em 1 (ex.: `0x12345FFF`), o `addi` subtrai: `lui x5, 0x12346` + `addi x5, x5, -1`.

## Erros comuns
> [!warning] Cuidado
> - Esquecer que o imediato do `addi` tem sinal: `0xFFF` é −1, não 4095.
> - Montar `lui`+`addi` sem o ajuste quando o bit 11 da parte baixa é 1.
> - Contar o deslocamento do desvio em instruções: ele é em **bytes** (múltiplos de 2).

## Dicas de prova
> [!question] Como cai
> Codificar uma instrução em binário/hex e decodificar um valor hexadecimal em assembly.

## Resumo
6 formatos, opcode nos bits 6–0, `rd/rs1/rs2` em posições fixas, imediato de 12 bits com sinal e `lui` para os 20 bits altos.

↩ [[MOC 04 - Arquitetura do Conjunto de Instruções]] · Próximo: [[Modos de endereçamento]]
