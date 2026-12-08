---
titulo: "GPUs"
aliases:
  - "SIMT"
  - "Warp"
  - "Streaming Multiprocessor"
  - "Divergência"
  - "Throughput computing"
tags:
  - "arquiteturadecomputadores"
  - "paralelismo"
tipo: "conceito"
nivel: "avancado"
criado: "2026-11-22"
relacionados:
  - "[[SIMD e processamento vetorial]]"
  - "[[Evolução da DRAM e largura de banda]]"
  - "[[MOC 16 - Arquiteturas Modernas]]"
  - "[[Cpp em HPC e GPU]]"
---

# GPUs

## Definição
**GPU** (*Graphics Processing Unit*) é um processador **massivamente paralelo** otimizado para **vazão** (*throughput*): milhares de threads leves, em vez de poucas threads rápidas. Hoje é o principal motor de gráficos, computação científica e IA.

## Como funciona
- **Hierarquia:** a GPU contém dezenas a centenas de **SMs** (*streaming multiprocessors*; AMD: CUs); cada SM tem muitas **ALUs** (por exemplo 128 de FP32), registradores enormes, **memória compartilhada** (SRAM gerenciada pelo programador) e caches.
- **SIMT**: threads são agrupadas em **warps** (NVIDIA: 32; AMD: *wavefronts* de 32/64) que executam **a mesma instrução** sobre dados diferentes.
- **Divergência**: se threads do mesmo warp tomam desvios diferentes, os caminhos são **serializados** (parte das ALUs fica ociosa).
- **Esconder latência**: em vez de caches grandes e predição de desvios, a GPU **troca de warp** a cada acesso lento à memória; precisa de muitas threads residentes (alta *ocupação*).
- **Memória:** global (GDDR/HBM, alta banda), compartilhada, registradores, constante; acessos **coalescidos** (threads vizinhas acessam endereços vizinhos) são essenciais.
- **Aceleração para IA:** **tensor cores** (multiplicação de matrizes em baixa precisão: FP16, BF16, FP8, INT8).

| | CPU | GPU |
|---|---|---|
| Objetivo | Latência (uma thread rápida) | Vazão (milhares de threads) |
| Núcleos | Poucos, complexos (fora de ordem) | Muitos, simples |
| Caches | Grandes, multinível | Menores; memória de alta banda |
| Controle | Predição e especulação | Poucas; esconde latência com threads |

```mermaid
flowchart TB
    GPU --> SM1["SM 1"] & SM2["SM 2"] & SMN["SM N"]
    SM1 --> W["Warps (32 threads)"] --> ALU["ALUs, registradores, memória compartilhada"]
    SM1 --> L2["L2 compartilhada"] --> HBM[("HBM / GDDR")]
```

## Exemplo resolvido
**Pico de FP32:** $80$ SMs $\times$ $128$ lanes $\times$ $2$ FLOPs (FMA) $\times$ $1{,}7$ GHz:

$$80\times128\times2\times1{,}7\times10^{9} \approx 34{,}8\ \text{TFLOPS}$$

(≈ $90\times$ os $384$ GFLOPS do exemplo de CPU em [[MIPS e FLOPS]].)

**Latência × paralelismo (Lei de Little):** banda de $900$ GB/s e latência de $500$ ns → bytes em voo $=900\times10^{9}\times500\times10^{-9}=450\,000$ B — são necessárias **centenas de milhares de bytes pendentes**, ou seja, milhares de threads, para saturar a memória.

**Divergência:** warp de 32 com metade seguindo o ramo A e metade o B → os dois caminhos executam em sequência → **50% de eficiência** nessa região.

## Erros comuns
> [!warning] Cuidado
> - Esperar bom desempenho em código com pouco paralelismo ou muita divergência.
> - Ignorar o custo de **transferir dados** CPU↔GPU pelo [[PCIe]] ($\sim$32 GB/s no Gen 4 x16 contra centenas de GB/s da memória da GPU).
> - Acessos não coalescidos à memória global.
> - Confundir "núcleos CUDA" com núcleos de CPU: são lanes SIMT simples.

## Dicas de prova
> [!question] Como cai
> Explicar SIMT, warp e divergência; calcular o pico de FLOPS; justificar por que GPUs precisam de milhares de threads.

## Resumo
GPU = vazão com SIMT: warps, SMs, muita banda de memória; esconde latência com threads; sofre com divergência e transferências PCIe.

## Veja também

- [[Cpp em HPC e GPU]]

↩ [[MOC 15 - Multiprocessadores e Paralelismo]] · Próximo: [[Desempenho paralelo e modelo Roofline]]
