---
titulo: "Cache associativa por conjunto"
aliases:
  - "Set-associative"
  - "Associativa por conjunto"
  - "N-way"
  - "Vias"
tags:
  - "arquiteturadecomputadores"
  - "cache"
  - "calculo"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Cache de mapeamento direto]]"
  - "[[Cache totalmente associativa]]"
  - "[[Políticas de substituição]]"
---

# Cache associativa por conjunto

## Definição
A cache é dividida em **conjuntos** de $N$ linhas (**vias**). O **índice** escolhe o conjunto; o bloco pode ocupar **qualquer** das $N$ vias daquele conjunto.

$$\text{conjuntos} = \frac{\text{blocos}}{N}, \qquad \text{conjunto} = (\text{endereço do bloco}) \bmod \text{conjuntos}$$

- $N=1$ → mapeamento direto. $N=$ nº de blocos → totalmente associativa.

## Como funciona
O índice seleciona o conjunto; as $N$ tags do conjunto são comparadas em paralelo (N comparadores); acerto se alguma bater.

```mermaid
flowchart LR
    A["tag | índice | offset"] --> S["Conjunto [índice]"] --> W0["Via 0: tag=?"] & W1["Via 1: tag=?"] & W7["Via N-1: tag=?"] --> MUX["MUX de dados"] --> D[Dado]
```

Compromisso: mais vias → menos conflitos, porém mais comparadores, mais energia e latência. Na prática: ganhos fortes de 1 para 2 e 4 vias; **8 vias ≈ totalmente associativa** em taxa de faltas.

## Exemplo resolvido
**L1 típica:** $32$ KiB, $8$ vias, bloco de $64$ B, endereço de $32$ bits.
- Blocos: $32\,768/64 = 512$; conjuntos: $512/8 = 64$.
- offset $=6$ bits; índice $=\log_2 64 = 6$ bits; tag $=32-12 = 20$ bits.
- Observação: índice + offset $=12$ bits $=$ **tamanho da página (4 KiB)**, o que permite indexar a cache com bits do endereço virtual sem aliasing (VIPT).

**Mesma sequência** $0,8,0,6,8$ com $4$ blocos:

| Organização | Faltas |
|---|---|
| Direta (4 conjuntos × 1) | 5 |
| 2 vias (2 conjuntos × 2, LRU) | 4 |
| Totalmente associativa (1 × 4) | 3 |

## Erros comuns
> [!warning] Cuidado
> - Confundir número de vias com número de conjuntos.
> - Aumentar as vias sem ajustar o índice (o índice diminui $\log_2 N$ bits e a tag aumenta).
> - Esquecer que a capacidade total $=\text{conjuntos}\times N\times\text{bloco}$.

## Dicas de prova
> [!question] Como cai
> Dados capacidade, bloco e vias, calcule número de conjuntos e bits de tag/índice/offset.

## Resumo
$N$ vias por conjunto; índice escolhe o conjunto; equilibra custo e conflitos — 4 a 16 vias são comuns.

↩ [[MOC 11 - Memória Cache]] · Próximo: [[Tipos de faltas de cache]]
