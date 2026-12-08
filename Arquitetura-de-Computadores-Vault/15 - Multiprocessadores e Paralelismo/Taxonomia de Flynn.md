---
titulo: "Taxonomia de Flynn"
aliases:
  - "Flynn"
  - "SISD"
  - "MISD"
  - "MIMD"
  - "SPMD"
  - "Classificação de arquiteturas paralelas"
tags:
  - "arquiteturadecomputadores"
  - "paralelismo"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[SIMD e processamento vetorial]]"
  - "[[Multicore, SMP e NUMA]]"
  - "[[GPUs]]"
---

# Taxonomia de Flynn

## Definição
Classificação de **Michael Flynn (1966)** pelo número de **fluxos de instruções** e de **fluxos de dados**.

## Como funciona
| Classe | Instruções | Dados | Exemplo |
|---|---|---|---|
| **SISD** | 1 | 1 | CPU escalar sequencial clássica |
| **SIMD** | 1 | vários | Unidades vetoriais (AVX, NEON, RVV), GPUs (por warp) |
| **MISD** | vários | 1 | Raro (tolerância a falhas redundante) |
| **MIMD** | vários | vários | Multicore, clusters, servidores |

Variantes: **SPMD** (*single program, multiple data*): o mesmo programa em muitos processos/threads com dados diferentes (MPI, CUDA); **SIMT** (*single instruction, multiple threads*): modelo das GPUs ([[GPUs]]).

```mermaid
flowchart TB
    F["Flynn"] --> SISD & SIMD & MISD & MIMD
    SIMD --> V["Vetorial / GPU"]
    MIMD --> MC["Multicore / cluster"]
```

## Exemplo resolvido
Somar dois vetores de $1\,024$ elementos (idealmente):
- **SISD**: $1\,024$ iterações.
- **SIMD** de 8 vias (AVX2, `float`): $1\,024/8=128$ iterações.
- **MIMD** com 4 núcleos (256 elementos cada): $256$ iterações por núcleo (em paralelo).
- **SIMD + MIMD**: $4\times8 = 32$ elementos por passo → $1\,024/32 = 32$ iterações por núcleo → speedup ideal de $32\times$ sobre o SISD.

(O ganho real é limitado por memória e overhead — ver [[Desempenho paralelo e modelo Roofline]].)

## Erros comuns
> [!warning] Cuidado
> - Classificar um multicore como SIMD: cada núcleo tem seu próprio fluxo de instruções (MIMD).
> - Achar que uma CPU superescalar é MIMD: executa **um** fluxo de instruções (SISD, com ILP).
> - Confundir SIMD (uma instrução, vários dados) com SMT (várias threads).

## Dicas de prova
> [!question] Como cai
> Classificar: CPU de 8 núcleos (MIMD), instrução AVX (SIMD), GPU (SIMD/SIMT).

## Resumo
Flynn: SISD, SIMD, MISD, MIMD; paralelismo de dados (SIMD) × de tarefas/threads (MIMD).

↩ [[MOC 15 - Multiprocessadores e Paralelismo]] · Próximo: [[Multicore, SMP e NUMA]]
