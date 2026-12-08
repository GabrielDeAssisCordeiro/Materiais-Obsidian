---
titulo: "Cheat Sheet - Pipeline, ILP e paralelismo"
aliases:
  - "Cheatsheet - Pipeline"
  - "ILP e paralelismo"
  - "Cheatsheet - Pipeline, ILP e paralelismo"
tags:
  - "arquiteturadecomputadores"
  - "referencia"
  - "cheat-sheet"
  - "pipeline"
  - "ilp"
  - "paralelismo"
tipo: "cheatsheet"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[MOC 08 - Pipeline]]"
  - "[[MOC 09 - Paralelismo no Nível de Instrução]]"
  - "[[MOC 15 - Multiprocessadores e Paralelismo]]"
---

# Cheat Sheet - Pipeline, ILP e paralelismo

> [!tip] Uso
> Resumo de [[MOC 08 - Pipeline]], [[MOC 09 - Paralelismo no Nível de Instrução]] e [[MOC 15 - Multiprocessadores e Paralelismo]].

## Pipeline de 5 estágios

| Item | Regra |
|---|---|
| Estágios | IF, ID, EX, MEM, WB |
| Ciclos | $n$ instruções, $k$ estágios: $k+n-1$ |
| Speedup ideal | $\dfrac{T_{sem}}{T_{clk}}\approx k$ (estágios balanceados); clock = estágio mais lento |
| CPI | $1+\text{stalls por instrução}$ |
| Hazards | **estrutural** (recurso), **de dados** (RAW), **de controle** (desvios) |
| RAW sem forwarding | consumidora em EX $\ge EX_p+3$ (ID lê após WB) |
| RAW com forwarding | ALU→ALU: $EX_p+1$; `lw`→uso: $EX_p+2$ (1 bolha) |
| Forwarding | EX/MEM→EX e MEM/WB→EX; ignorar `rd=x0`; prioridade EX/MEM |
| Penalidade de desvio | estágios até a resolução (EX: 2; ID: 1) |
| CPI de desvio | $1+f_{desv}\,(\text{taxa de erro})\,\text{penalidade}$ |
| Preditor de 2 bits | prevê tomado nos estados 10 e 11; laço de 10 → 90%, 1 bit → 80% |
| WAR/WAW | só em fora de ordem → renomeação |

## ILP e microarquitetura

| Conceito | Resumo |
|---|---|
| ILP | $=\dfrac{\text{instruções}}{\text{caminho crítico}}$ |
| Superescalar | $CPI_{ideal}=1/w$; IPC real $<w$ (dependências, desvios, memória) |
| Fora de ordem | despacho em ordem → execução quando pronto → **commit em ordem** (ROB) |
| Renomeação | RAT (arquitetural→físico) + lista livre; elimina WAR/WAW |
| Especulação | executa com predição; flush no erro; $P(\text{todos certos})=a^{k}$ |
| VLIW | compilador monta pacotes; NOPs; hardware simples |
| SMT | threads no mesmo ciclo; +20–30% de vazão |
| Regra de Pollack | desempenho $\propto\sqrt{\text{área}}$ |

## Paralelismo

| Tema | Resumo |
|---|---|
| Flynn | SISD, SIMD, MISD, MIMD (+SPMD, SIMT) |
| UMA × NUMA | latência uniforme × local/remota; afinidade de threads |
| Coerência (MESI) | invalidação por snooping/diretório; falso compartilhamento |
| Consistência | SC (forte), TSO (x86), RVWMO/ARM (fracos) → `fence` |
| Atômicas | `amoswap`, `amoadd`, CAS, LR/SC; spinlock com acquire/release |
| Mensagens | $T=\alpha+n/\beta$; $n_{1/2}=\alpha\beta$; broadcast em árvore: $\log_2P$ rodadas |
| SIMD | $w$ elementos por instrução; vetoriza só iterações independentes; cauda |
| GPU | SIMT, warps de 32, divergência serializa, esconde latência com threads |
| Roofline | $\min(P_{pico},BW\cdot AI)$ |

## Armadilhas
> [!warning]
> - Contar $5n$ em vez de $n+4$ ciclos.
> - Esquecer a bolha do load-use mesmo com forwarding.
> - Confundir coerência (um endereço) com consistência (ordem entre endereços).
> - Esperar speedup linear: Amdahl, sincronização e memória limitam.

## Notas de origem
[[Pipeline de 5 estágios RISC-V]] · [[Hazards de dados]] · [[Forwarding]] · [[Predição de desvios]] · [[Execução fora de ordem]] · [[Renomeação de registradores]] · [[Coerência de cache]] · [[Consistência de memória]] · [[Sincronização e operações atômicas]] · [[GPUs]]

↩ [[MOC 19 - Referências - Arquitetura de Computadores]]
