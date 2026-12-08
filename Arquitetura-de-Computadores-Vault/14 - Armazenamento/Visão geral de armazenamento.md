---
titulo: "Visão geral de armazenamento"
aliases:
  - "Armazenamento secundário"
  - "Memória secundária"
  - "DAS NAS SAN"
  - "Fita"
tags:
  - "arquiteturadecomputadores"
  - "armazenamento"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Hierarquia de memória]]"
  - "[[HDD]]"
  - "[[SSD]]"
---

# Visão geral de armazenamento

## Definição
**Armazenamento** (memória secundária) guarda dados de forma **persistente** (não volátil), com grande capacidade e menor velocidade que a DRAM. É acessado por **blocos** através de [[Visão geral de entrada e saída|E/S]], não por instruções `lw/sw`.

## Como funciona
| Tecnologia | Latência típica | Capacidade | Persistência/uso |
|---|---|---|---|
| SSD NVMe (flash NAND) | 20–100 µs | GB–TB | Sistema, bancos de dados |
| SSD SATA | ~100 µs | GB–TB | Uso geral |
| HDD | 5–15 ms | TB–dezenas de TB | Capacidade barata |
| Fita magnética | segundos–minutos | dezenas de TB por cartucho | Arquivamento |
| Armazenamento em nuvem (objeto) | dezenas de ms | praticamente ilimitada | Backup, dados frios |

Arranjos de acesso: **DAS** (conectado direto ao computador), **NAS** (compartilhado por rede, nível de **arquivo**), **SAN** (rede dedicada, nível de **bloco**).

Camadas (*tiering*): dados quentes em SSD/NVMe; mornos em HDD; frios em fita/nuvem.

```mermaid
flowchart TB
    Q["Dados quentes → NVMe/SSD"] --> M["Dados mornos → HDD"] --> F["Dados frios → fita / nuvem"]
```

## Exemplo resolvido
**Tempo para ler um disco inteiro:** HDD de $20$ TB a $250$ MB/s sequenciais:

$$\frac{20\times10^{12}}{250\times10^{6}} = 80\,000 \text{ s} \approx 22{,}2 \text{ h}$$

A capacidade cresceu muito mais que a velocidade: reconstruir ou copiar um disco grande leva horas — relevante para RAID ([[RAID]]).

## Erros comuns
> [!warning] Cuidado
> - Confundir memória (RAM, volátil, endereçável por byte) com armazenamento (persistente, por bloco).
> - Achar que "SSD" é uma interface: é a tecnologia; a interface é SATA/NVMe.
> - Esquecer que **NAS** entrega arquivos e **SAN** entrega blocos.

## Dicas de prova
> [!question] Como cai
> Comparar HDD × SSD × fita por latência, capacidade e custo; diferenciar NAS e SAN.

## Resumo
Persistente, por blocos, em camadas: SSD (rápido), HDD (barato), fita/nuvem (arquivo).

↩ [[MOC 14 - Armazenamento]] · Próximo: [[HDD]]
