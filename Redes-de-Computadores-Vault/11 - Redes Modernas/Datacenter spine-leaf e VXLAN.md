---
titulo: "Datacenter: spine-leaf e VXLAN"
aliases:
  - "Spine-leaf"
  - "VXLAN"
  - "EVPN"
  - "Clos"
  - "VTEP"
  - "Datacenter"
tags:
  - "redesdecomputadores"
  - "redes-modernas"
tipo: "protocolo"
nivel: "avancado"
criado: "2026-11-19"
relacionados:
  - "[[Virtualizacao de redes]]"
  - "[[BGP e sistemas autonomos]]"
  - "[[VLANs e 802.1Q]]"
  - "[[_MOC - Redes Modernas]]"
---

# Datacenter: spine-leaf e VXLAN

## Resumo
Os datacenters modernos geram muito tráfego **leste-oeste** (servidor a servidor). A arquitetura tradicional de três camadas (acesso, distribuição, núcleo) com STP não escala bem para isso. A topologia **spine-leaf** (rede de Clos) oferece caminhos múltiplos e latência previsível, e o **VXLAN** estende redes de camada 2 sobre uma infraestrutura de camada 3, superando o limite de 4.094 VLANs.

## Conceitos-chave
- **Leaf:** switch de acesso, onde se conectam servidores, firewalls e balanceadores.
- **Spine:** switch de agregação; **cada leaf liga a todos os spines**; spines não se ligam entre si, nem os leaves.
- **ECMP:** roteamento por múltiplos caminhos de mesmo custo; todos os enlaces são usados (sem STP).
- **Relação de sobreassinatura (*oversubscription*):** banda de servidores / banda de uplinks.
- **Underlay:** rede IP física (OSPF ou eBGP) com enlaces ponto a ponto roteados.
- **Overlay VXLAN (RFC 7348):** encapsula quadros Ethernet em **UDP porta 4789**. O **VNI** (24 bits) identifica o segmento: 2²⁴ = **16.777.216** redes (contra 4.094 VLANs).
- **VTEP (*VXLAN Tunnel Endpoint*):** ponto que encapsula/desencapsula (normalmente o leaf ou o hypervisor).
- **BGP EVPN (RFC 7432):** plano de controle que distribui MACs e IPs entre VTEPs, evitando inundação.
- **Gateway anycast distribuído:** o mesmo IP de gateway em todos os leaves.

## Como funciona
```mermaid
graph TD
  S1[Spine 1] --- L1[Leaf 1]
  S1 --- L2[Leaf 2]
  S1 --- L3[Leaf 3]
  S2[Spine 2] --- L1
  S2 --- L2
  S2 --- L3
  L1 --- SV1[Servidores A]
  L2 --- SV2[Servidores B]
  L3 --- SV3[Servidores C]
```

Qualquer servidor alcança outro em **2 saltos** de switch no máximo (leaf → spine → leaf), e há tantos caminhos quanto spines.

Pacote VXLAN: `Ethernet externo | IP externo | UDP 4789 | VXLAN (VNI) | Ethernet original + dados`. O encapsulamento acrescenta **50 bytes** (14 de Ethernet + 20 de IP + 8 de UDP + 8 de VXLAN), então o underlay precisa de MTU ≥ 1.550 (na prática, **jumbo frames de 9.000**).

| Aspecto | Três camadas + STP | Spine-leaf + VXLAN/EVPN |
|---|---|---|
| Caminhos | Poucos (STP bloqueia enlaces) | Todos ativos (ECMP) |
| Tráfego dominante | Norte-sul | Leste-oeste |
| Latência | Variável | Previsível (2 saltos) |
| Escala | Limitada | Horizontal (acrescente spines/leaves) |
| Segmentos L2 | 4.094 VLANs | 16,7 milhões de VNIs |
| Mobilidade de VM | Restrita à VLAN | Mesmo L2 em qualquer rack |

## Exemplo prático
> [!example] Dimensionamento
> **Enlaces:** 8 leaves × 4 spines = **32 enlaces** (cada leaf liga aos 4 spines).
> **Oversubscription:** cada leaf com 48 portas de 25 Gbps para servidores (1.200 Gbps) e 6 uplinks de 100 Gbps (600 Gbps): 1.200 / 600 = **2:1**. Com 12 uplinks (1.200 Gbps), a relação cai para 1:1 (não bloqueante).
> **ECMP:** entre dois leaves existem **4 caminhos** de custo igual (um por spine); o tráfego é distribuído por hash de fluxo.

```bash
# VXLAN simples em Linux (ponto a ponto): VNI 100
sudo ip link add vxlan100 type vxlan id 100 dstport 4789 local 10.0.0.1 remote 10.0.0.2 dev eth0
sudo ip addr add 192.168.100.1/24 dev vxlan100
sudo ip link set vxlan100 up
sudo ip link set eth0 mtu 1550             # ou use mtu 9000 no underlay
```
```text
# Wireshark: filtro   vxlan   (UDP 4789); veja o campo "VXLAN Network Identifier (VNI)"
```

## Boas práticas
- Use enlaces roteados ponto a ponto (/31) no underlay, com OSPF ou eBGP, e **BFD** para detecção rápida de falhas.
- Padronize o **MTU** (9.000 no underlay) e valide ponta a ponta.
- Adote EVPN com *anycast gateway*; documente o mapeamento VLAN ↔ VNI ↔ VRF.
- Projete a oversubscription conforme a carga (armazenamento e IA exigem 1:1).
- Automatize a configuração (templates, IaC).

## Erros comuns
> [!warning] Cuidado
> - **MTU insuficiente** no underlay: o tráfego do overlay é fragmentado ou descartado.
> - Ligar leaf a leaf ou spine a spine, quebrando o desenho.
> - Inundação de BUM sem EVPN em redes grandes.
> - Misturar velocidades sem planejar o ECMP (hash desigual).

## Referências para aprofundar
- RFC 7348 (VXLAN), RFC 7432 e RFC 8365 (EVPN); Clos, *A study of non-blocking switching networks*.
- Cisco/Arista/Juniper: guias de projeto de datacenter spine-leaf.

## Veja também
[[Virtualizacao de redes]] · [[BGP e sistemas autonomos]] · [[VLANs e 802.1Q]] · [[Agregacao de links LACP]] · [[_MOC - Redes Modernas]]

