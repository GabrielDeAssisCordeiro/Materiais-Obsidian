---
titulo: "Gargalo de von Neumann"
aliases:
  - "Von Neumann bottleneck"
  - "Muro da memória"
tags:
  - "arquiteturadecomputadores"
  - "introducao"
  - "desempenho"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Arquitetura de von Neumann]]"
  - "[[von Neumann vs Harvard]]"
  - "[[MOC 10 - Hierarquia de Memória]]"
---

# Gargalo de von Neumann

## Definição
Limite de desempenho imposto pela **largura de banda e latência** do canal entre CPU e memória, compartilhado por instruções e dados. O termo foi popularizado por **John Backus** (1977). Em sua versão moderna, é o **muro da memória** (*memory wall*): CPUs aceleraram mais que a DRAM.

## Como funciona
A CPU consome dados a uma taxa que a memória principal nem sempre sustenta. Mitigações:

```mermaid
flowchart TB
    G[Gargalo CPU-memória] --> A[Caches multinível]
    G --> B[Harvard modificada em L1]
    G --> C[Prefetch]
    G --> D[Multicanal de memória e HBM]
    G --> E[Paralelismo para esconder latência: SMT, fora de ordem]
```

Largura de banda de memória:

$$BW = \text{taxa de transferência} \times \text{largura do barramento}$$

## Exemplo resolvido
CPU a $3$ GHz que, a cada ciclo, busca $4$ B de instrução e lê $2$ operandos de $8$ B ($20$ B/ciclo):

$$BW_{necessária} = 20 \times 3\times 10^{9} = 60 \text{ GB/s}$$

DDR4-3200, canal de $64$ bits ($8$ B): 

$$BW_{DRAM} = 3200\times 10^{6}\times 8 = 25{,}6 \text{ GB/s}$$

$$\frac{60}{25{,}6} \approx 2{,}3 \Rightarrow \text{a DRAM atende menos da metade do pico}$$

Caches com taxa de acerto alta reduzem o tráfego à DRAM — ver [[MOC 11 - Memória Cache]].

## Erros comuns
> [!warning] Cuidado
> - Confundir **latência** (tempo para o primeiro dado) com **largura de banda** (dados por segundo).
> - Achar que dobrar o clock da CPU dobra o desempenho: se o programa é limitado por memória, o ganho é pequeno.

## Dicas de prova
> [!question] Como cai
> "Cite três técnicas que atenuam o gargalo." → caches, Harvard modificada em L1, prefetching/múltiplos canais.

## Resumo
Memória única + canal único = gargalo. Soluções: hierarquia de memória, separação em L1, paralelismo de acesso.

↩ [[MOC 01 - Introdução e História]] · Próximo: [[Níveis de abstração]]
