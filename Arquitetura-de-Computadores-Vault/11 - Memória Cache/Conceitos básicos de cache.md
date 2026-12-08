---
titulo: "Conceitos básicos de cache"
aliases:
  - "Linha de cache"
  - "Bloco"
  - "Hit"
  - "Miss"
  - "Taxa de acertos"
  - "Tag"
  - "Bit de validade"
tags:
  - "arquiteturadecomputadores"
  - "cache"
  - "memoria"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Princípio da localidade]]"
  - "[[Hierarquia de memória]]"
  - "[[Cache de mapeamento direto]]"
  - "[[Buffering, Cache e Spooling]]"
---

# Conceitos básicos de cache

## Definição
**Cache** é uma memória pequena e rápida (SRAM) entre a CPU e a memória principal que guarda **cópias** de dados usados recentemente. A unidade de transferência é o **bloco** (ou **linha**), tipicamente $64$ B.

## Como funciona
- **Acerto (*hit*)**: o dado está na cache. **Falta (*miss*)**: não está; busca-se no nível inferior.
- **Taxa de acertos** $h$; **taxa de faltas** $m = 1-h$.
- **Tempo de acerto** $t_{acerto}$; **penalidade de falta** $t_{pen}$ (tempo extra para buscar o bloco).
- Cada linha guarda: **bit de validade** (V), **tag** (identifica o bloco), **dados**, e (conforme a política) bit de **sujo** (D).

O endereço é dividido em campos:

$$\boxed{\text{tag}\ |\ \text{índice}\ |\ \text{offset}}$$

- **offset** ($\log_2 \text{tamanho do bloco}$ bits): byte dentro do bloco.
- **índice** ($\log_2 \text{nº de conjuntos}$ bits): qual conjunto/linha.
- **tag**: bits restantes.

```mermaid
flowchart LR
    CPU --> L1{"Cache: acerto?"}
    L1 -- sim --> D[Dado em ~1 ns]
    L1 -- não --> MEM["Busca bloco no nível inferior\n(penalidade)"] --> L1
```

## Exemplo resolvido
Cache de $16$ KiB, bloco de $64$ B, endereço de $32$ bits:
- Offset: $\log_2 64 = 6$ bits.
- Número de blocos: $16\,384/64 = 256$.

Se uma CPU faz $1$ acesso/ciclo, $h=95\%$, $t_{acerto}=1$ ciclo e $t_{pen}=100$ ciclos:

$$t_{médio} = 1 + 0{,}05\times100 = 6 \text{ ciclos}$$

Uma falta custa tanto quanto 100 acertos — por isso $h$ muito alto é vital.

## Erros comuns
> [!warning] Cuidado
> - Confundir **bloco** com **palavra**: a cache traz o bloco inteiro.
> - Esquecer o bit de validade: no início, as linhas contêm lixo.
> - Esquecer que a tag também consome armazenamento (overhead).

## Dicas de prova
> [!question] Como cai
> Dividir o endereço em tag/índice/offset dados o tamanho da cache e do bloco.

## Resumo
Cache guarda blocos; endereço = tag + índice + offset; desempenho depende de $h$, $t_{acerto}$ e $t_{pen}$.

## Veja também

- [[Buffering, Cache e Spooling]]

↩ [[MOC 11 - Memória Cache]] · Próximo: [[Cache de mapeamento direto]]
