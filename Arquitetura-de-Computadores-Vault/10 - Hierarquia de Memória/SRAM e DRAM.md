---
titulo: "SRAM e DRAM"
aliases:
  - "RAM"
  - "SRAM"
  - "DRAM"
  - "Refresh"
  - "RAS CAS"
  - "Row buffer"
  - "Célula 6T"
tags:
  - "arquiteturadecomputadores"
  - "memoria"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Latches e flip-flops]]"
  - "[[Evolução da DRAM e largura de banda]]"
  - "[[Hierarquia de memória]]"
---

# SRAM e DRAM

## Definição
Duas tecnologias de memória de **acesso aleatório** e **volátil** (perdem o conteúdo sem energia):
- **SRAM** (*Static RAM*): célula com **6 transistores** (2 inversores cruzados + 2 de acesso) que mantém o bit enquanto houver energia.
- **DRAM** (*Dynamic RAM*): célula de **1 transistor + 1 capacitor**; o bit é uma carga que **vaza** e precisa de **refresh** periódico.

## Como funciona
| | SRAM | DRAM |
|---|---|---|
| Célula | 6T | 1T1C |
| Velocidade | Muito rápida | Mais lenta |
| Densidade | Baixa | Alta |
| Custo/bit | Alto | Baixo |
| Refresh | Não | Sim |
| Leitura | Não destrutiva | Destrutiva (reescrita após leitura) |
| Uso | Caches, registradores | Memória principal |

**Organização da DRAM:** matriz de células com **linhas** e **colunas**. Um acesso:
1. **ACT/RAS**: ativa uma linha → copia a linha inteira para o **row buffer**.
2. **CAS**: seleciona colunas no row buffer → dados saem.
3. **PRE**: pré-carrega (fecha a linha).

```mermaid
flowchart LR
    ADDR[Endereço] -->|bits de linha| RD[Decodificador de linhas] --> ARR[("Matriz de células")] --> RB["Row buffer"] --> CD["Seletor de colunas"] --> OUT[Dados]
    ADDR -->|bits de coluna| CD
```

Latências: **acerto no row buffer** (linha já aberta) = só $CL$; **linha diferente** = $t_{RP}+t_{RCD}+CL$ (pré-carga + ativação + coluna).

## Exemplo resolvido
**Refresh:** DRAM com $8\,192$ linhas, cada célula refrescada a cada $64$ ms → um comando de refresh a cada

$$\frac{64\text{ ms}}{8\,192} = 7{,}8125\ \mu s$$

Durante o refresh a linha fica indisponível: o custo é uma pequena fração do tempo (poucos %).

**Latência de coluna:** DDR4-3200 com $CL=22$: clock de E/S $=1\,600$ MHz → $22/1600\text{ MHz} = 13{,}75$ ns só para $CL$. Um acesso a outra linha soma $t_{RP}+t_{RCD}$ (tipicamente também $\approx 13$–$14$ ns cada) → $\approx 40$ ns antes do tráfego na interface e do controlador, daí ~60–100 ns observados na CPU.

**Comparação de área:** SRAM de $64$ MiB ocupa vastamente mais silício que DRAM de $64$ MiB; por isso caches são pequenas.

## Erros comuns
> [!warning] Cuidado
> - Confundir "dinâmica" com "volátil": **ambas** são voláteis.
> - Esquecer que a leitura da DRAM é destrutiva e exige restauração.
> - Achar que o tempo de acesso à DRAM é constante: depende do estado do row buffer.

## Dicas de prova
> [!question] Como cai
> Comparar SRAM × DRAM em célula, velocidade, custo, refresh e uso (cache × principal).

## Resumo
SRAM: 6T, rápida, cara, cache. DRAM: 1T1C, densa, barata, com refresh e linhas/colunas (row buffer).

↩ [[MOC 10 - Hierarquia de Memória]] · Próximo: [[Evolução da DRAM e largura de banda]]
