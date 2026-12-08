---
titulo: "Visão geral da CPU"
aliases:
  - "CPU"
  - "Unidade central de processamento"
  - "Registradores internos"
  - "PC"
  - "MAR"
  - "MDR"
tags:
  - "arquiteturadecomputadores"
  - "processador"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Componentes básicos de um computador]]"
  - "[[Unidade Lógica e Aritmética - ULA]]"
  - "[[Registradores e contadores]]"
---

# Visão geral da CPU

## Definição
A **CPU** executa o programa buscando instruções na memória, decodificando-as e operando sobre dados. Divide-se em **caminho de dados** (onde os dados fluem e são transformados) e **unidade de controle** (que comanda o caminho de dados).

## Como funciona
Blocos principais:

| Bloco | Função |
|---|---|
| **PC** (*program counter*) | Endereço da próxima instrução |
| **IR** (*instruction register*) | Guarda a instrução em execução (em implementações multiciclo) |
| **Banco de registradores** | Operandos e resultados (RISC-V: 32 × 32 bits) |
| **ULA** | Operações aritméticas e lógicas, cálculo de endereços e comparações |
| **MAR / MDR** | Endereço e dado da memória (conceitual) |
| **Gerador de imediatos** | Extrai e estende o imediato da instrução |
| **Unidade de controle** | Gera os sinais que comandam multiplexadores, ULA e memória |
| **Caches L1 (I e D)** | Fornecem instruções e dados rapidamente |

```mermaid
flowchart LR
    MEM[("Memória / Caches")] <--> DP
    subgraph CPU
        UC[Unidade de controle] -- sinais de controle --> DP
        subgraph DP["Caminho de dados"]
            PC --> RF[Banco de registradores] --> ULA
        end
        DP -- opcode, flags --> UC
    end
```

> [!tip] Visão de programador × visão de projetista
> O programador vê registradores e instruções (ISA). O projetista vê multiplexadores, somadores, registradores de pipeline e sinais de controle (microarquitetura).

## Exemplo resolvido
Estado inicial: `PC = 0x1000`, memória em `0x1000` contém `0x007302B3` (`add x5, x6, x7`), `x6 = 10`, `x7 = 32`.
1. IR ← MEM[`0x1000`] = `0x007302B3`; PC ← `0x1004`.
2. Decodifica: opcode `0110011` → R-type, `rs1=x6`, `rs2=x7`, `rd=x5`.
3. ULA: $10 + 32 = 42$.
4. `x5 ← 42`.

## Erros comuns
> [!warning] Cuidado
> - Achar que o PC guarda a instrução: guarda o **endereço**.
> - Confundir "CPU" com "chip": o chip contém vários núcleos, caches e controladores.
> - Dizer que a ULA acessa a memória: quem acessa são os caminhos de busca e de `load/store`; a ULA apenas calcula o endereço.

## Dicas de prova
> [!question] Como cai
> Diferenciar caminho de dados e unidade de controle; dizer qual bloco incrementa o PC (somador dedicado, não a ULA principal).

## Resumo
CPU = caminho de dados (PC, registradores, ULA, imediatos) + controle. O PC aponta a próxima instrução; o controle define o que cada bloco faz.

↩ [[MOC 06 - Processador]] · Próximo: [[Ciclo busca-decodificação-execução]]
