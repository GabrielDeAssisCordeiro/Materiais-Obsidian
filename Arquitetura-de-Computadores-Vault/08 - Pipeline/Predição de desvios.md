---
titulo: "Predição de desvios"
aliases:
  - "Branch prediction"
  - "Preditor de 2 bits"
  - "BTB"
  - "gshare"
  - "TAGE"
  - "Return address stack"
tags:
  - "arquiteturadecomputadores"
  - "pipeline"
  - "desempenho"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Hazards de controle]]"
  - "[[Execução especulativa]]"
  - "[[Desempenho do pipeline]]"
---

# Predição de desvios

## Definição
Técnicas que **adivinham** o resultado (tomado/não-tomado) e o **alvo** de um desvio antes de sua resolução, permitindo buscar instruções especulativamente.

## Como funciona
**Estática:** sempre não-tomado; ou *BTFN* (para trás tomado, para frente não-tomado — laços tendem a voltar).

**Dinâmica:** usa histórico.
- **1 bit:** repete o último resultado.
- **2 bits (contador saturante):** 4 estados; só inverte a previsão após **dois** erros seguidos.

```mermaid
stateDiagram-v2
    direction LR
    NF: 00 Fortemente NT
    NT: 01 Fracamente NT
    TF: 10 Fracamente T
    TT: 11 Fortemente T
    NF --> NT: T
    NT --> TF: T
    TF --> TT: T
    TT --> TT: T
    NT --> NF: NT
    TF --> NT: NT
    TT --> TF: NT
    NF --> NF: NT
```
Prevê **tomado** nos estados 10 e 11.

- **BTB** (*Branch Target Buffer*): cache indexada pelo PC que guarda o **alvo** (e o histórico) para saber o próximo PC já no estágio IF.
- **Preditores correlacionados** (ex.: **gshare** — índice $=PC \oplus$ histórico global) usam o comportamento de desvios recentes.
- **Torneio / TAGE / perceptron:** combinam vários preditores; acertos acima de $95\%$ em muitos programas.
- **RAS** (*return address stack*): prevê o alvo de `ret`.

## Exemplo resolvido
Laço com desvio no final: **tomado 9 vezes e não-tomado 1** (10 iterações), executado repetidamente.

| Preditor | Erros por execução do laço | Acerto |
|---|---|---|
| 1 bit | 2 (primeira iteração, pois o estado ficou "não-tomado" da saída anterior; e a saída) | $8/10 = 80\%$ |
| 2 bits | 1 (apenas a saída) | $9/10 = 90\%$ |

Traço do 2 bits em regime (estado inicial 11): iterações 1–9 → permanece em 11, acerta; iteração 10 (NT): prevê T → erro, vai a 10; na próxima execução, estado 10 ainda prevê T → acerta e volta a 11.

**Custo de erro em pipeline profundo:** $20\%$ desvios, penalidade de $15$ ciclos:
- Acurácia $95\%$: $CPI = 1+0{,}20\times0{,}05\times15 = 1{,}15$.
- Acurácia $90\%$: $CPI = 1+0{,}20\times0{,}10\times15 = 1{,}30$ ($13\%$ pior).

## Erros comuns
> [!warning] Cuidado
> - Confundir **predição de direção** (tomado?) com **predição de alvo** (para onde?).
> - Achar que o 2 bits sempre supera o 1 bit: em padrões alternados (T,NT,T,NT) pode ir pior.
> - Ignorar o custo de energia e a vulnerabilidade a ataques de canal lateral da especulação.

## Dicas de prova
> [!question] Como cai
> Simular um contador de 2 bits para uma sequência de desvios e dar a taxa de acerto.

## Resumo
Predição dinâmica (2 bits, BTB, correlação) alcança 90–99%; cada erro custa a profundidade do pipeline.

↩ [[MOC 08 - Pipeline]] · Próximo: [[Desempenho do pipeline]]
