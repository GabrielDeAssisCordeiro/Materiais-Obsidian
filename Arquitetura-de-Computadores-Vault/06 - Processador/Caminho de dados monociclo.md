---
titulo: "Caminho de dados monociclo"
aliases:
  - "Single-cycle datapath"
  - "Monociclo"
  - "Caminho crítico"
tags:
  - "arquiteturadecomputadores"
  - "processador"
  - "riscv"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Unidade de controle e sinais de controle]]"
  - "[[Processador multiciclo]]"
  - "[[Latches e flip-flops]]"
---

# Caminho de dados monociclo

## Definição
Implementação em que **cada instrução executa em um único ciclo de clock**. O período de clock precisa acomodar a instrução mais lenta (o **caminho crítico**). É a base didática para entender [[MOC 08 - Pipeline]].

## Como funciona
Componentes: PC, somador PC+4, memória de instruções, banco de registradores (2 leituras, 1 escrita), gerador de imediatos, ULA, memória de dados, somador de desvio e multiplexadores.

```mermaid
flowchart LR
    PC --> IM["Mem. de instruções"] --> RF["Banco de registradores"]
    IM --> IMM[Gerador de imediato]
    RF -->|rs1| ULA
    RF -->|rs2| MUXB{{"MUX ALUSrc"}}
    IMM --> MUXB --> ULA
    ULA --> DM["Mem. de dados"] --> MUXW{{"MUX MemtoReg"}}
    ULA --> MUXW --> RF
    PC --> ADD4["PC+4"] --> MUXPC{{"MUX PCSrc"}} --> PC
    PC --> ADDB["PC+imm"] --> MUXPC
    IMM --> ADDB
```

Elementos de estado (PC, registradores, memórias) mudam apenas na **borda do clock**; o restante é lógica combinacional.

**Caminho crítico:** a instrução `lw` usa todos os blocos em sequência — IM, RF, ULA, DM, RF (escrita).

## Exemplo resolvido
Latências: memória de instruções/dados $200$ ps; leitura/escrita de registradores $100$ ps; ULA $200$ ps (demais desprezíveis).

| Instrução | Blocos | Tempo |
|---|---|---|
| R-type | IM + RF + ULA + RF | $200+100+200+100 = 600$ ps |
| `lw` | IM + RF + ULA + DM + RF | $200+100+200+200+100 = 800$ ps |
| `sw` | IM + RF + ULA + DM | $200+100+200+200 = 700$ ps |
| `beq` | IM + RF + ULA | $200+100+200 = 500$ ps |

Período do clock do monociclo $= 800$ ps → $f = 1/800\text{ ps} = 1{,}25$ GHz.

Mistura: $45\%$ R, $25\%$ `lw`, $10\%$ `sw`, $20\%$ `beq`. Se cada instrução gastasse só seu tempo: $0{,}45\cdot600+0{,}25\cdot800+0{,}1\cdot700+0{,}2\cdot500 = 640$ ps — $800/640 = 1{,}25\times$ mais rápido que o monociclo real. Mas isso exige clock variável (inviável); a solução prática é **dividir em estágios** e sobrepor ([[MOC 08 - Pipeline]]).

## Erros comuns
> [!warning] Cuidado
> - Dizer que o monociclo tem CPI = 1 e portanto é rápido: o **clock** é lento.
> - Esquecer que cada recurso (memória, ULA) é usado uma vez por ciclo, por isso há memórias de instruções e dados separadas e somadores extras.
> - Contar a escrita no banco de registradores como instantânea.

## Dicas de prova
> [!question] Como cai
> Dado o tempo dos blocos, identificar o caminho crítico e o período de clock do monociclo.

## Resumo
Monociclo: CPI = 1, período = tempo da instrução mais lenta (`lw`). Simples, mas ineficiente; motiva multiciclo e pipeline.

↩ [[MOC 06 - Processador]] · Próximo: [[Unidade de controle e sinais de controle]]
