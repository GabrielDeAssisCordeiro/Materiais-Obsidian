---
titulo: "Meio somador e somador completo"
aliases:
  - "Half adder"
  - "Full adder"
  - "Somador de 1 bit"
tags:
  - "arquiteturadecomputadores"
  - "logica-digital"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Aritmética binária]]"
  - "[[Somador de n bits e carry-lookahead]]"
  - "[[Portas lógicas]]"
---

# Meio somador e somador completo

## Definição
- **Meio somador (HA)**: soma dois bits $A,B$ → soma $S$ e vai-um $C_{out}$.
- **Somador completo (FA)**: soma $A$, $B$ e o vai-um de entrada $C_{in}$.

## Como funciona
Meio somador: $S = A\oplus B$; $C_{out} = A\cdot B$.

Somador completo:

$$S = A\oplus B\oplus C_{in}, \qquad C_{out} = AB + C_{in}(A\oplus B)$$

| A | B | Cin | S | Cout |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 1 | 0 |
| 0 | 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 1 | 1 |

```mermaid
flowchart LR
    A --> HA1["HA"]
    B --> HA1
    HA1 -->|"S1"| HA2["HA"]
    CIN[Cin] --> HA2
    HA2 --> S[S]
    HA1 -->|"C1"| OR
    HA2 -->|"C2"| OR
    OR --> COUT[Cout]
```

Um FA = 2 meios somadores + 1 porta OR.

## Exemplo resolvido
$1+1+1$: $A\oplus B = 0$; $S = 0\oplus1 = 1$; $C_{out} = 1\cdot1 + 1\cdot 0 = 1$ → resultado $11_2 = 3$ ✓ (linha 8 da tabela).

$A=1,B=0,C_{in}=1$: $A\oplus B=1$; $S=1\oplus1=0$; $C_{out}=0 + 1\cdot1=1$ → $10_2=2$ ✓.

Custo do FA: 2 XOR + 2 AND + 1 OR = 5 portas.

## Erros comuns
> [!warning] Cuidado
> - Usar meio somador em posições intermediárias: falta o $C_{in}$.
> - Confundir $S$ (soma) com $C_{out}$ (vai-um).

## Dicas de prova
> [!question] Como cai
> Preencher a tabela-verdade do FA e escrever $S$ e $C_{out}$ em SOP; desenhar com 2 HA + OR.

## Resumo
HA: XOR + AND. FA: $S=A\oplus B\oplus C_{in}$, $C_{out}=AB+C_{in}(A\oplus B)$.

↩ [[MOC 03 - Lógica Digital]] · Próximo: [[Somador de n bits e carry-lookahead]]
