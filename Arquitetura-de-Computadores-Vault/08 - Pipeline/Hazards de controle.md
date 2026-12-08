---
titulo: "Hazards de controle"
aliases:
  - "Control hazard"
  - "Penalidade de desvio"
  - "Branch penalty"
  - "Delayed branch"
tags:
  - "arquiteturadecomputadores"
  - "pipeline"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Predição de desvios]]"
  - "[[Desvios e laços em RISC-V]]"
  - "[[Desempenho do pipeline]]"
---

# Hazards de controle

## Definição
**Hazard de controle**: o pipeline não sabe qual será a próxima instrução porque um **desvio** ainda não foi resolvido. Instruções buscadas depois do desvio podem estar no caminho errado.

## Como funciona
Se o desvio é resolvido no estágio **EX**, as 2 instruções seguintes (em IF e ID) podem estar erradas → **penalidade de 2 ciclos**. Antecipar a resolução para **ID** (comparador dedicado + forwarding) reduz para **1 ciclo**.

| Estratégia | Ideia | Penalidade |
|---|---|---|
| Stall | Para até resolver | Sempre (2 ciclos) |
| Predizer **não-tomado** | Continua sequencialmente; descarta se tomado | Só se tomado |
| Predizer **tomado** | Busca o alvo | Só se não-tomado (precisa do alvo cedo) |
| **Desvio atrasado** (*delayed branch*) | Executa a instrução depois do desvio sempre | Preenche com instrução útil |
| **Predição dinâmica** | Histórico decide | Só em erros ([[Predição de desvios]]) |

Ao detectar erro: **flush** (descarte) das instruções erradas — transformadas em bolhas.

```mermaid
flowchart LR
    B["beq em EX"] -->|tomado e previsto não-tomado| F["flush IF e ID\nPC ← alvo"]
    B -->|previsão correta| OK[segue]
```

## Exemplo resolvido
$20\%$ das instruções são desvios, $60\%$ deles tomados; resolução em EX (penalidade 2):

| Estratégia | CPI |
|---|---|
| Stall sempre | $1+0{,}20\times2 = 1{,}40$ |
| Predizer não-tomado | $1+0{,}20\times0{,}60\times2 = 1{,}24$ |
| Preditor $90\%$ de acerto | $1+0{,}20\times0{,}10\times2 = 1{,}04$ |

Resolver o desvio em ID (penalidade 1) com preditor de 90%: $1+0{,}20\times0{,}10\times1 = 1{,}02$.

## Erros comuns
> [!warning] Cuidado
> - Esquecer o **flush** das instruções erradas (elas poderiam escrever em registradores/memória).
> - Contar a penalidade em instruções; é em **ciclos** (em pipelines largos, muitas instruções perdidas por ciclo).
> - Esquecer que `jal`/`jalr` também alteram o fluxo.

## Dicas de prova
> [!question] Como cai
> Calcular o CPI com penalidade de desvio para diferentes estratégias e frequências.

## Resumo
Desvios criam incerteza sobre o PC; penalidade = estágios até a resolução; predição e antecipação da resolução reduzem o custo.

↩ [[MOC 08 - Pipeline]] · Próximo: [[Predição de desvios]]
