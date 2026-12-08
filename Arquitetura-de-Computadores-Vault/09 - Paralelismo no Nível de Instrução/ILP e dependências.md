---
titulo: "ILP e dependências"
aliases:
  - "Instruction-Level Parallelism"
  - "Dependências de dados"
  - "de nome e de controle"
tags:
  - "arquiteturadecomputadores"
  - "ilp"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Hazards de dados]]"
  - "[[Renomeação de registradores]]"
  - "[[Processadores superescalares]]"
---

# ILP e dependências

## Definição
**ILP** (*Instruction-Level Parallelism*) é a quantidade de instruções de um programa que podem ser executadas **simultaneamente** sem violar a semântica. É limitada por **dependências**:
- **De dados (RAW)**: verdadeiras; definem o **caminho crítico**.
- **De nome (WAR, WAW)**: reuso do mesmo registrador; eliminável por [[Renomeação de registradores]].
- **De controle**: instruções dependem do resultado de desvios.

## Como funciona
Represente o trecho como um **grafo de dependências**; o ILP máximo (recursos ilimitados, latência 1) é

$$ILP = \frac{\text{número de instruções}}{\text{comprimento do caminho crítico (em ciclos)}}$$

```mermaid
flowchart LR
    I1["1: add x1,x2,x3"] --> I2["2: sub x4,x1,x5"] --> I4["4: or x9,x4,x6"]
    I3["3: and x6,x7,x8"] --> I4
```

## Exemplo resolvido
```
1: add x1, x2, x3
2: sub x4, x1, x5     # RAW com 1
3: and x6, x7, x8     # independente
4: or  x9, x4, x6     # RAW com 2 e 3
```
- Nível 1: {1, 3}; nível 2: {2}; nível 3: {4}.
- Caminho crítico: $1\to2\to4 = 3$ ciclos.
- $ILP = 4/3 \approx 1{,}33$.

**Dependências de nome:**
```
add x1, x2, x3
sub x4, x1, x5     # lê x1 (RAW com a 1ª)
add x1, x6, x7     # WAR com a 2ª (escreve x1 que a 2ª lê); WAW com a 1ª
```
A 3ª só "depende" por usar o nome `x1`. Renomeando (`x1 → p12`), ela pode executar em paralelo com as demais.

Programas típicos têm ILP de 1,5 a 3 em janelas curtas; códigos numéricos regulares podem chegar bem mais.

## Erros comuns
> [!warning] Cuidado
> - Tratar WAR/WAW como dependências verdadeiras (são **falsas**, só de nome).
> - Esquecer que latências maiores que 1 alongam o caminho crítico.
> - Confundir ILP (instruções do mesmo fluxo) com paralelismo de threads.

## Dicas de prova
> [!question] Como cai
> Dado um trecho, classifique as dependências e calcule o ILP pelo caminho crítico.

## Resumo
ILP = instruções ÷ caminho crítico; só RAW e controle são dependências verdadeiras.

↩ [[MOC 09 - Paralelismo no Nível de Instrução]] · Próximo: [[Processadores superescalares]]
