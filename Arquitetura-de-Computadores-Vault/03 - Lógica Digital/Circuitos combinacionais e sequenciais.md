---
titulo: "Circuitos combinacionais e sequenciais"
aliases:
  - "Combinacional"
  - "Sequencial"
  - "Lógica combinacional"
  - "Lógica sequencial"
tags:
  - "arquiteturadecomputadores"
  - "logica-digital"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Multiplexadores e decodificadores]]"
  - "[[Latches e flip-flops]]"
  - "[[Máquinas de estados finitos]]"
---

# Circuitos combinacionais e sequenciais

## Definição
- **Combinacional**: saída depende **apenas das entradas atuais** (sem memória). Ex.: somador, MUX, decodificador, ULA.
- **Sequencial**: saída depende das entradas **e do estado armazenado** (tem memória). Ex.: flip-flop, registrador, contador, FSM.

## Como funciona
```mermaid
flowchart LR
    IN[Entradas] --> CL[Lógica combinacional]
    CL --> OUT[Saídas]
    CL --> NS[Próximo estado]
    NS --> REG["Registrador de estado\n(flip-flops + clock)"]
    REG -->|estado atual| CL
```

Um circuito sequencial **síncrono** = lógica combinacional + registradores atualizados na borda do clock. O processador é exatamente isso: caminho de dados combinacional entre registradores.

| Característica | Combinacional | Sequencial |
|---|---|---|
| Memória | Não | Sim |
| Realimentação | Não | Sim (via registrador) |
| Clock | Não | Normalmente sim |
| Descrição | Tabela-verdade | Tabela de estados |

## Exemplo resolvido
Um somador de 4 bits é combinacional: para $A=0101$, $B=0011$ a saída $=1000$ sempre, em qualquer instante. Um **acumulador** (somador + registrador realimentado) é sequencial: com entrada 3 repetida, as saídas são $3, 6, 9, 12,\dots$ — dependem do histórico.

## Erros comuns
> [!warning] Cuidado
> - Dizer que "tem fios de volta" = sequencial: laços sem registrador criam instabilidade; o estado deve ser guardado em elementos de memória.
> - Chamar um MUX de sequencial por ter entrada de seleção: é combinacional.

## Dicas de prova
> [!question] Como cai
> Classificar circuitos: decodificador (comb.), contador (seq.), registrador (seq.), somador (comb.).

## Resumo
Combinacional = função pura das entradas; sequencial = entradas + estado, sincronizado por clock.

↩ [[MOC 03 - Lógica Digital]] · Próximo: [[Multiplexadores e decodificadores]]
