---
titulo: "Arquitetura de von Neumann"
aliases:
  - "Modelo de von Neumann"
  - "Programa armazenado"
  - "Máquina de von Neumann"
tags:
  - "arquiteturadecomputadores"
  - "introducao"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Arquitetura Harvard]]"
  - "[[von Neumann vs Harvard]]"
  - "[[Gargalo de von Neumann]]"
---

# Arquitetura de von Neumann

## Definição
Modelo descrito por John von Neumann no relatório sobre o EDVAC (1945). Ideia central: **instruções e dados ficam na mesma memória**, endereçada de forma uniforme (**conceito de programa armazenado**). A CPU busca e executa instruções sequencialmente, guiada pelo **contador de programa (PC)**.

## Como funciona
Componentes: memória única, ULA, unidade de controle, registradores (acumulador, PC, IR, MAR, MDR) e E/S.

```mermaid
flowchart LR
    CPU["CPU\n(UC + ULA + registradores)"] <-->|"único barramento\nendereços + dados"| MEM[("Memória única\ninstruções + dados")]
    CPU <--> ES[E/S]
```

Ciclo básico:
```mermaid
flowchart LR
    B["Busca\nIR ← MEM[PC]"] --> D[Decodifica] --> E[Executa] --> P["Atualiza PC\n(PC ← PC + 4 ou desvio)"] --> B
```

Consequências do modelo:
- Programas podem ser tratados como dados (compiladores, carregadores, código auto-modificável).
- Um mesmo barramento é compartilhado por instruções e dados → ver [[Gargalo de von Neumann]].

## Exemplo resolvido
Programa em memória a partir do endereço $1000$ (instruções de 4 bytes):

| Endereço | Conteúdo |
|---|---|
| 1000 | `LOAD R1, [2000]` |
| 1004 | `ADD R1, R1, #5` |
| 1008 | `STORE R1, [2000]` |
| 2000 | dado $= 10$ |

Execução: PC $=1000$ → busca; PC $\leftarrow 1004$ → busca; PC $\leftarrow 1008$ → busca. Dado em 2000 passa de $10$ para $15$. Acessos à memória: $3$ instruções $+ 2$ dados $= 5$, todos pelo mesmo barramento (sequenciais).

## Erros comuns
> [!warning] Cuidado
> - Achar que "von Neumann" significa "sequencial" apenas: o modelo é sobre **memória unificada**; a execução fora de ordem moderna continua compatível com a ISA.
> - Confundir **PC** (contador de programa) com "computador pessoal".
> - Dizer que memória única implica que não há proteção entre código e dados: sistemas modernos usam proteção por página (ex.: bit NX).

## Dicas de prova
> [!question] Como cai
> "Qual característica distingue von Neumann de Harvard?" → memória e barramento **únicos** para instruções e dados.

## Resumo
Programa armazenado + memória única + ciclo busca-decodifica-executa. Simples e flexível, mas com limite de largura de banda.

↩ [[MOC 01 - Introdução e História]] · Próximo: [[Arquitetura Harvard]] · Aprofundar em [[MOC 06 - Processador]]
