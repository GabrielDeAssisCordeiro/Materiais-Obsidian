---
titulo: "Acesso à memória em RISC-V"
aliases:
  - "lw"
  - "sw"
  - "lb"
  - "lbu"
  - "lh"
  - "sb"
  - "Vetores em assembly"
  - "Alinhamento"
tags:
  - "arquiteturadecomputadores"
  - "assembly"
  - "riscv"
  - "memoria"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Modos de endereçamento]]"
  - "[[Endianness]]"
  - "[[Extensão de sinal e overflow]]"
---

# Acesso à memória em RISC-V

## Definição
Apenas `load` (memória → registrador) e `store` (registrador → memória) acessam a memória (arquitetura **load-store**). Endereço efetivo $=\text{reg base} + \text{deslocamento}$ (12 bits com sinal, em **bytes**).

## Como funciona

| Instrução | Efeito |
|---|---|
| `lw rd, off(rs1)` | carrega palavra (32 bits) |
| `lh / lhu` | meia-palavra com / sem extensão de sinal |
| `lb / lbu` | byte com / sem extensão de sinal |
| `sw rs2, off(rs1)` | grava palavra |
| `sh / sb` | grava meia-palavra / byte |

- Acessos de `lw/sw` devem ser **alinhados** a 4 bytes (endereço múltiplo de 4), por padrão.
- Little-endian ([[Endianness]]).
- Vetor de `int`: `A[i]` está em $\text{base}(A) + 4i$.

```mermaid
flowchart LR
    BASE["s3 (base de A)"] --> ADD((+ 32)) --> MEM["A[8]"] --> T0[t0]
```

## Exemplo resolvido
**C:** `A[12] = h + A[8];` (`h` em `s2`, base de `A` em `s3`)

Deslocamentos: $8\times4=32$; $12\times4=48$.
```
lw  t0, 32(s3)     # t0 = A[8]
add t0, s2, t0     # t0 = h + A[8]
sw  t0, 48(s3)     # A[12] = t0
```
Codificações: `lw t0, 32(s3)` = `0x0209A283`; `sw t0, 48(s3)` = `0x0259A823`.

**Índice variável** `A[i]` (`i` em `s0`, `A` em `s3`):
```
slli t1, s0, 2     # i*4
add  t1, s3, t1    # &A[i]
lw   t0, 0(t1)     # A[i]
```

**Byte com e sem sinal:** byte em memória `0xF0`.
`lb` → `0xFFFFFFF0` ($-16$); `lbu` → `0x000000F0` ($240$).

## Erros comuns
> [!warning] Cuidado
> - Esquecer de multiplicar o índice por 4 (para `int`).
> - Usar `lb` em dados sem sinal (bytes ≥ 128 viram negativos).
> - Deslocamento fora de $[-2048,2047]$: calcule o endereço com `lui`/`add`.
> - Acesso desalinhado em `lw`/`sw` (pode gerar exceção ou ser lento).

## Dicas de prova
> [!question] Como cai
> Traduzir `A[i] = ...` em assembly e dizer o endereço acessado.

## Resumo
Só `load/store` tocam a memória; endereço = base + deslocamento em bytes; índice de `int` precisa de `slli 2`.

↩ [[MOC 05 - Linguagem de Máquina e Assembly]] · Próximo: [[Desvios e laços em RISC-V]]
