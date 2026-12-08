---
titulo: "Políticas de substituição"
aliases:
  - "FIFO"
  - "Pseudo-LRU"
  - "Replacement policy"
tags:
  - "arquiteturadecomputadores"
  - "cache"
  - "memoria"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Cache associativa por conjunto]]"
  - "[[Cache totalmente associativa]]"
  - "[[MOC 12 - Memória Virtual]]"
  - "[[Algoritmos de Substituição de Páginas]]"
---

# Políticas de substituição

## Definição
Em uma falta, se o conjunto está cheio, a política decide **qual bloco expulsar**. No mapeamento direto não há escolha.

## Como funciona
| Política | Regra | Prós / contras |
|---|---|---|
| **LRU** (*least recently used*) | Expulsa o menos recentemente usado | Boa (explora localidade temporal); custo de estado |
| **FIFO** | Expulsa o mais antigo (ordem de chegada) | Simples; pode expulsar blocos muito usados |
| **Aleatória** | Escolhe ao acaso | Muito simples; desempenho razoável |
| **Pseudo-LRU** | Aproxima LRU (árvore de bits) | Hardware barato para muitas vias |
| **LFU** | Expulsa o menos frequente | Raro em caches de hardware |

Custo do LRU exato: $\lceil\log_2(N!)\rceil$ bits por conjunto → 2-way: 1 bit; 4-way: $\lceil\log_2 24\rceil=5$ bits; 8-way: $\lceil\log_2 40\,320\rceil = 16$ bits. **Pseudo-LRU em árvore:** $N-1$ bits (7 bits em 8 vias).

```mermaid
flowchart LR
    F[Falta em conjunto cheio] --> P{Política}
    P --> LRU["LRU: menos recente"]
    P --> FI["FIFO: mais antigo"]
    P --> R["Aleatória"]
```

## Exemplo resolvido
Conjunto de $4$ vias, acessos aos blocos $A,B,C,D,A,E$ (LRU):

| Acesso | Resultado | Ordem LRU → MRU |
|---|---|---|
| A | falta | A |
| B | falta | A B |
| C | falta | A B C |
| D | falta | A B C D |
| A | **acerto** | B C D A |
| E | falta → expulsa **B** (LRU) | C D A E |

Com **FIFO**: o último acesso a A **não** atualiza a ordem; E expulsaria **A** (o mais antigo), embora A tenha sido usado há pouco — FIFO ignora o reuso.

## Erros comuns
> [!warning] Cuidado
> - Atualizar a ordem LRU apenas nas faltas (deve ser também nos **acertos**).
> - Confundir FIFO com LRU.
> - Esquecer que LRU pode ser ruim para varreduras maiores que a cache (*thrashing*): cada acesso expulsa o próximo a ser usado.

## Dicas de prova
> [!question] Como cai
> Simular LRU e FIFO sobre uma sequência e comparar o número de faltas.

## Resumo
LRU explora localidade temporal; FIFO e aleatória são mais baratas; pseudo-LRU é o compromisso prático.

## Veja também

- [[Algoritmos de Substituição de Páginas]]

↩ [[MOC 11 - Memória Cache]] · Próximo: [[Políticas de escrita]]
