---
titulo: "Referência - Comparação de assembly x86 ARM RISC-V"
aliases:
  - "Referência - Comparação de assembly x86 ARM RISC-V"
tags:
  - "arquiteturadecomputadores"
  - "referencia"
  - "x86"
  - "arm"
  - "riscv"
tipo: "referencia"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Comparação x86 ARM RISC-V]]"
  - "[[Arquitetura x86]]"
  - "[[Arquitetura ARM]]"
  - "[[Arquitetura RISC-V]]"
---

# Referência - Comparação de assembly x86 ARM RISC-V

> [!tip] Uso
> Tradução rápida entre as três ISAs ([[Assembly RISC-V x86 e ARM lado a lado]], [[Comparação x86 ARM RISC-V]]). x86-64 em sintaxe **Intel** (destino primeiro); ARM = **AArch64**; RISC-V = RV64/RV32.

## Operações comuns

| Operação | RISC-V | x86-64 | AArch64 |
|---|---|---|---|
| Soma | `add rd,rs1,rs2` | `add dst,src` (dst += src) · `lea` | `add xd,xn,xm` |
| Soma imediata | `addi rd,rs,imm` | `add dst,imm` | `add xd,xn,#imm` |
| Mover | `mv rd,rs` | `mov dst,src` | `mov xd,xn` |
| Constante | `li rd,100` | `mov eax,100` | `mov w0,#100` |
| Carregar | `lw rd,off(rs)` | `mov eax,[rbx+off]` | `ldr w0,[x1,#off]` |
| Gravar | `sw rs,off(rd)` | `mov [rbx+off],eax` | `str w0,[x1,#off]` |
| Vetor `a[i]` | `slli`,`add`,`lw` | `mov eax,[rdi+rsi*4]` | `ldr w0,[x0,x1,lsl #2]` |
| Multiplicar | `mul` | `imul eax,ebx` | `mul xd,xn,xm` |
| Deslocar esq. | `slli rd,rs,3` | `shl eax,3` | `lsl w0,w1,#3` |
| AND / OR / XOR | `and/or/xor` | `and/or/xor` | `and/orr/eor` |
| Comparar e desviar (=) | `beq a,b,L` | `cmp a,b` · `je L` | `cmp a,b` · `b.eq L` (ou `cbz`) |
| Menor (com sinal) | `blt` | `jl` | `b.lt` |
| Menor (sem sinal) | `bltu` | `jb` | `b.lo` |
| Saltar | `j L` | `jmp L` | `b L` |
| Chamar | `jal ra,f` | `call f` | `bl f` |
| Retornar | `ret` | `ret` | `ret` |
| Empilhar | `addi sp,sp,-16` + `sw` | `push rax` | `str x0,[sp,#-16]!` |
| Chamada de sistema | `ecall` | `syscall` | `svc #0` |
| Nada | `nop` | `nop` | `nop` |

## Registradores e convenções de chamada

| | RISC-V | x86-64 (System V) | AArch64 |
|---|---|---|---|
| Registradores de uso geral | 32 (`x0`=0) | 16 (`rax`…`r15`) | 31 + `sp` + `xzr` |
| Argumentos | `a0`–`a7` | `rdi,rsi,rdx,rcx,r8,r9` | `x0`–`x7` |
| Retorno | `a0`,`a1` | `rax`,`rdx` | `x0`,`x1` |
| Salvos pela função chamada | `s0`–`s11`,`sp` | `rbx,rbp,r12–r15` | `x19`–`x28`,`x29`(FP) |
| Endereço de retorno | `ra` (reg.) | pilha (`call` empilha) | `x30`=LR (reg.) |
| Flags | não há | `EFLAGS`: ZF,SF,CF,OF | `NZCV` |
| Tamanho da instrução | 4 B (2 com C) | 1–15 B | 4 B |
| Endianness | little | little | normalmente little |

## Modos de endereçamento

| Modo | RISC-V | x86-64 | AArch64 |
|---|---|---|---|
| Base+deslocamento | `off(rs)` | `[base+disp]` | `[xn,#off]` |
| Indexado com escala | (instruções) | `[base+idx*s+disp]` | `[xn,xm,lsl #k]` |
| Pós/pré-incremento | — | — | `[xn],#n` / `[xn,#n]!` |
| PC-relativo | `auipc`, desvios | `[rip+disp]` | `adr`, `adrp`, `b` |

## Dicas de leitura de `objdump`
- Sintaxe **AT&T** do x86 inverte a ordem (`mov %eax,%ebx` = `mov ebx,eax`).
- No x86, escrever em `eax` zera os 32 bits altos de `rax`; em ARM, escrever em `wN` zera os altos de `xN`.
- RISC-V e ARM: `ret` usa um registrador; x86: desempilha o endereço.

↩ [[MOC 19 - Referências - Arquitetura de Computadores]]
