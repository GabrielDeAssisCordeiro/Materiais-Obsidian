---
titulo: "Máquinas de estados finitos"
aliases:
  - "FSM"
  - "Moore"
  - "Mealy"
  - "Diagrama de estados"
tags:
  - "arquiteturadecomputadores"
  - "logica-digital"
  - "processador"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Latches e flip-flops]]"
  - "[[Registradores e contadores]]"
  - "[[MOC 06 - Processador]]"
---

# Máquinas de estados finitos

## Definição
Modelo de circuito sequencial com um conjunto finito de **estados**, **transições** (dependentes das entradas) e **saídas**.
- **Moore**: saída depende **só do estado**.
- **Mealy**: saída depende do **estado e da entrada** (reage mais cedo, pode ter *glitches*).

## Como funciona
Estrutura: registrador de estado ($\lceil\log_2 N\rceil$ flip-flops para $N$ estados) + lógica de próximo estado + lógica de saída. Projeto: diagrama de estados → tabela de transição → codificação dos estados → equações → circuito.

A **unidade de controle** do processador é uma FSM ([[MOC 06 - Processador]]).

## Exemplo resolvido
**Detector da sequência `101` com sobreposição (Moore).**

```mermaid
stateDiagram-v2
    [*] --> S0
    S0 --> S0: 0
    S0 --> S1: 1
    S1 --> S2: 0
    S1 --> S1: 1
    S2 --> S0: 0
    S2 --> S3: 1
    S3 --> S2: 0
    S3 --> S1: 1
```
Saída $=1$ somente em S3. Significados: S0 = nada; S1 = viu `1`; S2 = viu `10`; S3 = viu `101`.

Entrada `1 0 1 0 1 1`:

| Entrada | Estado após | Saída |
|---|---|---|
| (início) | S0 | 0 |
| 1 | S1 | 0 |
| 0 | S2 | 0 |
| 1 | S3 | **1** |
| 0 | S2 | 0 |
| 1 | S3 | **1** |
| 1 | S1 | 0 |

Duas ocorrências sobrepostas (bits 1–3 e 3–5). 4 estados → **2 flip-flops**; codificação ex.: S0=00, S1=01, S2=10, S3=11.

## Erros comuns
> [!warning] Cuidado
> - Esquecer transições para **todas** as entradas em **todos** os estados.
> - Não tratar a sobreposição (de S3 com entrada 0 vai para S2, não S0).
> - Confundir Moore e Mealy: em Moore a saída está no estado.

## Dicas de prova
> [!question] Como cai
> Desenhar o diagrama para uma sequência dada e informar o número de flip-flops.

## Resumo
FSM = estado + próximo estado + saída; Moore (saída no estado) e Mealy (saída na transição); $N$ estados → $\lceil\log_2N\rceil$ FFs.

↩ [[MOC 03 - Lógica Digital]] · Próximo: [[Unidade Lógica e Aritmética - ULA]]
