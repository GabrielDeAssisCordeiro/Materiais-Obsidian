---
titulo: "MOC 17 - Projetos Práticos - Arquitetura de Computadores"
aliases:
  - "MOC 17"
  - "Projetos Práticos"
  - "17 - MOC Projetos Práticos"
tags:
  - "arquiteturadecomputadores"
  - "projetos"
tipo: "moc"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Home - Arquitetura de Computadores]]"
  - "[[MOC 16 - Arquiteturas Modernas]]"
  - "[[MOC 18 - Exercícios - Arquitetura de Computadores]]"
---

# MOC 17 - Projetos Práticos - Arquitetura de Computadores

> [!info] Objetivo
> Aplicar a teoria construindo ferramentas: **11 projetos** (10 obrigatórios + 1 extra), do mais simples ao mais complexo. Cada nota traz **objetivo, pré-requisitos, passo a passo, código completo, resultado esperado (saída real conferida) e desafio extra**.

## Os projetos

| # | Projeto | Nível | Tempo | Conceitos |
|---|---|---|---|---|
| 01 | [[Projeto 01 - Conversões e aritmética binária em Python]] | iniciante | 1–2 h | Bases, complemento de dois, flags, IEEE 754 |
| 02 | [[Projeto 02 - Somador completo em portas lógicas]] | iniciante | 1–2 h | Portas, somador completo, ripple-carry |
| 03 | [[Projeto 03 - ULA de 4 bits]] | intermediário | 2–3 h | ULA, flags Z N C V, SLT |
| 04 | [[Projeto 04 - Programas em assembly RISC-V]] | intermediário | 3–4 h | Laços, funções, recursão, pilha |
| 05 | [[Projeto 05 - Calculadora de desempenho e lei de Amdahl]] | intermediário | 1–2 h | $T=IC\times CPI/f$, CPI, Amdahl |
| 06 | [[Projeto 06 - Simulador de cache]] | intermediário | 2–3 h | Mapeamento, LRU, write-back, AMAT |
| 07 | [[Projeto 07 - Simulador de memória virtual com TLB]] | avançado | 3–4 h | Paginação, TLB, page fault, EAT |
| 08 | [[Projeto 08 - Simulador de pipeline e hazards]] | avançado | 3–4 h | Hazards, forwarding, CPI |
| 09 | [[Projeto 09 - Mini emulador de CPU RISC-V em Python]] | avançado | 6–10 h | Montador, decodificação, execução |
| 10 | [[Projeto 10 - Análise de benchmarks e comparação de processadores]] | intermediário | 2–3 h | GM, perf/W, energia, IPC |
| 11 | [[Projeto 11 - Simulador de preditores de desvios]] (extra) | avançado | 2–3 h | 1 bit, 2 bits, gshare |

## Roteiro e dependências

```mermaid
flowchart LR
    P1["01 Conversões"] --> P2["02 Somador"] --> P3["03 ULA"] --> P9["09 Mini emulador"]
    P1 --> P4["04 Assembly RISC-V"] --> P9
    P5["05 Desempenho"] --> P10["10 Benchmarks"]
    P6["06 Cache"] --> P9
    P7["07 Memória virtual"]
    P8["08 Pipeline"] --> P9
    P11["11 Preditores"] --> P8
    P6 --> P7
```

## Trilhas sugeridas
- **Iniciante:** 01 → 02 → 03 → 04.
- **Desempenho e memória:** 05 → 06 → 07 → 10.
- **Microarquitetura:** 04 → 08 → 11 → 09.
- **Portfólio completo:** todos, na ordem numérica, publicando cada um em um repositório com README, testes e as saídas.

## Como trabalhar
> [!tip] Método
> 1. Leia as notas de teoria indicadas em **Pré-requisitos**.
> 2. Escreva o código **sem copiar**; compare com o código da nota.
> 3. Confira com o **Resultado esperado** e com os exemplos resolvidos do vault.
> 4. Faça pelo menos **um** item do **Desafio extra**.
> 5. Escreva um relatório curto: o que aprendi, o que errei, o que mediria a seguir.

> [!info] Execução
> Todos os códigos foram executados e as saídas coladas nas notas. Requisitos: **Python 3** (sem bibliotecas externas); para o Projeto 04, um simulador RISC-V (RARS, Venus ou Ripes — [[Ferramentas para praticar assembly]]).

Exercícios relacionados: [[MOC 18 - Exercícios - Arquitetura de Computadores]]

↩ [[Home - Arquitetura de Computadores]] · ⬅ [[MOC 16 - Arquiteturas Modernas]] · ➡ [[MOC 18 - Exercícios - Arquitetura de Computadores]]
