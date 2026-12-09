---
titulo: "Virtualização de redes"
aliases:
  - "Virtualização de redes"
  - "Open vSwitch"
  - "Network namespaces"
  - "VRF"
  - "Overlay e underlay"
tags:
  - "redesdecomputadores"
  - "virtualizacao"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[VLANs e 802.1Q]]"
  - "[[Switches e tabela MAC]]"
  - "[[SDN e OpenFlow]]"
  - "[[_MOC - Redes Modernas]]"
---

# Virtualização de redes

## Resumo
A **virtualização de redes** cria redes **lógicas** independentes sobre uma infraestrutura física compartilhada, com isolamento, endereçamento próprio e políticas separadas. Do nível mais simples (VLANs e VRFs) ao mais amplo (redes overlay em datacenters e nuvens), é a base para servidores virtuais, containers, nuvem e multi-inquilino (*multi-tenancy*).

## Conceitos-chave
- **VLAN:** virtualização de camada 2 ([[VLANs e 802.1Q]]). **VRF (Virtual Routing and Forwarding):** múltiplas tabelas de roteamento isoladas no mesmo router, permitindo endereços sobrepostos.
- **Switch virtual:** comuta quadros entre máquinas virtuais (Linux bridge, **Open vSwitch**, vSwitch do VMware/Hyper-V).
- **Interfaces virtuais:** `veth` (par ligado como um cabo), `tap/tun` (para VMs e VPNs), `macvlan`, `bridge`.
- **Network namespace:** isolamento da pilha de rede no Linux (interfaces, rotas, regras próprias); base dos containers.
- **Modos de rede em hypervisors:** *bridge* (a VM aparece na LAN), **NAT** (a VM usa o IP do host) e *host-only* (apenas host e VMs).
- **Overlay vs. underlay:** o **underlay** é a rede física IP; o **overlay** é a rede lógica encapsulada sobre ele (VXLAN, GRE, Geneve, WireGuard).
- **SR-IOV e DPDK:** aceleram o desempenho de rede de VMs, contornando o hypervisor ou o kernel.

## Como funciona
```mermaid
graph TD
  subgraph Host físico
    VM1[VM 1] --- BR[Switch virtual / Open vSwitch]
    VM2[VM 2] --- BR
    C1[Container] --- BR
    BR --- NIC[NIC física]
  end
  NIC --- SW[Switch físico: trunk VLANs]
```

| Técnica | Camada | Isola | Exemplo |
|---|---|---|---|
| VLAN | 2 | Domínio de broadcast | Departamentos |
| VRF | 3 | Tabela de roteamento | Clientes de um provedor |
| Namespace | Pilha completa | Interfaces, rotas e firewall | Containers |
| Overlay (VXLAN) | 2 sobre 3 | Redes de inquilinos em datacenter | Nuvem privada |
| VPN | 3 | Tráfego criptografado entre sites | WireGuard, IPsec |

Cada VM/container tem uma interface virtual conectada ao switch virtual, que por sua vez usa a NIC física (trunk com várias VLANs) para falar com a rede.

## Exemplo prático
```bash
# Duas redes virtuais isoladas ligadas por um par veth (sem hardware algum)
sudo ip netns add ns1 && sudo ip netns add ns2
sudo ip link add veth1 type veth peer name veth2
sudo ip link set veth1 netns ns1 && sudo ip link set veth2 netns ns2
sudo ip -n ns1 addr add 10.0.0.1/24 dev veth1 && sudo ip -n ns1 link set veth1 up
sudo ip -n ns2 addr add 10.0.0.2/24 dev veth2 && sudo ip -n ns2 link set veth2 up
sudo ip netns exec ns1 ping -c 2 10.0.0.2

# Switch virtual com Open vSwitch
sudo ovs-vsctl add-br br0
sudo ovs-vsctl add-port br0 tap0 tag=10      # porta de acesso na VLAN 10
sudo ovs-vsctl show
```
```cisco
! VRFs: dois clientes com o mesmo endereço no mesmo router
ip vrf CLIENTE-A
ip vrf CLIENTE-B
interface g0/1
 ip vrf forwarding CLIENTE-A
 ip address 192.168.1.1 255.255.255.0
interface g0/2
 ip vrf forwarding CLIENTE-B
 ip address 192.168.1.1 255.255.255.0
```
> [!example] Isolamento
> Os namespaces `ns1` e `ns2` só se comunicam pela veth; do ponto de vista de `ns1`, a máquina real e as demais redes não existem. É o mesmo princípio usado pelos containers.

## Boas práticas
- Padronize um **modelo de rede virtual** (nomes de redes, VLANs, VRFs) e documente-o.
- Separe o tráfego de **gerência**, **migração** e **dados** em redes distintas nos hypervisors.
- Controle o tráfego entre VMs com firewalls distribuídos ou *security groups*.
- Dimensione o **MTU** do underlay para acomodar o encapsulamento do overlay.

## Erros comuns
> [!warning] Cuidado
> - VLAN não liberada no trunk entre o host virtualizado e o switch físico.
> - MTU do overlay maior que o do underlay (fragmentação e quedas).
> - Esquecer que VMs em modo *bridge* expõem endereços MAC adicionais (port security pode bloquear).
> - Misturar produção e laboratório na mesma rede virtual.

## Referências para aprofundar
- Documentação do Open vSwitch, Linux `ip-netns(8)`, RFC 4364 (VRF/BGP-MPLS VPN).
- Kurose & Ross, cap. 8.

## Veja também
[[SDN e OpenFlow]] · [[VLANs e 802.1Q]] · [[Datacenter spine-leaf e VXLAN]] · [[Containers e redes]] · [[_MOC - Redes Modernas]]

