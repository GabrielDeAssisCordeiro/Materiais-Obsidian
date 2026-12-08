---
titulo: "Arquitetura ARM"
aliases:
  - "ARMv8"
  - "A64"
  - "Thumb"
tags:
  - "arquiteturadecomputadores"
  - "isa"
  - "arm"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[CISC vs RISC]]"
  - "[[Comparação x86 ARM RISC-V]]"
  - "[[MOC 16 - Arquiteturas Modernas]]"
  - "[[08 - ARM e AArch64]]"
---

# Arquitetura ARM

## Definição
Família de ISAs RISC da **Arm Holdings** (primeiro silício ARM1 em 1985). Domina celulares, tablets e embarcados e avança em notebooks (Apple M-series) e servidores (AWS Graviton). Modelo de negócio: **licenciamento** de ISA e de núcleos.

## Como funciona
- **AArch64 (ARMv8-A, 2011):** 31 registradores de uso geral de 64 bits `X0–X30` (`W0–W30` para a metade de 32 bits), `SP`, registrador zero `XZR/WZR`; `X30` = *link register* (LR).
- **Instruções de 32 bits fixos** (A64); existem conjuntos compactos (Thumb) no modo AArch32.
- **Load-store**, 3 operandos: `add x0, x1, x2`.
- **Flags NZCV** e desvios condicionais: `cmp w0, w1` + `b.eq label`.
- **Modos de endereçamento ricos:** deslocamento escalado, pré/pós-incremento: `ldr w0, [x1, x2, lsl #2]`, `ldr w0, [x1], #4`.
- **Extensões:** NEON, SVE/SVE2 (vetores), criptografia.
- **Perfis:** A (aplicações), R (tempo real), M (microcontroladores).

```mermaid
flowchart LR
    ARM["Arm Holdings"] -->|licencia ISA/núcleo| A1[Apple M-series]
    ARM --> A2[Qualcomm Snapdragon]
    ARM --> A3[AWS Graviton]
```

## Exemplo resolvido
- `add x0, x1, x2` → `0x8B020020` (32 bits: `sf=1`, `Rm=2`, `Rn=1`, `Rd=0`).
- `ret` → `0xD65F03C0` (equivale a `br x30`).

**C:** `x = a[i] + 5;` em AArch64 (`w0`=resultado, `x1`=`a`, `x2`=`i`):
```
ldr w0, [x1, x2, lsl #2]   // a[i], endereço escalado em 1 instrução
add w0, w0, #5
```

## Erros comuns
> [!warning] Cuidado
> - Escrever em `Wn` zera os 32 bits altos de `Xn`.
> - Confundir AArch32 (32 bits, Thumb, execução condicional) com AArch64.
> - Esquecer que `SP` deve manter alinhamento de 16 bytes.

## Dicas de prova
> [!question] Como cai
> ARM: RISC, load-store, 3 operandos, 31 GPRs (A64), flags NZCV, licenciamento.

## Resumo
ARM = RISC licenciado, 32 bits fixos (A64), modos de endereçamento ricos, eficiência energética.

## Veja também

- [[08 - ARM e AArch64]]

↩ [[MOC 04 - Arquitetura do Conjunto de Instruções]] · Próximo: [[Arquitetura RISC-V]]
