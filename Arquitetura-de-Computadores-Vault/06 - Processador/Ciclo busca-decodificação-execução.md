---
titulo: "Ciclo busca-decodificação-execução"
aliases:
  - "Fetch-decode-execute"
  - "Ciclo de instrução"
tags:
  - "arquiteturadecomputadores"
  - "processador"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Visão geral da CPU]]"
  - "[[Caminho de dados monociclo]]"
  - "[[MOC 08 - Pipeline]]"
---

# Ciclo busca-decodificação-execução

## Definição
Sequência de fases que a CPU repete para cada instrução. Em RISC, normalmente cinco: **IF** (busca), **ID** (decodificação e leitura de registradores), **EX** (execução/cálculo), **MEM** (acesso à memória de dados) e **WB** (escrita de volta).

## Como funciona
```mermaid
flowchart LR
    IF["IF\nIR ← MEM[PC]\nPC ← PC+4"] --> ID["ID\ndecodifica\nlê rs1, rs2\ngera imediato"] --> EX["EX\nULA opera\ncalcula endereço/desvio"] --> MEM["MEM\nlw / sw"] --> WB["WB\nescreve rd"]
```

| Fase | Atividade | Quem participa |
|---|---|---|
| IF | Lê a instrução; calcula PC+4 | Memória de instruções, somador do PC |
| ID | Decodifica; lê `rs1`, `rs2`; estende imediato | Controle, banco de registradores |
| EX | Operação aritmética; endereço efetivo; comparação | ULA |
| MEM | Lê/grava dado (só `lw`/`sw`) | Memória de dados |
| WB | Grava resultado em `rd` | Banco de registradores |

Nem toda instrução usa todas as fases: `add` não usa MEM; `sw` e `beq` não escrevem em registrador.

## Exemplo resolvido
**`lw x5, 8(x6)`** em `PC = 0x100`, com `x6 = 0x2000` e `MEM[0x2008] = 42`.

| Fase | Resultado |
|---|---|
| IF | instrução = `0x00832283`; PC ← `0x104` |
| ID | opcode `0000011` (load); `rs1 = x6 = 0x2000`; imm $= 8$ |
| EX | ULA: $0\text{x}2000 + 8 = 0\text{x}2008$ |
| MEM | lê `MEM[0x2008]` $= 42$ |
| WB | `x5 ← 42` |

**`beq x5, x6, 16`** em `PC = 0x200` com `x5 = x6`: EX compara (subtrai, zero = 1); alvo $= 0\text{x}200 + 16 = 0\text{x}210$; PC ← `0x210` (se fossem diferentes, PC ← `0x204`).

## Erros comuns
> [!warning] Cuidado
> - Esquecer que o PC é incrementado na fase IF (ou antes do desvio): desvios são relativos ao PC **da própria instrução**.
> - Achar que `sw` usa a fase WB: não escreve em registrador.
> - Confundir "ciclo de instrução" (várias fases) com "ciclo de clock".

## Dicas de prova
> [!question] Como cai
> "Quais fases cada instrução usa?" `add`: IF, ID, EX, WB; `lw`: todas; `sw`: IF, ID, EX, MEM; `beq`: IF, ID, EX.

## Resumo
IF → ID → EX → MEM → WB; cada instrução usa um subconjunto. A sobreposição das fases em instruções diferentes dá origem ao [[MOC 08 - Pipeline]].

↩ [[MOC 06 - Processador]] · Próximo: [[Caminho de dados monociclo]]
