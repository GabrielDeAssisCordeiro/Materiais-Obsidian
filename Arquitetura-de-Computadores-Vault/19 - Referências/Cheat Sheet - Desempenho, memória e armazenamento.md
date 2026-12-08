---
titulo: "Cheat Sheet - Desempenho, memória e armazenamento"
aliases:
  - "Cheatsheet - Desempenho"
  - "memória e armazenamento"
  - "Cheatsheet - Desempenho, memória e armazenamento"
tags:
  - "arquiteturadecomputadores"
  - "referencia"
  - "cheat-sheet"
  - "desempenho"
  - "memoria"
  - "armazenamento"
tipo: "cheatsheet"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[MOC 07 - Desempenho]]"
  - "[[MOC 11 - Memória Cache]]"
  - "[[MOC 14 - Armazenamento]]"
---

# Cheat Sheet - Desempenho, memória e armazenamento

> [!tip] Uso
> Fórmulas de [[MOC 07 - Desempenho]], [[MOC 10 - Hierarquia de Memória]], [[MOC 11 - Memória Cache]], [[MOC 12 - Memória Virtual]], [[MOC 13 - Entrada e Saída]] e [[MOC 14 - Armazenamento]].

## Desempenho da CPU

| Grandeza | Fórmula |
|---|---|
| Tempo de CPU | $T=IC\times CPI\times T_{clk}=\dfrac{IC\times CPI}{f}$ |
| CPI médio | $\sum_i F_i\,CPI_i$ |
| IPC | $1/CPI$ |
| MIPS | $\dfrac{f}{CPI\cdot10^{6}}=\dfrac{IC}{T\cdot10^{6}}$ (não comparável entre ISAs) |
| FLOPS de pico | núcleos × $f$ × FLOPs/ciclo |
| Speedup | $T_{antes}/T_{depois}$; "X é $n$ vezes mais rápido" $=T_Y/T_X$ |
| Amdahl | $S=\dfrac{1}{(1-p)+p/s}$; limite $\dfrac{1}{1-p}$ ($p$ = fração do **tempo**) |
| Gustafson | $S=N-\alpha(N-1)$ |
| Eficiência / Karp–Flatt | $E=S/p$; $e=\dfrac{1/S-1/p}{1-1/p}$ |
| Potência dinâmica | $P=\alpha CV^2f$; energia $E=P\cdot T$ |
| Roofline | $P=\min(P_{pico},\,BW\cdot AI)$; ridge $=P_{pico}/BW$ |
| Disponibilidade | $\dfrac{MTTF}{MTTF+MTTR}$; AFR $\approx8760/MTTF$ |
| Média de razões | usar **média geométrica** |

## Cache

| Item | Fórmula |
|---|---|
| Offset | $\log_2(\text{bloco})$ |
| Conjuntos | $\dfrac{\text{capacidade}}{\text{bloco}\times\text{vias}}$; índice $=\log_2(\text{conjuntos})$ |
| Tag | $\text{bits de endereço}-\text{índice}-\text{offset}$ |
| Bits por linha | $8\cdot\text{bloco}+\text{tag}+1\ (\text{V})\,[+1\ \text{D}]$ |
| AMAT | $t_{acerto}+m\,t_{pen}$; 2 níveis: $t_{L1}+m_{L1}(t_{L2}+m_{L2,loc}t_{mem})$ |
| Taxa global L2 | $m_{L1}\times m_{L2,loc}$ |
| CPI com memória | $CPI_{base}+\dfrac{\text{acessos}}{\text{instr}}\,m\,t_{pen}$ |
| Substituição | LRU, FIFO, aleatória; LRU exato $\lceil\log_2N!\rceil$ bits/conjunto |
| 3 Cs | compulsória, capacidade, conflito (+ coerência) |
| Escrita | write-through (tráfego alto) × write-back + bit sujo; write-allocate |
| VIPT sem alias | $\text{capacidade}/\text{vias}\le\text{página}$ |
| MESI | M (única, suja), E (única, limpa), S (compartilhada), I |

## DRAM e memória

$BW=\text{MT/s}\times\text{largura}/8$. DDR4-3200: 25,6 GB/s por canal; DDR5-4800: 38,4 GB/s. Refresh: 64 ms / nº de linhas. Acesso: $t_{RP}+t_{RCD}+CL$ (linha fechada), $CL$ (linha aberta). Interleaving: banco $=(\text{end}/\text{palavra})\bmod B$.

## Memória virtual

| Item | Fórmula |
|---|---|
| Offset | $\log_2(\text{página})$; VPN $=\text{bits de VA}-\text{offset}$ |
| Tabela linear | $2^{VPN}\times\text{tam. PTE}$ |
| $PA$ | $PFN\times\text{página}+\text{offset}$ |
| Sv32 | 10+10+12; PTE 4 B · Sv39: 9+9+9+12; PTE 8 B · x86-64: 4×9+12 |
| Page walk | $n$ acessos (+1 dado); aninhado: $(n+1)(m+1)-1$ |
| EAT (TLB) | $h(t_{TLB}+t_{mem})+(1-h)(t_{TLB}+n\,t_{mem}+t_{mem})$ |
| EAT (faltas) | $(1-p)\,t_{mem}+p\,t_{serviço}$ |
| Alcance da TLB | entradas × tamanho da página |

## E/S e armazenamento

| Item | Fórmula |
|---|---|
| Fração de CPU (polling) | $\text{polls/s}\times\text{ciclos/poll}/f$ |
| DMA | tempo $=\text{bytes}/BW$; CPU só configura + interrupção |
| PCIe por faixa | $\text{GT/s}\times\text{eficiência}/8$ (Gen3+: 128/130) |
| HDD | $T=\text{seek}+\dfrac{60}{2\,\text{RPM}}+\dfrac{\text{bytes}}{\text{taxa}}+\text{ctrl}$ |
| IOPS | $QD/\text{latência}$; vazão $=\text{IOPS}\times\text{tamanho}$ |
| SSD | $WA=\text{NAND}/\text{host}$; $TBW=\text{cap}\cdot\text{ciclos}/WA$ |
| RAID | R0: $N$; R1: $N/2$; R5: $N-1$; R6: $N-2$; R10: $N/2$ (discos úteis). Paridade $P=\oplus D_i$. Penalidade de escrita: R5 4, R6 6, R10 2 |

## Notas de origem
[[Equação de desempenho da CPU]] · [[CPI e IPC]] · [[Lei de Amdahl]] · [[AMAT e caches multinível]] · [[TLB]] · [[RAID]] · [[Desempenho paralelo e modelo Roofline]]

↩ [[MOC 19 - Referências - Arquitetura de Computadores]]
