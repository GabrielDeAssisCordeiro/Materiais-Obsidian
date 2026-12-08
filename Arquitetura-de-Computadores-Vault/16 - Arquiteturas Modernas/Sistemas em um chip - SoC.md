---
titulo: "Sistemas em um chip - SoC"
aliases:
  - "SoC"
  - "System on Chip"
  - "Apple M-series"
  - "Snapdragon"
  - "Memória unificada"
  - "NoC"
  - "Sistemas em um chip (SoC)"
tags:
  - "arquiteturadecomputadores"
  - "arquiteturas-modernas"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Arquitetura ARM]]"
  - "[[Clock, potência e energia]]"
  - "[[Multicore, SMP e NUMA]]"
---

# Sistemas em um chip - SoC

## Definição
Um **SoC** (*System on Chip*) integra em um único chip (ou pacote) a **CPU**, **GPU**, **aceleradores** (NPU, ISP de câmera, codecs de vídeo, criptografia), **controladores de memória e de E/S**, e muitas vezes **modem** e **memória**. É o padrão em celulares, tablets, notebooks modernos (Apple M-series, Snapdragon) e microcontroladores.

## Como funciona
Blocos típicos de um SoC de smartphone:

```mermaid
flowchart TB
    NOC["Interconexão (NoC / barramento coerente)"]
    CPU["CPU: clusters de núcleos\n(grandes + eficientes)"] --- NOC
    GPU["GPU"] --- NOC
    NPU["NPU (IA)"] --- NOC
    ISP["ISP (câmera)"] --- NOC
    VID["Codec de vídeo/áudio"] --- NOC
    MC["Controlador de memória\n(LPDDR)"] --- NOC
    IO["USB, PCIe, display, modem"] --- NOC
    MC --- DRAM[(DRAM LPDDR)]
```

Características:
- **Memória unificada**: CPU, GPU e NPU compartilham o mesmo pool de DRAM, sem cópias pelo [[PCIe]].
- **Núcleos heterogêneos** (grandes + eficientes) e **gerenciamento fino de energia** (DVFS por bloco, *power gating*).
- **Aceleradores de função fixa** executam tarefas específicas com muito menos energia que a CPU ([[Aceleradores e arquiteturas de domínio específico]]).
- **Menor latência e energia** na comunicação (distâncias curtas, sem pinos externos).
- Orçamento térmico limitado: celulares sustentam apenas alguns watts; notebooks, dezenas.
- Muitos SoCs usam ISA **ARM**; há também x86 e **RISC-V** (microcontroladores e aceleradores).

## Exemplo resolvido
**Cópia CPU→GPU:** $1$ GB de dados por PCIe Gen 4 x16 ($31{,}5$ GB/s): $1/31{,}5 \approx 31{,}7$ ms só de transferência. Em um SoC com memória unificada, a GPU lê os dados **no lugar** (zero-copy): custo $\approx0$.

**Eficiência:** núcleo A: $3$ GHz, $6$ W, desempenho $100$ → $16{,}7$ perf/W; núcleo B (eficiente): $2$ GHz, $1$ W, desempenho $60$ → $60$ perf/W. Tarefas leves em B gastam **$3{,}6\times$ menos energia por unidade de trabalho**, ainda que mais lentas.

## Erros comuns
> [!warning] Cuidado
> - Achar que SoC é "só CPU": a maior parte da área pode ser GPU, NPU e aceleradores.
> - Comparar SoCs só por frequência ou número de núcleos.
> - Esquecer o limite térmico: o desempenho de pico não é sustentado.

## Dicas de prova
> [!question] Como cai
> Listar blocos de um SoC e justificar memória unificada e núcleos heterogêneos.

## Resumo
SoC = CPU + GPU + aceleradores + memória/E/S em um chip: menor energia, menor latência, heterogeneidade e memória unificada.

↩ [[MOC 16 - Arquiteturas Modernas]] · Próximo: [[Chiplets e empacotamento avançado]]
