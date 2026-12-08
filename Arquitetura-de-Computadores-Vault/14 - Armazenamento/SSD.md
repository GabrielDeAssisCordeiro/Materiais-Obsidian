---
titulo: "SSD"
aliases:
  - "Solid State Drive"
  - "FTL"
  - "Garbage collection"
  - "Wear leveling"
  - "TRIM"
  - "Write amplification"
  - "TBW"
  - "Over-provisioning"
tags:
  - "arquiteturadecomputadores"
  - "armazenamento"
  - "calculo"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[ROM e memória flash]]"
  - "[[Interfaces de armazenamento SATA SAS e NVMe]]"
  - "[[HDD]]"
---

# SSD

## Definição
**SSD** (*Solid State Drive*) armazena dados em memória **flash NAND** ([[ROM e memória flash]]), sem partes móveis. Uma **controladora** com **FTL** (*Flash Translation Layer*) apresenta ao sistema um disco de blocos lógicos.

## Como funciona
Componentes: controladora, vários **chips NAND** organizados em **canais** × **dies** (paralelismo), DRAM (tabela de mapeamento) e firmware.

- **FTL**: mapeia endereços lógicos (LBA) → páginas físicas (escritas *out-of-place*).
- **Coleta de lixo (GC)**: reúne páginas válidas e apaga blocos com páginas inválidas.
- **Wear leveling**: distribui apagamentos entre blocos.
- **TRIM**: o SO informa quais blocos lógicos foram liberados, facilitando a GC.
- **Over-provisioning (OP)**: espaço extra oculto para GC e desgaste.
- **Cache SLC**: parte das células opera como SLC para absorver rajadas.

**Latências típicas:** leitura de página ≈ 20–100 µs; programação ≈ 200–1000 µs; apagamento de bloco ≈ 2–5 ms.

$$WA = \frac{\text{dados gravados na NAND}}{\text{dados gravados pelo host}} \ge 1, \qquad TBW = \frac{\text{capacidade}\times\text{ciclos P/E}}{WA}$$

```mermaid
flowchart LR
    HOST["Host: LBA"] --> FTL["FTL (mapa LBA→página)"] --> CH1["Canal 1\n(dies)"] & CH2["Canal 2\n(dies)"] & CHN["Canal N\n(dies)"]
    FTL --> GC["GC + wear leveling"]
```

## Exemplo resolvido
**Tabela de mapeamento:** SSD de $1$ TiB, páginas lógicas de $4$ KiB, entrada de $4$ B:
$$2^{40}/2^{12} = 2^{28}\ \text{entradas}\times4\ \text{B} = 2^{30}\ \text{B} = 1\ \text{GiB de DRAM}$$
(≈ 1 GB de DRAM por TB — regra prática.)

**Vida útil:** $1$ TB, TLC com $1\,000$ ciclos P/E, $WA=2$: $TBW = 1\ \text{TB}\times1000/2 = 500$ TB. Com $100$ GB gravados por dia: $500/0{,}1 = 5\,000$ dias $\approx 13{,}7$ anos. **DWPD** em 5 anos: $500/(1\times1\,825) \approx 0{,}27$.

**Write amplification:** host grava $100$ GB e a NAND grava $250$ GB (GC) → $WA = 2{,}5$.

**Over-provisioning:** $512$ GiB brutos ($549{,}8$ GB) para $480$ GB utilizáveis → $\approx 14{,}5\%$ de OP.

## Erros comuns
> [!warning] Cuidado
> - Achar que SSD apaga/sobrescreve "no lugar" como HDD.
> - Desfragmentar SSD: não ajuda e gasta ciclos P/E.
> - Ignorar a queda de desempenho sustentado de escrita quando o cache SLC e o OP esgotam.
> - Esperar o desempenho de pico com QD $=1$ ([[Desempenho de entrada e saída]]).

## Dicas de prova
> [!question] Como cai
> Explicar FTL, GC, TRIM e WA; calcular TBW e vida útil.

## Resumo
SSD = NAND + controladora/FTL; escrita out-of-place, GC e wear leveling; WA e TBW definem durabilidade; muito mais IOPS que HDD.

↩ [[MOC 14 - Armazenamento]] · Próximo: [[Interfaces de armazenamento SATA SAS e NVMe]]
