---
titulo: "Arquitetura x86"
aliases:
  - "x86"
  - "x86-64"
  - "AMD64"
  - "IA-32"
  - "Intel 8086"
tags:
  - "arquiteturadecomputadores"
  - "isa"
  - "x86"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[CISC vs RISC]]"
  - "[[Comparação x86 ARM RISC-V]]"
  - "[[Modos de endereçamento]]"
  - "[[07 - Assembly Avançado (x86-x64)]]"
---

# Arquitetura x86

## Definição
Família de ISAs CISC iniciada pelo **Intel 8086 (1978)**, que evoluiu para 32 bits (**IA-32**, 80386, 1985) e para 64 bits (**x86-64 / AMD64**, introduzida pela AMD em 2003). Domina PCs e servidores.

## Como funciona
- **Registradores de uso geral (64 bits):** `RAX, RBX, RCX, RDX, RSI, RDI, RBP, RSP, R8–R15` (16). Subregistradores: `EAX` (32), `AX` (16), `AL/AH` (8).
- **Instruções de tamanho variável:** 1 a 15 bytes; prefixos, opcode, ModR/M, SIB, deslocamento e imediato.
- **Duas operandos, destrutivo:** `add eax, ebx` faz `eax ← eax + ebx`. Operandos podem estar na memória (registrador-memória).
- **Flags (RFLAGS):** ZF, SF, CF, OF…; desvios condicionais após `cmp`/`test`.
- **Sintaxes:** Intel (`mov eax, [rbx]`, destino primeiro) e AT&T (`movl (%rbx), %eax`, destino por último).
- **Extensões:** SSE, AVX, AVX-512 (SIMD), virtualização, criptografia.
- **Little-endian.**

```mermaid
flowchart LR
    X86["Instrução x86\n(1–15 bytes)"] --> DEC[Decodificador] --> UOPS["µops simples"] --> OOO["Núcleo fora de ordem"]
```

## Exemplo resolvido
Codificações:
- `add eax, 5` → `83 C0 05` (3 bytes).
- `mov eax, ebx` → `89 D8` (2 bytes).
- `ret` → `C3` (1 byte).

**C:** `x = a[i] + 5;` (x em `eax`, `a` em `rdi`, `i` em `rsi`)
```
mov eax, [rdi+rsi*4]    ; carrega a[i] (endereço indexado com escala)
add eax, 5
```
Duas instruções no x86; em RISC-V são quatro (`slli`, `add`, `lw`, `addi`).

## Erros comuns
> [!warning] Cuidado
> - Confundir a ordem dos operandos entre sintaxe Intel e AT&T.
> - Esquecer que escrever em `EAX` zera os 32 bits altos de `RAX`; escrever em `AX`/`AL` **não** zera.
> - Dizer que x86-64 é "puro CISC internamente": usa µops.

## Dicas de prova
> [!question] Como cai
> Características do x86: CISC, tamanho variável, 2 operandos, flags, operando em memória.

## Resumo
x86 = CISC, 16 GPRs de 64 bits, instruções 1–15 bytes, flags, SIMD; internamente RISC-like via µops.

## Veja também

- [[07 - Assembly Avançado (x86-x64)]]

↩ [[MOC 04 - Arquitetura do Conjunto de Instruções]] · Próximo: [[Arquitetura ARM]]
