---
titulo: "Pseudoinstruções e chamadas de sistema"
aliases:
  - "li"
  - "la"
  - "mv"
  - "nop"
  - "ecall"
  - "Pseudoinstruções"
  - "Syscall"
tags:
  - "arquiteturadecomputadores"
  - "assembly"
  - "riscv"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Formatos de instrução RISC-V]]"
  - "[[Do assembly ao binário]]"
  - "[[Ferramentas para praticar assembly]]"
  - "[[05 - Entrada-Saída e System Calls]]"
---

# Pseudoinstruções e chamadas de sistema

## Definição
- **Pseudoinstruções**: atalhos do montador que se expandem em instruções reais da ISA.
- **`ecall`**: instrução que transfere o controle ao ambiente/sistema operacional para um **serviço** (imprimir, ler, sair).

## Como funciona

| Pseudo | Expansão |
|---|---|
| `li rd, imm` (12 bits) | `addi rd, x0, imm` |
| `li rd, imm` (32 bits) | `lui rd, hi20` + `addi rd, rd, lo12` |
| `la rd, símbolo` | `auipc rd, hi` + `addi rd, rd, lo` |
| `mv rd, rs` | `addi rd, rs, 0` |
| `not rd, rs` | `xori rd, rs, -1` |
| `neg rd, rs` | `sub rd, x0, rs` |
| `nop` | `addi x0, x0, 0` (`0x00000013`) |
| `j label` | `jal x0, label` |
| `jr rs` / `ret` | `jalr x0, 0(rs)` / `jalr x0, 0(ra)` |
| `beqz rs, L` / `bnez rs, L` | `beq rs, x0, L` / `bne rs, x0, L` |
| `bgt a,b,L` / `ble a,b,L` | `blt b,a,L` / `bge b,a,L` |
| `seqz rd, rs` / `snez rd, rs` | `sltiu rd, rs, 1` / `sltu rd, x0, rs` |

**`ecall`** (simuladores RARS/Venus): código do serviço em `a7`, argumento em `a0`.

| `a7` | Serviço |
|---|---|
| 1 | Imprimir inteiro (`a0`) |
| 4 | Imprimir string (endereço em `a0`) |
| 5 | Ler inteiro (resultado em `a0`) — RARS |
| 10 | Encerrar programa |
| 11 | Imprimir caractere (`a0`) |

> [!info] Em sistemas reais
> No Linux RISC-V, `a7` guarda o número da *syscall* (ex.: `93` = `exit`, `64` = `write`). Os números diferem entre simuladores e SO.

## Exemplo resolvido
**Imprimir "Soma = 42"** (soma de 7 e 35):
```
.data
msg:  .asciz "Soma = "
.text
main:
    li   t0, 7
    li   t1, 35
    add  t2, t0, t1        # 42
    la   a0, msg
    li   a7, 4             # imprimir string
    ecall
    mv   a0, t2
    li   a7, 1             # imprimir inteiro
    ecall
    li   a7, 10            # sair
    ecall
```
**`li t0, 0x12345678`** → `lui t0, 0x12345` + `addi t0, t0, 0x678`. **`li t0, 0x12345FFF`** → `lui t0, 0x12346` + `addi t0, t0, -1` (compensa o bit 11).

## Erros comuns
> [!warning] Cuidado
> - Contar `li`/`la` como 1 instrução em estimativas de desempenho: podem virar 2.
> - Esquecer de carregar `a7` antes do `ecall`.
> - Assumir que os códigos de `ecall` são universais.

## Dicas de prova
> [!question] Como cai
> "Em quantas instruções reais `la` se expande?" → 2 (`auipc` + `addi`). "Qual a expansão de `mv`?" → `addi rd, rs, 0`.

## Resumo
Pseudoinstruções facilitam a escrita; o montador as expande. `ecall` + `a7` solicita serviços ao ambiente.

## Veja também

- [[05 - Entrada-Saída e System Calls]]

↩ [[MOC 05 - Linguagem de Máquina e Assembly]] · Próximo: [[Do assembly ao binário]]
