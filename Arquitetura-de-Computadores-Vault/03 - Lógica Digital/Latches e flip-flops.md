---
titulo: "Latches e flip-flops"
aliases:
  - "Latch SR"
  - "Latch D"
  - "Flip-flop D"
  - "JK"
  - "T"
  - "Setup e hold"
  - "Biestável"
tags:
  - "arquiteturadecomputadores"
  - "logica-digital"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Registradores e contadores]]"
  - "[[Máquinas de estados finitos]]"
  - "[[Circuitos combinacionais e sequenciais]]"
---

# Latches e flip-flops

## Definição
Elementos de memória de 1 bit. **Latch**: sensível ao **nível** do sinal de habilitação. **Flip-flop**: sensível à **borda** do clock (só amostra na transição).

## Como funciona
**Latch SR (portas NOR):**

| S | R | Q (próximo) |
|---|---|---|
| 0 | 0 | mantém |
| 1 | 0 | 1 (set) |
| 0 | 1 | 0 (reset) |
| 1 | 1 | **proibido** (indefinido) |

**Latch D:** quando $E=1$, $Q=D$ (transparente); quando $E=0$, mantém.

**Flip-flop D (borda de subida):** $Q^+ = D$ no instante da borda. Construído com dois latches D (mestre-escravo) com enables opostos.

```mermaid
flowchart LR
    D --> M["Latch mestre\n(transparente com CLK=0)"] --> S["Latch escravo\n(transparente com CLK=1)"] --> Q
    CLK --> M
    CLK --> S
```

| Tipo | Equação característica |
|---|---|
| D | $Q^+ = D$ |
| T | $Q^+ = T\oplus Q$ |
| JK | $Q^+ = J\overline Q + \overline K Q$ |

**Temporização (parâmetros):**
- $t_{setup}$: $D$ estável **antes** da borda.
- $t_{hold}$: $D$ estável **depois** da borda.
- $t_{cq}$: atraso clock → $Q$.

$$T_{clk} \ge t_{cq} + t_{lógica,\,máx} + t_{setup}\;(+\,t_{skew})$$

## Exemplo resolvido
$t_{cq}=0{,}2$ ns, lógica combinacional entre registradores $=1{,}1$ ns, $t_{setup}=0{,}1$ ns, sem skew:

$$T_{clk}\ge 0{,}2+1{,}1+0{,}1 = 1{,}4\text{ ns}\Rightarrow f_{max} = \frac{1}{1{,}4\text{ ns}}\approx 714\text{ MHz}$$

Se a lógica for reduzida a $0{,}6$ ns: $T\ge0{,}9$ ns → $f_{max}\approx1{,}11$ GHz. O **caminho crítico** define a frequência.

Flip-flop T com $T=1$: $Q$ alterna a cada borda → divide a frequência por 2.

## Erros comuns
> [!warning] Cuidado
> - Confundir latch (nível) com flip-flop (borda).
> - Aplicar $S=R=1$ no latch SR.
> - Violar setup/hold → **metaestabilidade** (saída indefinida por tempo imprevisível).
> - Esquecer $t_{cq}$ e $t_{setup}$ no cálculo do período.

## Dicas de prova
> [!question] Como cai
> Calcular frequência máxima dado o caminho crítico; traçar $Q$ em um diagrama de tempo para D ou T.

## Resumo
Latch = nível; flip-flop = borda. $T_{clk}\ge t_{cq}+t_{logica}+t_{setup}$. Base de registradores e FSMs.

↩ [[MOC 03 - Lógica Digital]] · Próximo: [[Registradores e contadores]]
