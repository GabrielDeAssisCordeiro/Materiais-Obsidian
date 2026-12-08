---
titulo: "Métricas de desempenho"
aliases:
  - "Tempo de execução"
  - "Latência"
  - "Throughput"
  - "Vazão"
  - "Speedup"
tags:
  - "arquiteturadecomputadores"
  - "desempenho"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Equação de desempenho da CPU]]"
  - "[[Lei de Amdahl]]"
  - "[[Benchmarks]]"
---

# Métricas de desempenho

## Definição
- **Tempo de execução (resposta/latência)**: tempo para concluir **uma** tarefa.
- **Vazão (*throughput*)**: tarefas concluídas por unidade de tempo.
- **Desempenho** de uma máquina $X$: $\text{Perf}_X = 1/T_X$.
- **Speedup**: $S = T_{antes}/T_{depois}$.

## Como funciona
"$X$ é $n$ vezes mais rápido que $Y$":

$$n = \frac{\text{Perf}_X}{\text{Perf}_Y} = \frac{T_Y}{T_X}$$

Tempos de relógio ("parede") incluem espera de E/S e outros processos; o **tempo de CPU** conta só a execução do programa (usuário + sistema).

> [!tip] Latência × vazão
> Um caminhão (alta vazão) e um carro esportivo (baixa latência) transportam coisas de formas diferentes. Pipeline e paralelismo aumentam a **vazão**, não necessariamente reduzem a latência de uma tarefa.

## Exemplo resolvido
$A$ executa o programa em $10$ s; $B$, em $15$ s.

$$\frac{\text{Perf}_A}{\text{Perf}_B} = \frac{15}{10} = 1{,}5 \quad (A \text{ é } 50\% \text{ mais rápido})$$

$B$ é "$33\%$ mais lento" que $A$: $\frac{15-10}{15} = 0{,}333$. Os percentuais não são simétricos.

**Vazão:** servidor que atende $400$ requisições em $8$ s: $50$ req/s. Se cada requisição leva $20$ ms (latência) com $1$ núcleo, 4 núcleos dão até $4/0{,}02 = 200$ req/s — a latência não mudou, a vazão quadruplicou.

## Erros comuns
> [!warning] Cuidado
> - Dizer "$A$ é 50% mais rápido" quando o tempo de $A$ é metade (isso é $2\times$).
> - Confundir tempo de relógio com tempo de CPU.
> - Medir com uma única execução (ruído, cache fria, frequência dinâmica).

## Dicas de prova
> [!question] Como cai
> "$X$ é quantas vezes mais rápido que $Y$?" → razão dos **tempos** ($T_Y/T_X$), não a diferença.

## Resumo
Desempenho = 1/tempo; speedup = razão de tempos; latência ≠ vazão.

↩ [[MOC 07 - Desempenho]] · Próximo: [[Equação de desempenho da CPU]]
