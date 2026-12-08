---
titulo: "Equação de desempenho da CPU"
aliases:
  - "Iron law"
  - "Lei de ferro"
  - "CPU time"
  - "IC CPI clock"
tags:
  - "arquiteturadecomputadores"
  - "desempenho"
  - "calculo"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[CPI e IPC]]"
  - "[[Métricas de desempenho]]"
  - "[[CISC vs RISC]]"
  - "[[Clock, potência e energia]]"
---

# Equação de desempenho da CPU

## Definição
O tempo de CPU de um programa é o produto de três fatores:

$$T_{CPU} = IC \times CPI \times T_{clk} = \frac{IC \times CPI}{f}$$

- $IC$ (*instruction count*): instruções executadas — depende de **algoritmo, linguagem, compilador e ISA**.
- $CPI$: ciclos por instrução — depende da **ISA e da microarquitetura**.
- $T_{clk} = 1/f$: período do clock — depende da **tecnologia e do projeto**.

## Como funciona
| Para reduzir $T_{CPU}$ | Atua em |
|---|---|
| Melhor algoritmo / compilador | $IC$ |
| Pipeline, superescalar, caches | $CPI$ |
| Processo de fabricação, projeto lógico | $T_{clk}$ |

Ciclos totais: $C = IC\times CPI$. Cada fator isolado engana: reduzir um pode aumentar outro (ex.: RISC aumenta $IC$ e reduz $CPI$ e $T_{clk}$).

```mermaid
flowchart LR
    T["T_CPU"] --- IC["IC\n(algoritmo, compilador, ISA)"]
    T --- CPI["CPI\n(microarquitetura)"]
    T --- F["T_clk\n(tecnologia)"]
```

## Exemplo resolvido
**A:** $IC=2{,}0\times10^{9}$, $CPI=1{,}5$, $3$ GHz.
$$T_A = \frac{2\times10^{9}\times1{,}5}{3\times10^{9}} = 1{,}0\text{ s}$$

**B:** $IC=2{,}4\times10^{9}$, $CPI=1{,}0$, $2{,}5$ GHz.
$$T_B = \frac{2{,}4\times10^{9}\times1{,}0}{2{,}5\times10^{9}} = 0{,}96\text{ s}$$

$B$ é mais rápido: $\dfrac{T_A}{T_B} = \dfrac{1{,}0}{0{,}96} \approx 1{,}042$ — apesar de **mais instruções** e **clock menor**.

## Erros comuns
> [!warning] Cuidado
> - Comparar só frequências (o "mito dos GHz").
> - Esquecer de converter GHz para Hz ($10^9$).
> - Usar CPI de outra mistura de instruções (CPI depende do programa).

## Dicas de prova
> [!question] Como cai
> "Qual máquina é mais rápida?" → calcule $IC\times CPI/f$ para cada uma.

## Resumo
$T = IC\times CPI\times T_{clk}$: três fatores independentes que se influenciam; atue no que dá mais retorno.

↩ [[MOC 07 - Desempenho]] · Próximo: [[CPI e IPC]]
