---
titulo: "Lei de Amdahl"
aliases:
  - "Amdahl"
  - "Speedup limitado"
  - "Lei de Gustafson"
  - "Escalabilidade"
tags:
  - "arquiteturadecomputadores"
  - "desempenho"
  - "calculo"
  - "paralelismo"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Métricas de desempenho]]"
  - "[[CPI e IPC]]"
  - "[[MOC 15 - Multiprocessadores e Paralelismo]]"
---

# Lei de Amdahl

## Definição
O ganho global ao melhorar **apenas uma fração** $p$ do tempo de execução por um fator $s$ é limitado pela fração **não melhorada**:

$$S_{global} = \frac{1}{(1-p) + \dfrac{p}{s}}, \qquad S_{max} = \lim_{s\to\infty} = \frac{1}{1-p}$$

($p$ = fração do **tempo original** afetada pela melhoria.)

## Como funciona
Corolário: **torne o caso comum rápido** — otimizar o que consome mais tempo.

Em paralelismo com $N$ processadores e fração paralelizável $p$:

$$S(N) = \frac{1}{(1-p) + p/N}$$

**Lei de Gustafson** (escala do problema com $N$; $\alpha$ = fração serial do tempo paralelo):

$$S_{scaled}(N) = N - \alpha\,(N-1)$$

```mermaid
flowchart LR
    T["Tempo original = (1-p) + p"] --> M["Melhora p por s"] --> N["Novo tempo = (1-p) + p/s"]
```

## Exemplo resolvido
**1)** $p = 0{,}8$, $s = 4$: $S = \dfrac{1}{0{,}2 + 0{,}2} = 2{,}5$. Limite com $s\to\infty$: $1/0{,}2 = 5$.

**2) Multicore, $p = 0{,}9$:**

| $N$ | $S(N)$ |
|---|---|
| 8 | $1/(0{,}1+0{,}1125) = 4{,}71$ |
| 64 | $1/(0{,}1+0{,}0141) = 8{,}77$ |
| $\infty$ | $10$ |

Mais de $8\times$ o hardware (de 8 para 64 núcleos) rende apenas $1{,}86\times$ a mais.

**3) Qual otimização vale mais?**
- A: acelera $30\%$ do tempo por $5\times$: $S = 1/(0{,}7+0{,}06) = 1{,}316$.
- B: acelera $60\%$ do tempo por $1{,}5\times$: $S = 1/(0{,}4+0{,}4) = 1{,}25$.
→ A é melhor, apesar de afetar menos código.

**4) Gustafson**, $\alpha = 0{,}1$, $N = 64$: $S = 64 - 0{,}1\times63 = 57{,}7$.

## Erros comuns
> [!warning] Cuidado
> - Usar $p$ como fração das **instruções** (deve ser fração do **tempo**).
> - Esquecer que o limite é $1/(1-p)$, independente de $s$.
> - Ignorar custos de sincronização e comunicação no paralelismo real.
> - Confundir Amdahl (problema fixo) com Gustafson (problema cresce).

## Dicas de prova
> [!question] Como cai
> Dado $p$ e $s$, calcule $S$; dado o $S$ desejado, ache $p$ mínimo (ex.: $S_{max}=4 \Rightarrow 1-p = 0{,}25 \Rightarrow p=0{,}75$).

## Resumo
$S = 1/((1-p)+p/s)$; a parte serial domina; Gustafson relativiza ao escalar o problema.

↩ [[MOC 07 - Desempenho]] · Próximo: [[Benchmarks]]
