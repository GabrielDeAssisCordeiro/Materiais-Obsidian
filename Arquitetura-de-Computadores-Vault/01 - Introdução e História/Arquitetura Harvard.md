---
titulo: "Arquitetura Harvard"
aliases:
  - "Modelo Harvard"
  - "Harvard Mark I"
tags:
  - "arquiteturadecomputadores"
  - "introducao"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Arquitetura de von Neumann]]"
  - "[[von Neumann vs Harvard]]"
  - "[[Gargalo de von Neumann]]"
---

# Arquitetura Harvard

## Definição
Modelo com **memórias e barramentos separados para instruções e dados**. Nome vindo do Harvard Mark I (1944), que lia instruções de fita perfurada e guardava dados em contadores eletromecânicos.

## Como funciona
```mermaid
flowchart LR
    MI[("Memória de instruções")] <-->|barramento de instruções| CPU["CPU"]
    CPU <-->|barramento de dados| MD[("Memória de dados")]
```

- Busca de instrução e acesso a dados ocorrem **no mesmo ciclo**.
- As memórias podem ter larguras diferentes (ex.: instrução de 14 bits e dado de 8 bits).
- Uso típico: microcontroladores (AVR, PIC), DSPs e sistemas embarcados.

## Exemplo resolvido
Programa com $1\,000$ instruções, das quais $30\%$ fazem acesso a dado ($300$ acessos). Supondo $1$ acesso por ciclo por barramento:

- Harvard: acessos de instrução e dado são paralelos → $\approx 1\,000$ ciclos (limitado pelas instruções).
- Memória única: $1\,000 + 300 = 1\,300$ ciclos.
- Ganho de acesso: $\dfrac{1\,300}{1\,000} = 1{,}3\times$.

## Erros comuns
> [!warning] Cuidado
> - Achar que Harvard "puro" é o padrão em PCs. PCs e smartphones usam **Harvard modificada** ([[von Neumann vs Harvard]]).
> - Esquecer que, em Harvard pura, o programa não pode ser carregado como dado sem mecanismo especial.

## Dicas de prova
> [!question] Como cai
> "Vantagem de Harvard?" → acesso simultâneo a instruções e dados, maior largura de banda. "Desvantagem?" → mais pinos/barramentos, menos flexibilidade de uso da memória.

## Resumo
Duas memórias, dois barramentos, acessos paralelos. Mais largura de banda; comum em embarcados e nos níveis L1 de CPUs modernas.

↩ [[MOC 01 - Introdução e História]] · Próximo: [[von Neumann vs Harvard]]
