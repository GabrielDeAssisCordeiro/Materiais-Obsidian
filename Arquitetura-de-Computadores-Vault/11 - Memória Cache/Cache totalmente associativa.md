---
titulo: "Cache totalmente associativa"
aliases:
  - "Fully associative"
  - "Associatividade total"
  - "CAM"
tags:
  - "arquiteturadecomputadores"
  - "cache"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Cache de mapeamento direto]]"
  - "[[Cache associativa por conjunto]]"
  - "[[MOC 12 - Memória Virtual]]"
---

# Cache totalmente associativa

## Definição
Um bloco pode ser colocado em **qualquer** linha da cache. Não há campo de índice: o endereço é dividido em **tag | offset**, e a tag é comparada com **todas** as linhas em paralelo.

## Como funciona
```mermaid
flowchart LR
    A["tag | offset"] --> C1{"= tag 0?"} & C2{"= tag 1?"} & CN{"= tag N-1?"}
    C1 --> OR(("OU")) 
    C2 --> OR
    CN --> OR --> HIT["Acerto"]
```

- Hardware: **$N$ comparadores** (memória endereçável por conteúdo, CAM) → caro, lento e com alto consumo se $N$ é grande.
- Elimina as faltas por **conflito**; só restam compulsórias e de capacidade.
- Exige uma [[Políticas de substituição|política de substituição]] sobre **toda** a cache.
- Uso típico: caches **pequenas** (ex.: **TLB**, buffers de predição de desvio).

## Exemplo resolvido
Cache de $4$ KiB, bloco de $64$ B, endereço de $32$ bits:
- Blocos: $4\,096/64 = 64$ → **64 comparadores**.
- Offset: $6$ bits; tag: $32-6 = 26$ bits (maior que no mapeamento direto, que teria índice de 6 bits e tag de 20).
- Armazenamento extra de tags: $64\times26 = 1\,664$ bits.

Sequência de blocos $0,8,0,6,8$ em cache de $4$ blocos (LRU): $0\,\text{M}$, $8\,\text{M}$, $0\,\text{H}$, $6\,\text{M}$, $8\,\text{H}$ → **3 faltas** (todas compulsórias). A cache direta, para a mesma sequência, tem 5 faltas.

## Erros comuns
> [!warning] Cuidado
> - Achar que "totalmente associativa" é a melhor para qualquer tamanho: o custo e a latência crescem com $N$.
> - Esquecer que a tag inclui todos os bits acima do offset.

## Dicas de prova
> [!question] Como cai
> "Quantos comparadores?" → um por linha ($=$ número de blocos). "Onde é usada?" → TLBs e caches pequenas.

## Resumo
Sem índice, qualquer linha serve; elimina conflitos ao custo de $N$ comparadores.

↩ [[MOC 11 - Memória Cache]] · Próximo: [[Cache associativa por conjunto]]
