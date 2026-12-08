---
titulo: "Assembly RISC-V x86 e ARM lado a lado"
aliases:
  - "Comparação de assembly"
  - "RISC-V vs x86 vs ARM código"
tags:
  - "arquiteturadecomputadores"
  - "assembly"
  - "riscv"
  - "x86"
  - "arm"
  - "comparacao"
tipo: "comparacao"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Comparação x86 ARM RISC-V]]"
  - "[[Arquitetura x86]]"
  - "[[Arquitetura ARM]]"
  - "[[Modos de endereçamento]]"
---

# Assembly RISC-V x86 e ARM lado a lado

## Definição
Tradução do mesmo trecho de C para as três ISAs (RV64, x86-64 sintaxe Intel, AArch64). Sequências típicas de compiladores com otimização.

## Como funciona

**1. Soma:** `int soma(int a, int b){ return a + b; }`

| RISC-V | x86-64 | AArch64 |
|---|---|---|
| `add a0, a0, a1` | `lea eax, [rdi+rsi]` | `add w0, w0, w1` |
| `ret` | `ret` | `ret` |

**2. Acesso a vetor:** `int get(int *v, long i){ return v[i]; }`

| RISC-V | x86-64 | AArch64 |
|---|---|---|
| `slli a1, a1, 2` | `mov eax, [rdi+rsi*4]` | `ldr w0, [x0, x1, lsl #2]` |
| `add a0, a0, a1` | `ret` | `ret` |
| `lw a0, 0(a0)` | | |
| `ret` | | |

→ 4 × 4 B = 16 B (RISC-V); x86 e ARM usam **um** modo de endereçamento escalado.

**3. Desvio condicional:** `if (a == b) goto L;`

| RISC-V | x86-64 | AArch64 |
|---|---|---|
| `beq a0, a1, L` | `cmp edi, esi` / `je L` | `cmp w0, w1` / `b.eq L` |

**4. Constante:** `x = 100;`

| RISC-V | x86-64 | AArch64 |
|---|---|---|
| `li a0, 100` (`0x06400513`) | `mov eax, 100` (`B8 64 00 00 00`, 5 B) | `mov w0, #100` (`0x52800C80`) |

**5. Chamada e retorno:**

| | RISC-V | x86-64 | AArch64 |
|---|---|---|---|
| Chamar | `jal ra, f` | `call f` | `bl f` |
| Endereço de retorno | registrador `ra` | empilhado em `[rsp]` | registrador `x30` |
| Retornar | `ret` (`jalr x0,0(ra)`) | `ret` (desempilha) | `ret` (`br x30`) |

```mermaid
flowchart LR
    C["C: a[i] + 5"] --> R["RISC-V: slli, add, lw, addi"]
    C --> X["x86: mov eax,[rdi+rsi*4]; add eax,5"]
    C --> A["ARM: ldr w0,[x1,x2,lsl #2]; add w0,w0,#5"]
```

## Exemplo resolvido
Contagem de instruções para `x = a[i] + 5`:

| ISA | Instruções |
|---|---|
| RISC-V | 4 (`slli`, `add`, `lw`, `addi`) |
| x86-64 | 2 |
| AArch64 | 2 |

Menos instruções não implica menor tempo: o x86 pode decodificar em mais µops, e o RISC-V compensa com instruções de execução rápida. Compare com [[CISC vs RISC]].

## Erros comuns
> [!warning] Cuidado
> - Comparar só o número de instruções (ignora CPI e frequência).
> - Misturar sintaxe Intel e AT&T ao ler `objdump`.
> - Esquecer que `ret` no x86 usa a pilha, enquanto RISC-V/ARM usam um registrador.

## Dicas de prova
> [!question] Como cai
> Traduzir um trecho entre ISAs e comentar diferenças de modos de endereçamento e de flags.

## Resumo
Mesma lógica, três estilos: RISC-V explícito e regular; x86 compacto com modos ricos; ARM intermediário.

↩ [[MOC 05 - Linguagem de Máquina e Assembly]] · Próximo: [[Ferramentas para praticar assembly]]
