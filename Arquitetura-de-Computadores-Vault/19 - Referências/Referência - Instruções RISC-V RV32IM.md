---
titulo: "Referência - Instruções RISC-V RV32IM"
aliases:
  - "Referência - Instruções RISC-V RV32IM"
tags:
  - "arquiteturadecomputadores"
  - "referencia"
  - "riscv"
tipo: "referencia"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[MOC 04 - Arquitetura do Conjunto de Instruções]]"
  - "[[MOC 05 - Linguagem de Máquina e Assembly]]"
---

# Referência - Instruções RISC-V RV32IM

> [!tip] Uso
> Tabelas de consulta para os exercícios e projetos ([[Formatos de instrução RISC-V]], [[Projeto 09 - Mini emulador de CPU RISC-V em Python]]). Notação: `rd` destino; `rs1`,`rs2` fontes; `imm` imediato; `M[x]` memória.

## Formatos e opcodes

| Formato | Opcode (bits 6–0) | Instruções |
|---|---|---|
| R | `0110011` | `add sub sll slt sltu xor srl sra or and` + M |
| I (aritm.) | `0010011` | `addi slti sltiu xori ori andi slli srli srai` |
| I (load) | `0000011` | `lb lh lw lbu lhu` |
| S | `0100011` | `sb sh sw` |
| B | `1100011` | `beq bne blt bge bltu bgeu` |
| J | `1101111` | `jal` |
| I (jalr) | `1100111` | `jalr` |
| U | `0110111` / `0010111` | `lui` / `auipc` |
| Sistema | `1110011` | `ecall` (imm 0), `ebreak` (imm 1) |

## Aritméticas e lógicas (R)

| Instrução | `funct7` | `funct3` | Efeito |
|---|---|---|---|
| `add rd,rs1,rs2` | `0000000` | `000` | $rd=rs1+rs2$ |
| `sub` | `0100000` | `000` | $rd=rs1-rs2$ |
| `sll` | `0000000` | `001` | desloca à esquerda (por `rs2[4:0]`) |
| `slt` | `0000000` | `010` | $rd=(rs1<rs2)$ com sinal |
| `sltu` | `0000000` | `011` | idem, sem sinal |
| `xor` | `0000000` | `100` | XOR |
| `srl` | `0000000` | `101` | desloc. lógico à direita |
| `sra` | `0100000` | `101` | desloc. aritmético à direita |
| `or` | `0000000` | `110` | OR |
| `and` | `0000000` | `111` | AND |

## Extensão M (`funct7 = 0000001`)

| Instrução | `funct3` | Efeito |
|---|---|---|
| `mul` | `000` | 32 bits baixos de $rs1\times rs2$ |
| `mulh` | `001` | 32 bits altos (com sinal × com sinal) |
| `mulhsu` | `010` | altos (com sinal × sem sinal) |
| `mulhu` | `011` | altos (sem sinal) |
| `div` / `divu` | `100` / `101` | quociente com / sem sinal |
| `rem` / `remu` | `110` / `111` | resto com / sem sinal |

## Imediatos, loads, stores, desvios

| Instrução | `funct3` | Efeito |
|---|---|---|
| `addi rd,rs1,imm` | `000` | $rd=rs1+imm$ (imm de 12 bits com sinal: $-2048..2047$) |
| `slti` / `sltiu` | `010` / `011` | comparação com imediato |
| `xori` / `ori` / `andi` | `100` / `110` / `111` | lógicas com imediato |
| `slli` / `srli` / `srai` | `001` / `101` / `101` (`srai`: `funct7=0100000`) | deslocamento por constante (5 bits) |
| `lb` / `lh` / `lw` | `000` / `001` / `010` | $rd=\text{sext}(M[rs1+imm])$ |
| `lbu` / `lhu` | `100` / `101` | carrega com zeros |
| `sb` / `sh` / `sw` | `000` / `001` / `010` | $M[rs1+imm]=rs2$ |
| `beq` / `bne` | `000` / `001` | desvia se $=$ / $\ne$ |
| `blt` / `bge` | `100` / `101` | com sinal |
| `bltu` / `bgeu` | `110` / `111` | sem sinal |
| `jal rd,off` | — | $rd=PC+4$; $PC\mathrel{+}=off$ (±1 MiB) |
| `jalr rd,off(rs1)` | `000` | $rd=PC+4$; $PC=(rs1+off)\ \&\ \sim1$ |
| `lui rd,imm20` | — | $rd=imm20\ll12$ |
| `auipc rd,imm20` | — | $rd=PC+(imm20\ll12)$ |

Alcance dos desvios: $\pm4$ KiB (13 bits, múltiplo de 2). Acessos alinhados a 4 B em `lw/sw`.

## Pseudoinstruções

| Pseudo | Expansão |
|---|---|
| `nop` | `addi x0,x0,0` |
| `li rd,imm` | `addi rd,x0,imm` ou `lui`+`addi` |
| `la rd,sym` | `auipc`+`addi` |
| `mv rd,rs` | `addi rd,rs,0` |
| `not rd,rs` / `neg rd,rs` | `xori rd,rs,-1` / `sub rd,x0,rs` |
| `seqz` / `snez` | `sltiu rd,rs,1` / `sltu rd,x0,rs` |
| `beqz` / `bnez rs,L` | `beq/bne rs,x0,L` |
| `bgt a,b,L` / `ble a,b,L` | `blt b,a,L` / `bge b,a,L` |
| `j L` / `jr rs` / `ret` | `jal x0,L` / `jalr x0,0(rs)` / `jalr x0,0(ra)` |
| `call f` | `auipc ra,…` + `jalr ra,…` (ou `jal ra,f`) |

## Registradores (ABI)

| x | ABI | Papel | Preservado |
|---|---|---|---|
| 0 | `zero` | constante 0 | — |
| 1 | `ra` | retorno | não |
| 2 | `sp` | pilha | sim |
| 3, 4 | `gp`, `tp` | global, thread | — |
| 5–7, 28–31 | `t0`–`t6` | temporários | não |
| 8, 9, 18–27 | `s0`–`s11` | salvos | sim |
| 10–17 | `a0`–`a7` | argumentos/retorno | não |

## Codificações de exemplo (verificadas)

| Instrução | Hex |
|---|---|
| `add x5,x6,x7` | `0x007302B3` |
| `sub x5,x6,x7` | `0x407302B3` |
| `addi x5,x6,-1` | `0xFFF30293` |
| `lw x5,8(x6)` | `0x00832283` |
| `sw x5,12(x6)` | `0x00532623` |
| `beq x5,x6,16` | `0x00628863` |
| `jal x1,2048` | `0x001000EF` |
| `lui x5,0x12345` | `0x123452B7` |
| `ret` (`jalr x0,0(ra)`) | `0x00008067` |
| `nop` | `0x00000013` |

Convenção de chamada: argumentos em `a0`–`a7`, retorno em `a0`/`a1`, `sp` alinhado a 16 B; função não-folha salva `ra`. Ver [[Chamadas de função em RISC-V]].

`ecall` em simuladores: `a7=1` imprime inteiro, `4` string, `10` sai, `11` caractere ([[Pseudoinstruções e chamadas de sistema]]).

↩ [[MOC 19 - Referências - Arquitetura de Computadores]]
