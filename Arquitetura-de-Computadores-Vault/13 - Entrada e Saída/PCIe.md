---
titulo: "PCIe"
aliases:
  - "PCI Express"
  - "PCIe lanes"
  - "Root complex"
  - "Faixas PCIe"
  - "Gen4"
  - "Gen5"
tags:
  - "arquiteturadecomputadores"
  - "entrada-saida"
  - "calculo"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Barramentos]]"
  - "[[DMA]]"
  - "[[Evolução da DRAM e largura de banda]]"
---

# PCIe

## Definição
**PCI Express (PCIe)** é a interconexão **serial ponto a ponto** padrão entre CPU, GPUs, SSDs NVMe e placas de expansão. Substituiu os barramentos paralelos compartilhados PCI/AGP.

## Como funciona
- **Faixa (*lane*)**: dois pares diferenciais (um por sentido) → **full-duplex**. Enlaces: x1, x4, x8, x16 (agrega faixas).
- **Topologia em árvore**: o **root complex** (na CPU) liga *endpoints* (dispositivos) diretamente ou por **switches**.
- **Camadas**: transação (pacotes TLP) → enlace (CRC, retransmissão) → física (serialização).
- Dispositivos usam **BARs** (regiões de endereço mapeadas, MMIO), **DMA** e **MSI/MSI-X**.
- **Codificação**: 8b/10b (Gen 1–2, 20% de overhead) → 128b/130b (Gen 3–5, ~1,5%) → PAM4 com FLIT (Gen 6).

| Geração | Taxa por faixa | Vazão útil por faixa (por sentido) | x16 |
|---|---|---|---|
| Gen 1 | 2,5 GT/s | 250 MB/s | 4 GB/s |
| Gen 2 | 5 GT/s | 500 MB/s | 8 GB/s |
| Gen 3 | 8 GT/s | ≈ 0,985 GB/s | ≈ 15,8 GB/s |
| Gen 4 | 16 GT/s | ≈ 1,97 GB/s | ≈ 31,5 GB/s |
| Gen 5 | 32 GT/s | ≈ 3,94 GB/s | ≈ 63 GB/s |
| Gen 6 | 64 GT/s | ≈ 7,5 GB/s | ≈ 121 GB/s |

$$BW_{\text{por faixa}} = \frac{\text{taxa (GT/s)}\times \text{eficiência da codificação}}{8}\ \text{GB/s}$$

```mermaid
flowchart TB
    RC["Root complex (CPU)"] --- SW["Switch PCIe"] --- GPU["GPU (x16)"]
    RC --- NVME["SSD NVMe (x4)"]
    SW --- NIC["Placa de rede (x8)"]
```

## Exemplo resolvido
- **Gen 3**: $8\times\dfrac{128}{130}/8 = 0{,}985$ GB/s por faixa.
- **Gen 4 x16**: $16\times\dfrac{128}{130}/8\times16 = 31{,}5$ GB/s por sentido — comparável a um canal DDR5 ($38{,}4$ GB/s).
- **NVMe Gen 4 x4**: $4\times1{,}969 = 7{,}9$ GB/s (teórico). Ler um modelo de $24$ GB: $24/7 \approx 3{,}4$ s com SSD de $7$ GB/s sustentados.
- **Gen 1 (8b/10b)**: $2{,}5\times0{,}8/8 = 0{,}25$ GB/s por faixa.

## Erros comuns
> [!warning] Cuidado
> - Confundir **GT/s** (transferências brutas) com **GB/s** de dados úteis.
> - Esquecer a eficiência da codificação.
> - Somar os dois sentidos ao citar a banda: a cifra "por sentido" é a padrão; o total bidirecional é o dobro.
> - Achar que x16 em slot físico x16 sempre negocia 16 faixas (pode operar em x8 ou x4).

## Dicas de prova
> [!question] Como cai
> Calcular a vazão de um enlace PCIe dado geração e número de faixas.

## Resumo
PCIe: serial, ponto a ponto, full-duplex, escalável por faixas; Gen 4 x16 ≈ 31,5 GB/s; NVMe usa x4.

↩ [[MOC 13 - Entrada e Saída]] · Próximo: [[USB]]
