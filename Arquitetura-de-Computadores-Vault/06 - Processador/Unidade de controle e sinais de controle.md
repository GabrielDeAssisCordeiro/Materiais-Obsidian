---
titulo: "Unidade de controle e sinais de controle"
aliases:
  - "Unidade de controle"
  - "Sinais de controle"
  - "Controle da ULA"
  - "ALUOp"
  - "RegWrite"
  - "ALUSrc"
tags:
  - "arquiteturadecomputadores"
  - "processador"
  - "riscv"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Caminho de dados monociclo]]"
  - "[[Unidade Lógica e Aritmética - ULA]]"
  - "[[Máquinas de estados finitos]]"
  - "[[Microprogramação]]"
---

# Unidade de controle e sinais de controle

## Definição
A **unidade de controle** lê o opcode (e `funct3/funct7`) e gera os **sinais de controle** que configuram multiplexadores, a ULA e as escritas em memória e registradores. No monociclo é lógica **puramente combinacional**.

## Como funciona
Sinais principais:

| Sinal | Quando vale 1 |
|---|---|
| `RegWrite` | escreve no banco de registradores |
| `ALUSrc` | 2º operando da ULA é o imediato (0 = `rs2`) |
| `MemRead` | lê a memória de dados |
| `MemWrite` | grava na memória de dados |
| `MemtoReg` | dado a escrever vem da memória (0 = ULA) |
| `Branch` | instrução é desvio condicional |
| `ALUOp` (2 bits) | 00 soma, 01 subtração, 10 depende de `funct` |

**Tabela de controle:**

| Instrução | RegWrite | ALUSrc | MemRead | MemWrite | MemtoReg | Branch | ALUOp |
|---|---|---|---|---|---|---|---|
| R-type (`add`, `sub`, `and`, `or`) | 1 | 0 | 0 | 0 | 0 | 0 | 10 |
| `addi` (I-aritm.) | 1 | 1 | 0 | 0 | 0 | 0 | 10 |
| `lw` | 1 | 1 | 1 | 0 | 1 | 0 | 00 |
| `sw` | 0 | 1 | 0 | 1 | X | 0 | 00 |
| `beq` | 0 | 0 | 0 | 0 | X | 1 | 01 |

(X = indiferente.) $PCSrc = Branch \cdot Zero$.

**Controle da ULA** (códigos de 3 bits da [[Unidade Lógica e Aritmética - ULA]]):

| ALUOp | funct7 / funct3 | Operação | Controle |
|---|---|---|---|
| 00 | — | ADD (endereço) | 010 |
| 01 | — | SUB (comparação) | 110 |
| 10 | `0000000` / 000 | ADD | 010 |
| 10 | `0100000` / 000 | SUB | 110 |
| 10 | — / 111 | AND | 000 |
| 10 | — / 110 | OR | 001 |

```mermaid
flowchart LR
    OP["opcode[6:0]"] --> MC["Controle principal"] --> SIG["RegWrite, ALUSrc, MemRead,\nMemWrite, MemtoReg, Branch, ALUOp"]
    SIG --> AC["Controle da ULA"]
    F["funct3, funct7[5]"] --> AC --> CTL["3 bits para a ULA"]
```

## Exemplo resolvido
**`sub x5, x6, x7`** (`0x407302B3`): opcode `0110011` → R-type: `RegWrite=1`, `ALUSrc=0`, `MemRead=MemWrite=0`, `MemtoReg=0`, `Branch=0`, `ALUOp=10`; `funct7=0100000`, `funct3=000` → controle ULA `110` (SUB).

**`lw x5, 8(x6)`:** `ALUSrc=1` (usa imediato 8), `ALUOp=00` → ADD; `MemRead=1`, `MemtoReg=1`, `RegWrite=1`.

**`beq x5, x6, 16` com `x5 = x6`:** `ALUOp=01` → SUB; resultado 0 → `Zero=1`; $PCSrc = 1\cdot1 = 1$ → PC ← PC + 16.

Implementação de `RegWrite` (opcodes de 7 bits): $RegWrite = R + addi + lw$, cada termo um comparador de opcode.

## Erros comuns
> [!warning] Cuidado
> - Usar `funct7[5]` em instruções I-type: em `addi` esses bits são parte do imediato; só vale em R-type.
> - Esquecer que `sw` tem `MemtoReg = X` e `RegWrite = 0`.
> - Acionar `MemRead` e `MemWrite` ao mesmo tempo.
> - `bne`, `blt`... exigem lógica adicional além de `Zero`.

## Dicas de prova
> [!question] Como cai
> Preencher a linha da tabela de controle para uma instrução e determinar o controle da ULA.

## Resumo
Opcode → sinais de controle (tabela); `ALUOp` + `funct` → operação da ULA; $PCSrc = Branch\cdot Zero$.

↩ [[MOC 06 - Processador]] · Próximo: [[Processador multiciclo]]
