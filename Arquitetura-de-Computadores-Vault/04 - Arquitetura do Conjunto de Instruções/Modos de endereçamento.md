---
titulo: "Modos de endereçamento"
aliases:
  - "Addressing modes"
  - "Endereço efetivo"
  - "Imediato"
  - "Base mais deslocamento"
tags:
  - "arquiteturadecomputadores"
  - "isa"
  - "calculo"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Classes de ISA]]"
  - "[[Acesso à memória em RISC-V]]"
  - "[[Arquitetura x86]]"
---

# Modos de endereçamento

## Definição
Regra pela qual a instrução especifica **onde está o operando**. O endereço calculado é o **endereço efetivo (EA)**.

## Como funciona

| Modo | Operando / EA | Exemplo RISC-V | Exemplo x86 |
|---|---|---|---|
| Imediato | valor na própria instrução | `addi x5,x6,10` | `add eax, 10` |
| Registrador | valor no registrador | `add x5,x6,x7` | `add eax, ebx` |
| Direto (absoluto) | EA = endereço na instrução | (via `lui`+`lw`) | `mov eax, [0x1000]` |
| Registrador indireto | EA = reg | `lw x5, 0(x6)` | `mov eax, [rbx]` |
| **Base + deslocamento** | EA = reg + constante | `lw x5, 8(x6)` | `mov eax, [rbp-8]` |
| Indexado com escala | EA = base + índice×escala + desl. | (instruções separadas) | `mov eax, [rdi+rsi*4+8]` |
| PC-relativo | EA = PC + deslocamento | `beq`, `jal`, `auipc` | `jmp rel32`, `[rip+disp]` |
| Pré/pós-incremento | EA = reg e atualiza reg | — | ARM: `ldr w0,[x1],#4` |

```mermaid
flowchart LR
    BASE[Registrador base] --> SOMA((+)) --> EA[Endereço efetivo] --> MEM[(Memória)]
    DESL[Deslocamento] --> SOMA
```

> [!info] RISC-V é minimalista
> Só tem **base + deslocamento** (12 bits) para dados e **PC-relativo** para desvios. Acesso a `A[i]` exige calcular o endereço em instruções explícitas.

## Exemplo resolvido
**Endereço efetivo x86:** `mov eax, [rdi+rsi*4+8]` com `rdi=0x1000`, `rsi=3`:

$$EA = 0x1000 + 3\times4 + 8 = 0x1000 + 12 + 8 = \text{0x1014}$$

**Mesmo acesso `A[3]` em RISC-V** (A em `a0`, `i=3` em `a1`):
```
slli t0, a1, 2      # t0 = i*4
add  t0, a0, t0     # t0 = &A[i]
lw   t1, 0(t0)      # t1 = A[i]
```
Se o índice for constante, basta `lw t1, 12(a0)` (base + deslocamento $=3\times4$).

## Erros comuns
> [!warning] Cuidado
> - Esquecer de multiplicar o índice pelo tamanho do elemento (4 para `int`).
> - Confundir **imediato** (valor) com **direto** (endereço onde está o valor).
> - Em RISC-V, o deslocamento do `lw` é em **bytes**, não em palavras.

## Dicas de prova
> [!question] Como cai
> "Qual o endereço efetivo?" com base, índice, escala e deslocamento dados.

## Resumo
Imediato, registrador, base+deslocamento e PC-relativo cobrem quase tudo; x86 e ARM oferecem modos mais ricos.

↩ [[MOC 04 - Arquitetura do Conjunto de Instruções]] · Próximo: [[CISC vs RISC]]
