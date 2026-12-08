---
titulo: "Arquitetura RISC-V"
aliases:
  - "RISC-V"
  - "RV32I"
  - "RV64I"
  - "Extensões RISC-V"
tags:
  - "arquiteturadecomputadores"
  - "isa"
  - "riscv"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Formatos de instrução RISC-V]]"
  - "[[CISC vs RISC]]"
  - "[[Registradores RISC-V e convenção ABI]]"
---

# Arquitetura RISC-V

## Definição
ISA RISC **aberta**, criada em 2010 na UC Berkeley (Asanović, Patterson e colaboradores). Sem royalties; a especificação é mantida pela **RISC-V International**. É modular: um núcleo base mínimo mais extensões opcionais.

## Como funciona
**Bases:** RV32I, RV64I (e RV128I); RV32E com 16 registradores para microcontroladores.

| Extensão | Conteúdo |
|---|---|
| **I** | Inteiros base (~40 instruções) |
| **M** | Multiplicação e divisão (`mul`, `div`, `rem`) |
| **A** | Atômicas (`lr/sc`, `amoadd`) |
| **F / D** | Ponto flutuante simples / dupla |
| **C** | Instruções comprimidas de 16 bits |
| **V** | Vetorial |
| **G** | Atalho para IMAFD (+ Zicsr, Zifencei) |

Características:
- 32 registradores `x0–x31`; `x0` é sempre 0; PC separado.
- Instruções de 32 bits, 6 formatos regulares ([[Formatos de instrução RISC-V]]).
- **Sem flags**: desvios comparam registradores (`beq`, `blt`…).
- Little-endian; modos de endereçamento mínimos.
- Três níveis de privilégio principais: M (máquina), S (supervisor), U (usuário).

> [!tip] Quatro princípios de projeto (Patterson & Hennessy)
> 1. Simplicidade favorece regularidade.
> 2. Menor é mais rápido.
> 3. Um bom projeto exige bons compromissos.
> 4. Torne o caso comum rápido.

```mermaid
flowchart TB
    I["RV32I / RV64I (base)"] --> M & A & F & C & V
```

## Exemplo resolvido
`C: f = (g + h) - (i + j);` com `g,h,i,j` em `a0–a3`, `f` em `a4`:
```
add t0, a0, a1     # g + h
add t1, a2, a3     # i + j
sub a4, t0, t1     # f
```
3 instruções × 4 B = 12 B. Se `g` já está em registrador, nenhum acesso à memória.

## Erros comuns
> [!warning] Cuidado
> - Achar que RISC-V é um processador: é uma ISA (há implementações como Rocket, BOOM, SiFive U74, entre outras).
> - Esquecer que `mul` e `div` pertencem à extensão **M**.
> - Tentar escrever em `x0`: a escrita é descartada.

## Dicas de prova
> [!question] Como cai
> "Por que `x0` é fixo em zero?" → fornece constante 0, e `mv`, `neg`, `beqz` viram pseudoinstruções.

## Resumo
RISC-V = ISA aberta, modular, regular, load-store, sem flags, 32 registradores, `x0 = 0`.

↩ [[MOC 04 - Arquitetura do Conjunto de Instruções]] · Próximo: [[Comparação x86 ARM RISC-V]]
