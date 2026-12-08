---
titulo: "Otimizações de cache"
aliases:
  - "Blocking"
  - "Tiling"
  - "Cache vítima"
  - "Non-blocking cache"
  - "Tamanho de bloco"
tags:
  - "arquiteturadecomputadores"
  - "cache"
  - "desempenho"
tipo: "conceito"
nivel: "avancado"
criado: "2026-11-22"
relacionados:
  - "[[Tipos de faltas de cache]]"
  - "[[Princípio da localidade]]"
  - "[[AMAT e caches multinível]]"
  - "[[Cache e Localidade de Dados]]"
---

# Otimizações de cache

## Definição
Técnicas de hardware e software para reduzir $AMAT = t_{acerto}+m\cdot t_{pen}$ atacando seus três termos.

## Como funciona
| Alvo | Técnica |
|---|---|
| Reduzir $m$ | Blocos maiores (até certo ponto), mais associatividade, **prefetch**, **cache vítima**, **blocking/tiling** (software) |
| Reduzir $t_{pen}$ | Cache multinível, **critical word first** / early restart, **caches não bloqueantes** (*hit/miss under miss*, MSHR), prioridade de leitura sobre escrita |
| Reduzir $t_{acerto}$ | Caches pequenas e simples, **predição de via**, VIPT |

- **Prefetch**: hardware (próxima linha, passo constante) ou software (`__builtin_prefetch`) traz dados antes do uso.
- **Cache vítima**: pequeno buffer totalmente associativo com blocos recém-expulsos; recupera faltas de conflito.
- **Blocking/tiling**: reordena laços para reutilizar blocos enquanto estão na cache.

```mermaid
flowchart TB
    A["AMAT = t_acerto + m × t_pen"] --> B["↓ m: bloco, assoc., prefetch, tiling"]
    A --> C["↓ t_pen: L2/L3, critical word first, não bloqueante"]
    A --> D["↓ t_acerto: cache pequena/simples, predição de via"]
```

## Exemplo resolvido
**1) Tamanho do bloco** (valores hipotéticos; penalidade $=80+B/8$ ciclos, $t_{acerto}=1$):

| Bloco | $m$ | $t_{pen}$ | $AMAT = 1+m\cdot t_{pen}$ |
|---|---|---|---|
| 16 B | 7,0% | 82 | 6,74 |
| 32 B | 5,0% | 84 | 5,20 |
| **64 B** | **4,0%** | **88** | **4,52** |
| 128 B | 4,5% | 96 | 5,32 |

Blocos maiores exploram localidade espacial, mas reduzem o número de linhas (mais conflitos) e aumentam a penalidade → há um **ótimo** (aqui 64 B).

**2) Tiling** em multiplicação de matrizes $N\times N$ de `double` com cache de $32$ KiB: três blocos $B\times B$ devem caber: $3B^2\times8 \le 32\,768 \Rightarrow B \le 36{,}9$ → usar $B=32$ ($24$ KiB).
```c
for (ii = 0; ii < N; ii += B)
  for (jj = 0; jj < N; jj += B)
    for (kk = 0; kk < N; kk += B)
      for (i = ii; i < ii+B; i++)
        for (j = jj; j < jj+B; j++)
          for (k = kk; k < kk+B; k++)
            C[i][j] += A[i][k] * B_[k][j];
```
Cada elemento carregado é reutilizado $\approx B=32$ vezes enquanto está na cache, reduzindo drasticamente o tráfego à memória.

## Erros comuns
> [!warning] Cuidado
> - Escolher $B$ sem considerar o tamanho da cache e a associatividade.
> - Prefetch excessivo: polui a cache e desperdiça banda.
> - Achar que cache maior é sempre melhor: aumenta $t_{acerto}$.

## Dicas de prova
> [!question] Como cai
> Associar cada técnica ao termo do AMAT que melhora; calcular o bloco ótimo por AMAT.

## Resumo
Atacar $m$, $t_{pen}$ ou $t_{acerto}$: blocos adequados, associatividade, prefetch, cache vítima, tiling, não bloqueante.

## Veja também

- [[Cache e Localidade de Dados]]

↩ [[MOC 11 - Memória Cache]] · Próximo: [[Exemplo de simulação de cache]]
