---
titulo: "Roteamento entre VLANs"
aliases:
  - "Inter-VLAN routing"
  - "Router-on-a-stick"
  - "SVI"
  - "Switch L3"
tags:
  - "redesdecomputadores"
  - "roteamento"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[VLANs e 802.1Q]]"
  - "[[Trunking]]"
  - "[[Switches e tabela MAC]]"
  - "[[_MOC - Roteamento e Comutacao]]"
---

# Roteamento entre VLANs

## Resumo
Hosts em **VLANs diferentes** pertencem a sub-redes diferentes e só se comunicam por meio de um dispositivo de camada 3. Há dois métodos principais: **router-on-a-stick** (um router com subinterfaces 802.1Q em um único trunk) e **switch de camada 3** com interfaces virtuais (**SVIs**). O segundo é o padrão em redes corporativas por desempenho e simplicidade.

## Conceitos-chave
- **Gateway por VLAN:** cada VLAN tem um IP de gateway (o router ou a SVI).
- **Subinterface:** interface lógica `g0/0.10` associada à VLAN 10 com `encapsulation dot1Q 10`.
- **SVI (Switch Virtual Interface):** `interface vlan 10` com endereço IP; exige `ip routing` no switch.
- **Porta roteada (no switchport):** porta de switch L3 convertida em interface de router.
- **VLAN nativa na subinterface:** `encapsulation dot1Q 99 native`.
- **Método legado:** uma interface física do router por VLAN (não escala).

## Como funciona
**Router-on-a-stick:** o switch conecta ao router por um trunk; o quadro do host da VLAN 10 sobe tagueado, o router o recebe na subinterface `.10`, consulta a tabela de rotas e o devolve tagueado com a VLAN 20 pelo mesmo cabo. O enlace fica sujeito a gargalo, pois o tráfego entre VLANs passa duas vezes no mesmo link.

```mermaid
graph TD
  PC10["PC VLAN 10 192.168.10.10"] --- SW[Switch]
  PC20["PC VLAN 20 192.168.20.10"] --- SW
  SW -- "Trunk 802.1Q" --- R["Router: g0/0.10 e g0/0.20"]
```

**Switch L3:** a decisão de roteamento é feita em hardware (ASIC/CEF) dentro do próprio switch, em velocidade de linha.

| Característica | Router-on-a-stick | Switch L3 (SVI) |
|---|---|---|
| Desempenho | Limitado ao enlace trunk | Alto (hardware) |
| Custo | Baixo | Mais alto |
| Escalabilidade | Baixa | Alta |
| Uso típico | Filiais pequenas, laboratórios | Campus e datacenter |

## Exemplo prático
```cisco
! Router-on-a-stick
Router(config)# interface gigabitEthernet 0/0
Router(config-if)# no shutdown
Router(config)# interface gigabitEthernet 0/0.10
Router(config-subif)# encapsulation dot1Q 10
Router(config-subif)# ip address 192.168.10.1 255.255.255.0
Router(config)# interface gigabitEthernet 0/0.20
Router(config-subif)# encapsulation dot1Q 20
Router(config-subif)# ip address 192.168.20.1 255.255.255.0

! Switch L3
Switch(config)# ip routing
Switch(config)# interface vlan 10
Switch(config-if)# ip address 192.168.10.1 255.255.255.0
Switch(config-if)# no shutdown
Switch(config)# interface vlan 20
Switch(config-if)# ip address 192.168.20.1 255.255.255.0
Switch# show ip route
```
> [!example] Teste
> Do PC da VLAN 10, `ping 192.168.20.10`. Se falhar, confira: gateway do host, VLAN criada e permitida no trunk, SVI `up/up` (a VLAN precisa de ao menos uma porta ativa) e `ip routing` ativo.

## Boas práticas
- Padronize o último octeto do gateway (ex.: `.1`) em todas as VLANs.
- Aplique ACLs nas SVIs para controlar o tráfego entre VLANs.
- Use redundância de gateway (HSRP/VRRP) em redes importantes.

## Erros comuns
> [!warning] Cuidado
> - Trunk sem a VLAN permitida: a subinterface fica sem tráfego.
> - Esquecer `no shutdown` na interface física pai.
> - SVI em `down/down` por falta de portas ativas na VLAN.
> - Esquecer `ip routing` no switch L3.

## Referências para aprofundar
- Cisco: *Configuring InterVLAN Routing*.
- IEEE 802.1Q.

## Veja também
[[VLANs e 802.1Q]] · [[Trunking]] · [[HSRP e VRRP]] · [[Tabela de roteamento]] · [[_MOC - Roteamento e Comutacao]]

