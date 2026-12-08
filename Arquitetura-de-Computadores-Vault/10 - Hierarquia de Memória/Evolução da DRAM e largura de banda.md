---
titulo: "Evolução da DRAM e largura de banda"
aliases:
  - "SDRAM"
  - "DDR4"
  - "DDR5"
  - "GDDR"
  - "HBM"
  - "LPDDR"
  - "Largura de banda de memória"
tags:
  - "arquiteturadecomputadores"
  - "memoria"
  - "desempenho"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[SRAM e DRAM]]"
  - "[[Gargalo de von Neumann]]"
  - "[[MOC 16 - Arquiteturas Modernas]]"
---

# Evolução da DRAM e largura de banda

## Definição
A DRAM evoluiu para aumentar **largura de banda** (bytes/s) mais que reduzir latência.
- **SDRAM**: DRAM síncrona com o clock do barramento.
- **DDR** (*Double Data Rate*): transfere dados nas **duas bordas** do clock. Gerações: DDR, DDR2, DDR3, DDR4, DDR5.
- **LPDDR**: baixo consumo (celulares, notebooks finos).
- **GDDR**: gráficos; alta largura de banda por pino.
- **HBM** (*High Bandwidth Memory*): pilhas 3D de chips DRAM com interface larga (1 024 bits por pilha), ligadas por interposer ao processador/GPU/acelerador.

## Como funciona
$$BW = \text{taxa de transferência (MT/s)} \times \frac{\text{largura do canal (bits)}}{8}$$

Nome do módulo: DDR4-3200 = $3\,200$ MT/s (mega-transferências por segundo); clock de E/S $=1\,600$ MHz.

| Tipo (exemplo) | Taxa | Largura | Largura de banda |
|---|---|---|---|
| DDR4-3200 | 3 200 MT/s | 64 bits | 25,6 GB/s por canal |
| DDR5-4800 | 4 800 MT/s | 64 bits (2×32) | 38,4 GB/s por canal |
| GDDR6 (por chip) | 16 Gb/s por pino | 32 bits | 64 GB/s |
| HBM2E (por pilha) | 3,6 Gb/s por pino | 1 024 bits | ≈ 460 GB/s |

Mais **canais** multiplicam a banda (dual channel dobra). **Latência** em ns permanece em dezenas de ns.

```mermaid
flowchart LR
    CPU["CPU/GPU"] --- C1["Canal 1 (64 bits)"] --- M1[(DIMM)]
    CPU --- C2["Canal 2 (64 bits)"] --- M2[(DIMM)]
    CPU --- H["Interposer"] --- HBM[("Pilha HBM\n1024 bits")]
```

## Exemplo resolvido
- DDR4-3200, 1 canal: $3\,200\times10^6\times8 = 25{,}6$ GB/s; **dual channel**: $51{,}2$ GB/s.
- GPU com barramento de $256$ bits de GDDR6 a $16$ Gb/s por pino: $16\times256/8 = 512$ GB/s.
- HBM2E, 1 pilha: $3{,}6\times10^{9}\times1\,024/8 = 460{,}8$ GB/s; com 4 pilhas ≈ $1{,}8$ TB/s — por isso GPUs de IA usam HBM.

**Retomando o [[Gargalo de von Neumann]]:** 8 núcleos que demandam $60$ GB/s cada exigiriam $480$ GB/s — muito além do dual-channel DDR4 (51,2 GB/s); caches e aceleradores com HBM são a resposta.

## Erros comuns
> [!warning] Cuidado
> - Confundir **MT/s** com **MHz**: DDR4-3200 opera a 1 600 MHz.
> - Dizer que DDR5 tem latência muito menor que DDR4: ganha em banda; a latência em ns é parecida.
> - Misturar **GB/s** (bytes) e **Gb/s** (bits).

## Dicas de prova
> [!question] Como cai
> Calcular a banda de pico de um módulo DDR dados MT/s e largura.

## Resumo
$BW = \text{MT/s}\times\text{largura}/8$; DDR dobra pelas duas bordas; HBM usa largura enorme com empilhamento 3D.

↩ [[MOC 10 - Hierarquia de Memória]] · Próximo: [[ROM e memória flash]]
