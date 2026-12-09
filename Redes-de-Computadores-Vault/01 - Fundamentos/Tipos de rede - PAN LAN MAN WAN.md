---
titulo: "Tipos de rede: PAN, LAN, MAN e WAN"
aliases:
  - "PAN"
  - "LAN"
  - "MAN"
  - "WAN"
  - "WLAN"
  - "Classificação por alcance"
tags:
  - "redesdecomputadores"
  - "fundamentos"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-19"
relacionados:
  - "[[O que e uma rede]]"
  - "[[Topologias de rede]]"
  - "[[Meios de transmissao]]"
  - "[[_MOC - Fundamentos]]"
---

# Tipos de rede: PAN, LAN, MAN e WAN

## Resumo
As redes são classificadas por **alcance geográfico** e, por consequência, por tecnologias, velocidades, custos e responsabilidades de administração. As quatro categorias clássicas são PAN, LAN, MAN e WAN. A classificação orienta a escolha de meios de transmissão e de protocolos.

## Conceitos-chave
- **PAN (Personal Area Network):** alcance de poucos metros em torno de uma pessoa. Exemplos: Bluetooth entre celular e fone, NFC.
- **LAN (Local Area Network):** abrange uma casa, sala, prédio ou campus. Tipicamente Ethernet e Wi-Fi, alta velocidade (1 a 100 Gbps), administrada por uma única organização.
- **MAN (Metropolitan Area Network):** cobre uma cidade ou região metropolitana. Exemplos: anel de fibra de um provedor municipal, redes de TV a cabo.
- **WAN (Wide Area Network):** cobre países e continentes e usa infraestrutura de operadoras (MPLS, fibra, satélite, links dedicados).
- **WLAN:** LAN sem fio (Wi-Fi, ver [[Meios de transmissao]]).
- **Intranet, extranet e Internet:** uso restrito à organização; compartilhado com parceiros; rede pública global.

## Como funciona

| Tipo | Alcance típico | Velocidade típica | Tecnologias | Quem administra |
|---|---|---|---|---|
| PAN | até ~10 m | kbps a poucos Mbps | Bluetooth, NFC, Zigbee | O próprio usuário |
| LAN | até alguns km (campus) | 100 Mbps a 100 Gbps | Ethernet, Wi-Fi | Uma organização |
| MAN | dezenas de km | 100 Mbps a 100 Gbps | Fibra em anel, Metro Ethernet | Operadora ou prefeitura |
| WAN | centenas a milhares de km | 1 Mbps a centenas de Gbps | MPLS, fibra óptica, satélite, SD-WAN | Operadoras |

```mermaid
graph TD
    PAN[PAN: fone + celular] --> LAN[LAN: casa ou escritório]
    LAN --> MAN[MAN: rede do provedor na cidade]
    MAN --> WAN[WAN: backbone nacional e internacional]
    WAN --> INT((Internet))
```

Uma LAN geralmente aparece como **domínio de broadcast** único (ou vários, se segmentada por VLANs), enquanto uma WAN conecta diversas LANs por routers. Em uma WAN, o enlace tem **latência** maior (propagação) e custo por Mbps mais alto, então a engenharia de tráfego e a QoS ganham importância.

## Exemplo prático
> [!example] Empresa com três filiais
> A matriz em São Paulo tem uma LAN Gigabit com switches e Wi-Fi. A filial no Rio e a do Recife têm LANs menores. As três são interligadas por uma **WAN** (links MPLS ou VPN sobre Internet). Em São Paulo, o provedor entrega o acesso por um anel metropolitano (**MAN**). Os funcionários usam fones Bluetooth (**PAN**).

## Boas práticas
- Dimensione a LAN pensando no crescimento (pontos de rede, portas de uplink, VLANs).
- Em WAN, contrate redundância de operadoras e monitore SLA (disponibilidade, latência, perda).
- Documente quais segmentos são de responsabilidade interna e quais são da operadora.

## Erros comuns
> [!warning] Cuidado
> - Os limites de alcance são **convenções**, não regras: um campus grande pode ter uma "CAN" (Campus Area Network) e um datacenter uma "SAN" (Storage Area Network, que não é a mesma coisa que PAN).
> - Confundir WAN com Internet. A Internet é uma interconexão de muitas WANs, MANs e LANs.

## Referências para aprofundar
- Tanenbaum & Wetherall, seção sobre classificação de redes.
- IEEE 802.3 (Ethernet), 802.11 (Wi-Fi), 802.15 (PAN).

## Veja também
[[O que e uma rede]] · [[Topologias de rede]] · [[Meios de transmissao]] · [[Desempenho de redes]] · [[_MOC - Fundamentos]]

