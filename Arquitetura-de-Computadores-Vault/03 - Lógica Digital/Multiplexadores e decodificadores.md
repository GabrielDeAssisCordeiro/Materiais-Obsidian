---
titulo: "Multiplexadores e decodificadores"
aliases:
  - "MUX"
  - "Multiplexador"
  - "Decodificador"
  - "Codificador"
  - "DEMUX"
tags:
  - "arquiteturadecomputadores"
  - "logica-digital"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Circuitos combinacionais e sequenciais]]"
  - "[[Mapas de Karnaugh]]"
  - "[[Unidade Lógica e Aritmética - ULA]]"
---

# Multiplexadores e decodificadores

## Definição
- **Multiplexador (MUX)** $2^k{:}1$: escolhe, entre $2^k$ entradas de dados, uma para a saída, conforme $k$ bits de seleção.
- **Decodificador** $k{:}2^k$: ativa exatamente **uma** de $2^k$ saídas conforme o código de entrada (gera minitermos).
- **Demultiplexador**: envia uma entrada a uma de várias saídas. **Codificador**: inverso do decodificador.

## Como funciona
MUX 2:1: $Y = \overline S\cdot I_0 + S\cdot I_1$.

| $S$ | $Y$ |
|---|---|
| 0 | $I_0$ |
| 1 | $I_1$ |

Decodificador 2:4 (com $A_1A_0$): $Y_0=\overline{A_1}\,\overline{A_0}$, $Y_1=\overline{A_1}A_0$, $Y_2=A_1\overline{A_0}$, $Y_3=A_1A_0$.

```mermaid
flowchart LR
    I0[I0] --> MUX
    I1[I1] --> MUX
    I2[I2] --> MUX
    I3[I3] --> MUX
    S["S1 S0"] --> MUX
    MUX["MUX 4:1"] --> Y[Y]
```

Usos no processador: escolher operando da ULA, escolher PC+4 ou alvo de desvio, **decodificar endereços de registradores/memória**.

## Exemplo resolvido
Implementar $F(A,B,C) = A\oplus B\oplus C = \sum m(1,2,4,7)$ com um MUX 4:1 (seleções $A,B$):

| $AB$ | $F$ em função de $C$ | Entrada do MUX |
|---|---|---|
| 00 | $m0=0,\ m1=1$ → $C$ | $I_0=C$ |
| 01 | $m2=1,\ m3=0$ → $\overline C$ | $I_1=\overline C$ |
| 10 | $m4=1,\ m5=0$ → $\overline C$ | $I_2=\overline C$ |
| 11 | $m6=0,\ m7=1$ → $C$ | $I_3=C$ |

Teste: $A=1,B=0,C=0$ → seleciona $I_2=\overline C=1$; $F=1$ ✓ ($m4$).

Decodificador: entrada $A_1A_0=10$ → $Y_2=1$, demais 0.

## Erros comuns
> [!warning] Cuidado
> - Trocar a ordem dos bits de seleção ($S_1S_0$).
> - Esquecer que o decodificador ativa **uma** saída apenas (one-hot).
> - Usar MUX como se fosse barramento compartilhado: para isso há buffers tri-state.

## Dicas de prova
> [!question] Como cai
> "Quantos bits de seleção para um MUX de 32 entradas?" → $\log_2 32 = 5$.

## Resumo
MUX: $2^k$ → 1 por seleção; decodificador: $k$ → one-hot de $2^k$; ambos universais para implementar funções.

↩ [[MOC 03 - Lógica Digital]] · Próximo: [[Meio somador e somador completo]]
