---
titulo: "Quadro Ethernet"
aliases:
  - "Frame Ethernet"
  - "Ethernet II"
  - "EtherType"
  - "FCS"
tags:
  - "redesdecomputadores"
  - "enlace"
tipo: "protocolo"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[Padroes Ethernet]]"
  - "[[Enderecamento MAC]]"
  - "[[Deteccao e correcao de erros]]"
  - "[[_MOC - Camada Fisica e Enlace]]"
---

# Quadro Ethernet

## Resumo
O **quadro Ethernet** (*frame*) é o PDU da camada de enlace em redes Ethernet. O formato mais usado é o **Ethernet II (DIX)**, que utiliza o campo *EtherType* para indicar o protocolo transportado. Conhecer o formato é essencial para ler capturas e entender MTU, VLAN e erros.

## Conceitos-chave
- **Preâmbulo (7 bytes) e SFD (1 byte):** padrão `10101010` ×7 e `10101011`, para sincronização; não contam no tamanho do quadro.
- **MAC de destino e de origem (6 bytes cada).**
- **EtherType (2 bytes):** `0x0800` IPv4, `0x0806` ARP, `0x86DD` IPv6, `0x8100` tag 802.1Q. Valores ≤ 1500 indicam *comprimento* (IEEE 802.3).
- **Dados/Payload (46 a 1500 bytes):** com *padding* quando menor que 46.
- **FCS (4 bytes):** CRC-32 sobre o quadro, para detecção de erros.
- **MTU Ethernet:** 1.500 bytes de payload. *Jumbo frames:* até ~9.000 bytes, se todo o caminho suportar.

## Como funciona
| Campo | Tamanho | Descrição |
|---|---|---|
| Preâmbulo + SFD | 8 B | Sincronização |
| MAC destino | 6 B | Destino unicast, multicast ou broadcast |
| MAC origem | 6 B | Origem (sempre unicast) |
| (Tag 802.1Q) | 4 B | Opcional: TPID `0x8100` + PCP, DEI, VID |
| EtherType | 2 B | Protocolo da camada superior |
| Payload | 46-1500 B | Pacote IP, ARP, etc. |
| FCS | 4 B | CRC-32 |

```mermaid
flowchart LR
  P[Preâmbulo 7B] --> S[SFD 1B] --> D[Destino 6B] --> O[Origem 6B] --> T[EtherType 2B] --> Y[Payload 46-1500B] --> F[FCS 4B]
```

**Tamanhos:** mínimo = 6 + 6 + 2 + 46 + 4 = **64 bytes**; máximo = 6 + 6 + 2 + 1500 + 4 = **1.518 bytes** (1.522 com tag VLAN). O mínimo de 64 bytes existe para garantir a detecção de colisões no [[CSMA-CD]]. Além do quadro, o meio carrega o preâmbulo (8 B) e o intervalo entre quadros (IFG, 12 B).

O receptor descarta quadros com FCS inválido (erros de CRC), quadros menores que 64 B (*runts*) e maiores que o máximo (*giants*).

## Exemplo prático
> [!example] Quadro ARP
> Um ARP request ocupa apenas 28 bytes de payload. Para chegar ao mínimo de 46, o Ethernet acrescenta **18 bytes de padding**. O quadro: 14 (cabeçalho) + 46 + 4 = **64 bytes**.
>
> No Wireshark, filtre `eth.type == 0x0806` para ver ARP e `eth.dst == ff:ff:ff:ff:ff:ff` para broadcasts.
>
> **Taxa máxima de quadros em 1 Gbps:** cada quadro mínimo ocupa 64 + 8 + 12 = 84 bytes = 672 bits no fio. 1.000.000.000 / 672 ≈ **1.488.095 quadros por segundo**.

## Boas práticas
- Padronize o MTU em todo o caminho; com VPN ou VXLAN, calcule o MTU efetivo.
- Monitore contadores de runts, giants e CRC em interfaces.
- Habilite jumbo frames somente em redes de armazenamento e datacenter, de ponta a ponta.

## Erros comuns
> [!warning] Cuidado
> - Esquecer que a tag 802.1Q acrescenta 4 bytes e pode gerar *giants* em equipamentos antigos.
> - Confundir MTU (payload, 1.500) com tamanho do quadro (1.518).
> - Esperar ver preâmbulo e FCS na captura: a NIC costuma removê-los antes de entregar ao Wireshark.

## Referências para aprofundar
- IEEE 802.3 (cláusula 3, estrutura do quadro MAC).
- Registro de EtherTypes da IANA e IEEE.

## Veja também
[[Padroes Ethernet]] · [[Enderecamento MAC]] · [[Deteccao e correcao de erros]] · [[VLANs e 802.1Q]] · [[_MOC - Camada Fisica e Enlace]]

