---
titulo: "Limites do ILP e regra de Pollack"
aliases:
  - "Limites do ILP"
  - "Regra de Pollack"
  - "Pollack's rule"
  - "Retornos decrescentes"
tags:
  - "arquiteturadecomputadores"
  - "ilp"
  - "desempenho"
  - "paralelismo"
tipo: "conceito"
nivel: "avancado"
criado: "2026-11-22"
relacionados:
  - "[[Fim da escala de Dennard]]"
  - "[[Lei de Amdahl]]"
  - "[[MOC 15 - Multiprocessadores e Paralelismo]]"
---

# Limites do ILP e regra de Pollack

## Definição
O ILP extraível por hardware tem **retornos decrescentes**. A **regra de Pollack** (Fred Pollack, Intel) estima que o desempenho de um núcleo cresce **aproximadamente com a raiz quadrada da sua complexidade (área)**:

$$\text{Desempenho} \propto \sqrt{\text{Área}}$$

## Como funciona
Fatores que limitam o ILP e o IPC de um único núcleo:
- **Dependências verdadeiras** (caminho crítico) e **desvios** mal previstos.
- **Latência de memória** ([[Gargalo de von Neumann]]): faltas de cache longas.
- **Janela de instruções** (ROB, estações): crescem em área e energia, com ganho cada vez menor.
- **Energia e calor** ([[Fim da escala de Dennard]]): estruturas grandes e especulação desperdiçam energia.

Consequência histórica (≈2005): em vez de núcleos cada vez maiores, adicionar **vários núcleos** e **aceleradores**; o desempenho passa a depender de **paralelismo de threads** e de dados ([[MOC 15 - Multiprocessadores e Paralelismo]]).

```mermaid
flowchart LR
    ILP["Mais ILP por núcleo"] -->|retornos decrescentes| P["Limites: dependências, memória, potência"] --> M["Multicore + aceleradores + SIMD"]
```

## Exemplo resolvido
Orçamento de área $4A$:
- **1 núcleo grande** com $4\times$ a área: desempenho $\propto \sqrt4 = 2$ (por thread).
- **4 núcleos pequenos** (área $A$ cada): $4\times$ o desempenho de um núcleo pequeno em **vazão**, se houver paralelismo.

Com carga totalmente paralela: $4$ vs $2$ → **dobro** de vazão. Com $p = 0{,}5$ de paralelismo (Amdahl): $S(4) = 1/(0{,}5+0{,}125) = 1{,}6$ sobre um núcleo pequeno; o núcleo grande entrega $2$ → vence. A resposta depende da fração paralela ($p$): por isso há CPUs **heterogêneas** (núcleos grandes + pequenos).

Aumento de $\times\sqrt2 \approx 1{,}41$ no desempenho exige $\times2$ de área.

## Erros comuns
> [!warning] Cuidado
> - Tratar a regra de Pollack como lei exata: é uma **heurística empírica**.
> - Concluir que "ILP acabou": ainda é essencial, mas não escala sozinho.
> - Esquecer Amdahl ao trocar um núcleo grande por vários pequenos.

## Dicas de prova
> [!question] Como cai
> "Por que a indústria migrou para multicore?" → limites de ILP + potência/calor + retornos decrescentes de núcleos maiores.

## Resumo
ILP tem retornos decrescentes ($\text{perf} \propto \sqrt{\text{área}}$); potência e memória limitam; a saída foi paralelismo de threads, núcleos heterogêneos e aceleradores.

↩ [[MOC 09 - Paralelismo no Nível de Instrução]] · Próxima pasta: [[MOC 10 - Hierarquia de Memória]]
