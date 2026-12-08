---
titulo: "DMA"
aliases:
  - "Direct Memory Access"
  - "Acesso direto à memória"
  - "Scatter-gather"
  - "Cycle stealing"
  - "IOMMU"
  - "Controlador DMA"
tags:
  - "arquiteturadecomputadores"
  - "entrada-saida"
  - "calculo"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Interrupções de entrada e saída]]"
  - "[[Barramentos]]"
  - "[[Coerência de cache]]"
  - "[[DMA - Acesso Direto à Memória]]"
---

# DMA

## Definição
**DMA** (*Direct Memory Access*) permite que um controlador **transfira blocos de dados entre dispositivo e memória sem a CPU copiar cada palavra**. A CPU só configura a transferência e é avisada (interrupção) ao final.

## Como funciona
1. A CPU programa o controlador DMA: **endereço de memória**, **endereço/registrador do dispositivo**, **quantidade** e **sentido**.
2. O controlador solicita o barramento (**arbitragem**) e transfere os dados, atuando como **mestre**.
3. Ao terminar, gera uma **interrupção**.

Modos: **rajada** (*burst*: toma o barramento até concluir), **roubo de ciclo** (*cycle stealing*: intercala com a CPU) e **transparente** (usa ciclos livres). Dispositivos modernos (NVMe, NICs, GPUs) são **mestres de barramento** com **descritores** em anéis na memória e **scatter-gather** (transferência para vários buffers não contíguos).

Pontos de atenção:
- **Coerência de cache**: se o DMA escreve na RAM, a cache da CPU pode ter dados antigos (invalidar) ou a RAM pode estar desatualizada (descarregar *dirty lines*) — ver [[Coerência de cache]]. Em x86, o DMA costuma ser coerente; em muitos SoCs ARM/RISC-V é necessário gerenciar via software ou usar interconexão coerente.
- **IOMMU**: traduz e protege endereços usados por dispositivos (isolamento, virtualização).
- **Endereços físicos × virtuais**: o DMA usa endereços físicos/IOVA, e a memória deve estar **fixada** (*pinned*).

```mermaid
sequenceDiagram
    participant CPU
    participant DMA as Controlador DMA
    participant MEM as Memória
    participant DEV as Dispositivo
    CPU->>DMA: programa (origem, destino, tamanho)
    DMA->>DEV: lê dados
    DMA->>MEM: grava no barramento (sem a CPU)
    DMA-->>CPU: interrupção ao terminar
```

## Exemplo resolvido
**Tempo de transferência:** bloco de $64$ KiB; o DMA move $4$ B por ciclo de um barramento de $100$ MHz ($400$ MB/s):

$$t = \frac{65\,536}{400\times10^{6}} = 163{,}84\ \mu s$$

**E/S programada:** $65\,536/4 = 16\,384$ palavras $\times 10$ ciclos (supor) $=163\,840$ ciclos → toda a CPU a $1$ GHz ocupada por $163{,}8\ \mu s$.

**Com DMA:** configuração $\approx1\,000$ ciclos + interrupção $\approx500$ ciclos $=1\,500$ ciclos ($1{,}5\ \mu s$) → a CPU fica livre durante os $163{,}84\ \mu s$.

**Disco a 4 MB/s em transferências de 8 KiB** (CPU 500 MHz): $4\times10^6/8\,192 \approx 488$ transferências/s $\times1\,500$ ciclos $\approx 7{,}3\times10^{5}$ ciclos/s → **$0{,}15\%$** da CPU (contra $20\%$ do polling e $25\%$ das interrupções por 16 B).

## Erros comuns
> [!warning] Cuidado
> - Esquecer a **coerência de cache** (ler dados desatualizados após o DMA).
> - Usar buffers que podem ser movidos/paginados durante a transferência.
> - Achar que o DMA não disputa a memória: ele compete por largura de banda com a CPU.

## Dicas de prova
> [!question] Como cai
> Descrever as etapas do DMA e calcular a sobrecarga da CPU com e sem DMA.

## Resumo
DMA: a CPU configura, o controlador transfere e avisa; reduz drasticamente a ocupação da CPU; exige cuidado com coerência e proteção (IOMMU).

## Veja também

- [[DMA - Acesso Direto à Memória]]

↩ [[MOC 13 - Entrada e Saída]] · Próximo: [[PCIe]]
