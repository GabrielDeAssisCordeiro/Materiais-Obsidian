---
titulo: "Somador de n bits e carry-lookahead"
aliases:
  - "Ripple-carry"
  - "CLA"
  - "Carry lookahead"
  - "Somador em cascata"
tags:
  - "arquiteturadecomputadores"
  - "logica-digital"
  - "desempenho"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Meio somador e somador completo]]"
  - "[[Unidade Lógica e Aritmética - ULA]]"
  - "[[Extensão de sinal e overflow]]"
---

# Somador de n bits e carry-lookahead

## Definição
- **Ripple-carry**: $n$ somadores completos em cascata; o vai-um "ondula" do bit 0 ao bit $n-1$.
- **Carry-lookahead (CLA)**: calcula os vai-uns em paralelo a partir de sinais de *geração* e *propagação*.

## Como funciona
Ripple-carry: atraso $\approx n \cdot t_{carry}$ (linear em $n$).

CLA: para cada bit,

$$G_i = A_i B_i,\qquad P_i = A_i\oplus B_i,\qquad C_{i+1} = G_i + P_i C_i$$

Expandindo:
$$C_1 = G_0 + P_0C_0$$
$$C_2 = G_1 + P_1G_0 + P_1P_0C_0$$
$$C_4 = G_3 + P_3G_2 + P_3P_2G_1 + P_3P_2P_1G_0 + P_3P_2P_1P_0C_0$$

Todos os $C_i$ saem em ~2–3 níveis de portas, independentemente de $n$ (blocos de 4 bits, ligados em hierarquia).

**Subtração:** $A - B = A + \overline B + 1$ (inverter $B$ com XOR e pôr $C_{in}=1$) — a mesma estrutura soma e subtrai.

```mermaid
flowchart LR
    FA0["FA0"] -->|c1| FA1["FA1"] -->|c2| FA2["FA2"] -->|c3| FA3["FA3"] -->|c4| COUT["Cout"]
```

## Exemplo resolvido
**Ripple-carry de 4 bits:** $0111 + 0101$ ($7+5$)

| Bit | A | B | Cin | S | Cout |
|---|---|---|---|---|---|
| 0 | 1 | 1 | 0 | 0 | 1 |
| 1 | 1 | 0 | 1 | 0 | 1 |
| 2 | 1 | 1 | 1 | 1 | 1 |
| 3 | 0 | 0 | 1 | 1 | 0 |

Resultado $S_3S_2S_1S_0 = 1100 = 12$ ✓. Com sinal: $c_{in}(MSB)=1$, $c_{out}=0$ ⇒ **overflow** ($7+5=12 > 7$).

**CLA, $C_4$ para esse caso** ($C_0=0$): $G=(1,0,1,0)$ para bits 0..3, $P=(0,1,0,0)$.
$C_4 = G_3 + P_3G_2 + P_3P_2G_1 + P_3P_2P_1G_0 = 0+0+0+0 = 0$ ✓ (confere com $C_{out}=0$).

**Atraso (ordem de grandeza):** com $t_{carry}=2\,t_{porta}$, ripple de 32 bits $\approx 64\,t_{porta}$; CLA em dois níveis de 4 bits $\approx$ 10–12 $t_{porta}$.

## Erros comuns
> [!warning] Cuidado
> - Achar que o atraso do ripple depende dos dados: o **pior caso** é o que limita o clock.
> - Confundir $G$ (gera vai-um sozinho) com $P$ (apenas propaga o vai-um recebido).
> - Esquecer o $+1$ na subtração.

## Dicas de prova
> [!question] Como cai
> "Calcule $C_2$ usando $G$ e $P$" ou "qual o pior caso do ripple?" (vai-um percorre todos os bits: ex. $1111+0001$).

## Resumo
Ripple: simples, atraso $\propto n$. CLA: vai-uns em paralelo com $G,P$; mais portas, atraso quase constante. Subtração: $A+\overline B+1$.

↩ [[MOC 03 - Lógica Digital]] · Próximo: [[Latches e flip-flops]]
