---
titulo: "Multithreading e SMT"
aliases:
  - "SMT"
  - "Hyper-Threading"
  - "Multithreading simultâneo"
  - "Fine-grained multithreading"
tags:
  - "arquiteturadecomputadores"
  - "ilp"
tipo: "conceito"
nivel: "avancado"
criado: "2026-11-22"
relacionados:
  - "[[Processadores superescalares]]"
  - "[[Execução fora de ordem]]"
  - "[[MOC 15 - Multiprocessadores e Paralelismo]]"
---

# Multithreading e SMT

## Definição
**Multithreading em hardware** mantém o estado (PC e registradores) de **várias threads** no mesmo núcleo, para ocupar recursos ociosos quando uma thread espera (miss de cache, dependência). **SMT** (*Simultaneous Multithreading*) emite instruções de **várias threads no mesmo ciclo**.

## Como funciona
| Tipo | Como troca de thread |
|---|---|
| **Grão grosso** | Só em eventos longos (miss de cache) |
| **Grão fino** | A cada ciclo, alternando |
| **SMT** | Instruções de threads diferentes no **mesmo ciclo** em núcleo superescalar |

Cada thread tem seu próprio PC, mapa de renomeação e registradores arquiteturais; **compartilham** unidades funcionais, caches, preditores e janela de execução (cada thread vê uma fração). Exemplos: Intel **Hyper-Threading** (2 threads por núcleo, introduzido no Pentium 4 de 2002), AMD (SMT2), IBM POWER (até SMT8). Alguns projetos (como os Apple M-series) optam por **não** ter SMT.

```mermaid
flowchart LR
    T1["Thread 1"] --> N["Núcleo superescalar\n(unidades compartilhadas)"]
    T2["Thread 2"] --> N
    N --> OUT["IPC agregado maior"]
```

## Exemplo resolvido
Núcleo 4-way; uma thread sozinha: $IPC = 1{,}6$. Com 2 threads SMT: $IPC_{total} = 2{,}1$.

$$\text{Ganho de vazão} = \frac{2{,}1}{1{,}6} \approx 1{,}31\ (+31\%)$$

Cada thread passa a ter $IPC \approx 2{,}1/2 = 1{,}05$, ou seja, **$34\%$ mais lenta individualmente** ($1{,}05/1{,}6 = 0{,}656$). O ganho é de **vazão**, não de latência. Custo de área típico: pequeno (da ordem de poucos %); ganho típico: **20–30%**, não $2\times$.

## Erros comuns
> [!warning] Cuidado
> - Contar um núcleo com SMT2 como "dois núcleos": são **threads lógicas** que dividem recursos.
> - Esperar $2\times$ de desempenho.
> - Ignorar riscos de canal lateral entre threads que compartilham o núcleo.
> - Esquecer que cargas já saturadas (muito ILP) ganham pouco.

## Dicas de prova
> [!question] Como cai
> Diferenciar multithreading de grão fino, grosso e SMT; explicar por que o ganho é de vazão.

## Resumo
SMT preenche slots ociosos com instruções de outra thread; +20–30% de vazão, com cada thread um pouco mais lenta.

↩ [[MOC 09 - Paralelismo no Nível de Instrução]] · Próximo: [[Limites do ILP e regra de Pollack]]
