---
titulo: "CPI e IPC"
aliases:
  - "CPI médio"
  - "Ciclos por instrução"
  - "IPC"
  - "Instruções por ciclo"
tags:
  - "arquiteturadecomputadores"
  - "desempenho"
  - "calculo"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Equação de desempenho da CPU]]"
  - "[[Lei de Amdahl]]"
  - "[[MOC 08 - Pipeline]]"
---

# CPI e IPC

## Definição
- **CPI**: média de ciclos de clock por instrução.
- **IPC** (*instructions per cycle*): $IPC = 1/CPI$.

## Como funciona
Com classes de instruções $i$, cada uma com frequência relativa $F_i$ e CPI$_i$:

$$CPI = \sum_i CPI_i \times F_i, \qquad \text{Ciclos} = \sum_i (CPI_i \times IC_i)$$

Processadores superescalares têm $IPC > 1$ (vários instr./ciclo); pipelines simples buscam $CPI \to 1$.

## Exemplo resolvido
Mistura: ALU $50\%$ (CPI 1), `load` $20\%$ (CPI 3), `store` $10\%$ (CPI 2), desvio $20\%$ (CPI 2).

$$CPI = 0{,}5\cdot1 + 0{,}2\cdot3 + 0{,}1\cdot2 + 0{,}2\cdot2 = 0{,}5+0{,}6+0{,}2+0{,}4 = 1{,}7$$

$IPC = 1/1{,}7 \approx 0{,}588$. Para $10^{9}$ instruções a $2$ GHz: $T = 10^9\times1{,}7/(2\times10^9) = 0{,}85$ s.

**Melhoria:** cache reduz o CPI do `load` de 3 para 2:
$$CPI' = 0{,}5+0{,}2\cdot2+0{,}2+0{,}4 = 1{,}5 \Rightarrow \text{Speedup} = \frac{1{,}7}{1{,}5} \approx 1{,}13$$

O `load` era $0{,}6/1{,}7 \approx 35\%$ dos ciclos, mesmo sendo $20\%$ das instruções.

## Erros comuns
> [!warning] Cuidado
> - Tirar a média simples dos CPIs (sem ponderar pelas frequências).
> - Confundir frequência de instruções com fração dos **ciclos**.
> - Tratar CPI como propriedade do processador: depende do **programa**.

## Dicas de prova
> [!question] Como cai
> Dada uma tabela de frequências e CPIs, calcule CPI, IPC e o tempo; avalie uma melhoria em uma classe.

## Resumo
CPI = soma ponderada; IPC = 1/CPI; para otimizar, ataque a classe que consome mais **ciclos**.

↩ [[MOC 07 - Desempenho]] · Próximo: [[MIPS e FLOPS]]
