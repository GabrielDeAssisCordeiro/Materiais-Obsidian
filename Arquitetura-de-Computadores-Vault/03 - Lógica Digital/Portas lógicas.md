---
titulo: "Portas lógicas"
aliases:
  - "Gates"
  - "AND OR NOT"
  - "NAND"
  - "NOR"
  - "XOR"
tags:
  - "arquiteturadecomputadores"
  - "logica-digital"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Álgebra booleana]]"
  - "[[Operações bit a bit e deslocamentos]]"
  - "[[Meio somador e somador completo]]"
---

# Portas lógicas

## Definição
Circuitos que implementam funções booleanas de uma ou mais entradas binárias. São construídas com transistores (em CMOS, pares PMOS/NMOS).

## Como funciona

| A | B | AND | OR | NAND | NOR | XOR | XNOR |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 1 | 1 | 0 | 1 |
| 0 | 1 | 0 | 1 | 1 | 0 | 1 | 0 |
| 1 | 0 | 0 | 1 | 1 | 0 | 1 | 0 |
| 1 | 1 | 1 | 1 | 0 | 0 | 0 | 1 |

NOT: $\overline{A}$ inverte a entrada. Símbolos de expressão: AND $A\cdot B$; OR $A+B$; XOR $A\oplus B$.

**NAND e NOR são universais**: qualquer função pode ser construída só com NAND (ou só com NOR).

```mermaid
flowchart LR
    A((A)) --> NAND1[NAND]
    A --> NAND1
    NAND1 --> NOT_A((NOT A))
```

## Exemplo resolvido
Construir com NAND:
- NOT: $\overline{A} = \overline{A\cdot A} = \text{NAND}(A,A)$.
- AND: $A\cdot B = \text{NOT}(\text{NAND}(A,B))$ → 2 NANDs.
- OR: $A+B = \overline{\overline{A}\cdot\overline{B}} = \text{NAND}(\overline{A},\overline{B})$ → 3 NANDs.

Verificação OR com $A=0,B=1$: $\overline{A}=1,\overline{B}=0$; NAND$(1,0)=1$ ✓.

## Erros comuns
> [!warning] Cuidado
> - Confundir XOR com OR: XOR dá 0 quando as duas entradas são 1.
> - Esquecer que NAND/NOR têm inversão na saída.
> - XOR de $n$ entradas = **paridade ímpar** (1 se houver número ímpar de uns).

## Dicas de prova
> [!question] Como cai
> Montar a tabela-verdade de um circuito combinando 3–4 portas e identificar a função.

## Resumo
Portas básicas + NAND/NOR universais; XOR = diferença/soma sem vai-um.

↩ [[MOC 03 - Lógica Digital]] · Próximo: [[Álgebra booleana]]
