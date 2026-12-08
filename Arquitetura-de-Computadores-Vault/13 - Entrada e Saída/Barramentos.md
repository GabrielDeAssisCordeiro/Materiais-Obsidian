---
titulo: "Barramentos"
aliases:
  - "Bus"
  - "Barramento"
  - "Arbitragem"
  - "Barramento síncrono"
  - "Barramento serial"
  - "Largura de banda do barramento"
tags:
  - "arquiteturadecomputadores"
  - "entrada-saida"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Componentes básicos de um computador]]"
  - "[[PCIe]]"
  - "[[Gargalo de von Neumann]]"
---

# Barramentos

## Definição
**Barramento** (*bus*) é um conjunto de linhas que conecta componentes e transporta **endereços**, **dados** e **controle**. Pode ser compartilhado (vários dispositivos) ou **ponto a ponto**.

## Como funciona
Parâmetros:
- **Largura** (bits transferidos em paralelo) e **frequência**: $BW = \text{largura (B)} \times \text{frequência} \times \text{transferências/ciclo}$.
- **Síncrono** (clock comum) × **assíncrono** (*handshake*).
- **Mestre/escravo**: o mestre inicia transferências (CPU, DMA); o escravo responde.
- **Arbitragem** (quem usa o barramento): **daisy chain**, **árbitro central** (paralelo), **distribuída**.
- **Multiplexado** (endereços e dados nos mesmos fios) × dedicado.

**Do paralelo ao serial:** barramentos paralelos largos sofrem com *skew* (atrasos diferentes entre linhas) e diafonia, limitando a frequência. Hoje domina o **serial ponto a ponto de alta velocidade** (PCIe, SATA, USB, Ethernet).

**Hierarquia atual:** CPU ↔ memória (canais DDR, integrados); CPU ↔ GPU/NVMe via **PCIe**; CPU ↔ chipset (USB, SATA, rede) via ligação dedicada.

```mermaid
flowchart LR
    CPU["CPU\n(controlador de memória + PCIe root)"] === DDR[(DRAM — canais DDR)]
    CPU === GPU["GPU (PCIe x16)"]
    CPU === NVME["SSD NVMe (PCIe x4)"]
    CPU --- PCH["Chipset"] --- USB[USB] & SATA[SATA] & ETH[Ethernet]
```

## Exemplo resolvido
**PCI clássico:** $32$ bits ($4$ B) a $33{,}3$ MHz, 1 transferência por ciclo:

$$BW = 4\times33{,}3\times10^{6} \approx 133 \text{ MB/s}$$

**Barramento de memória:** $64$ bits a $1\,600$ MHz com 2 transferências por ciclo (DDR): $8\times1600\times10^6\times2 = 25{,}6$ GB/s.

Se três dispositivos de $60$ MB/s compartilham o PCI de $133$ MB/s, a demanda ($180$ MB/s) excede a capacidade → o barramento **compartilhado** é o gargalo; links ponto a ponto resolvem.

## Erros comuns
> [!warning] Cuidado
> - Esquecer as transferências por ciclo (DDR = 2).
> - Confundir **taxa de transferência de pico** com vazão sustentada (há overhead de protocolo).
> - Achar que um barramento mais largo sempre ajuda: o clock pode cair por *skew*.

## Dicas de prova
> [!question] Como cai
> Calcular a largura de banda de pico; explicar por que o serial substituiu o paralelo.

## Resumo
$BW=\text{largura}\times f\times n$; arbitragem decide o mestre; links seriais ponto a ponto substituíram barramentos paralelos compartilhados.

↩ [[MOC 13 - Entrada e Saída]] · Próximo: [[Entrada e saída programada e polling]]
