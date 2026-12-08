---
titulo: "von Neumann vs Harvard"
aliases:
  - "Harvard modificada"
  - "Comparação von Neumann Harvard"
tags:
  - "arquiteturadecomputadores"
  - "introducao"
  - "comparacao"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Arquitetura de von Neumann]]"
  - "[[Arquitetura Harvard]]"
  - "[[Gargalo de von Neumann]]"
  - "[[MOC 11 - Memória Cache]]"
---

# von Neumann vs Harvard

## Definição
Comparação entre os dois modelos de organização de memória e a solução híbrida usada hoje: **Harvard modificada**.

## Como funciona

| Critério | von Neumann | Harvard | Harvard modificada |
|---|---|---|---|
| Memória de instruções e dados | Única | Separadas | Separadas nas caches L1; unificada na RAM |
| Barramentos | Um | Dois | Dois até L1, um depois |
| Acesso simultâneo | Não | Sim | Sim (L1) |
| Flexibilidade (carregar programas) | Alta | Baixa | Alta |
| Uso típico | Modelo conceitual, memória principal | AVR, PIC, DSPs | x86, ARM, RISC-V de aplicações |

```mermaid
flowchart TB
    CPU --> L1I["L1 Cache de instruções"]
    CPU --> L1D["L1 Cache de dados"]
    L1I --> L2[Cache L2 unificada]
    L1D --> L2
    L2 --> RAM[("Memória principal única")]
```

> [!tip] Por que funciona
> O programador vê um espaço de endereçamento único (von Neumann), mas o hardware separa instruções e dados onde o gargalo é maior: perto da CPU.

## Exemplo resolvido
CPU com IPC ideal $=1$ e $40\%$ das instruções acessando dados. Em $10^{6}$ instruções:

- Memória única, 1 acesso/ciclo: $10^6 + 0{,}4\times 10^6 = 1{,}4\times 10^6$ ciclos.
- L1 separada (acessos paralelos, sem faltas): $\max(10^6,\,0{,}4\times 10^6) = 10^6$ ciclos.
- Speedup: $\dfrac{1{,}4\times 10^6}{10^6} = 1{,}4$.

## Erros comuns
> [!warning] Cuidado
> - Dizer que x86 ou ARM são "von Neumann puros" ou "Harvard puros": ambos são **híbridos**.
> - Esquecer que a RAM continua unificada: código e dados disputam a mesma memória principal.

## Dicas de prova
> [!question] Como cai
> "Qual arquitetura os processadores modernos de uso geral implementam?" → Harvard modificada (visão de von Neumann + L1 separada).

## Resumo
von Neumann = unificada, flexível, gargalo. Harvard = separada, rápida, rígida. Moderno = híbrido.

↩ [[MOC 01 - Introdução e História]] · Próximo: [[Gargalo de von Neumann]]
