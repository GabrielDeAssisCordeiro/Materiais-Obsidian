---
titulo: "HSRP e VRRP"
aliases:
  - "HSRP"
  - "VRRP"
  - "FHRP"
  - "GLBP"
  - "Redundância de gateway"
tags:
  - "redesdecomputadores"
  - "roteamento"
tipo: "protocolo"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[Roteamento entre VLANs]]"
  - "[[Tabela de roteamento]]"
  - "[[ARP]]"
  - "[[_MOC - Roteamento e Comutacao]]"
---

# HSRP e VRRP

## Resumo
Os hosts de uma LAN usam um único **gateway padrão**. Se esse router falhar, a rede perde a saída, mesmo havendo um segundo router disponível. Os protocolos de redundância do primeiro salto (**FHRP**), como **HSRP** (Cisco), **VRRP** (aberto, RFC 5798) e **GLBP** (Cisco), criam um **endereço IP virtual** compartilhado por dois ou mais routers; se o ativo falha, outro assume o IP virtual de forma transparente.

## Conceitos-chave
- **IP virtual e MAC virtual:** os hosts usam o IP virtual como gateway; o router ativo responde por ele.
- **Active/Standby (HSRP)** e **Master/Backup (VRRP).**
- **Prioridade:** padrão 100 (HSRP e VRRP); maior vence.
- **Preempt:** permite que o router de maior prioridade retome o papel ao voltar.
- **Hello e hold:** HSRP padrão 3 s / 10 s; VRRP anúncios a cada 1 s.
- **Tracking:** reduz a prioridade se um link ou rota importante cair.

## Como funciona
| Característica | HSRP | VRRP | GLBP |
|---|---|---|---|
| Padrão | Cisco (RFC 2281) | IETF (RFC 5798) | Cisco |
| Multicast | `224.0.0.2` (v1), `224.0.0.102` (v2); UDP 1985 | `224.0.0.18`; protocolo IP 112 | `224.0.0.102` |
| MAC virtual | `0000.0c07.acXX` (v1), `0000.0c9f.fXXX` (v2) | `0000.5e00.01XX` | Vários MACs |
| Balanceamento | Por grupos/VLANs | Por grupos/VLANs | Automático entre routers |

```mermaid
graph TD
  H[Hosts gateway 192.168.10.1] --> V((IP virtual 192.168.10.1))
  V --- A["R1 ativo 192.168.10.2 prioridade 110"]
  V --- B["R2 standby 192.168.10.3 prioridade 100"]
  A --- N[Rede externa]
  B --- N
```

Se R1 parar de enviar Hellos por 10 s (hold time), R2 assume o IP e o MAC virtuais e envia um **ARP gratuito** para atualizar os switches. Os hosts continuam usando o mesmo gateway.

## Exemplo prático
```cisco
! R1 (preferido)
R1(config)# interface gigabitEthernet 0/0
R1(config-if)# ip address 192.168.10.2 255.255.255.0
R1(config-if)# standby version 2
R1(config-if)# standby 10 ip 192.168.10.1
R1(config-if)# standby 10 priority 110
R1(config-if)# standby 10 preempt
! R2 (reserva)
R2(config-if)# ip address 192.168.10.3 255.255.255.0
R2(config-if)# standby version 2
R2(config-if)# standby 10 ip 192.168.10.1
R1# show standby brief
```
> [!example] Eleição
> R1 (prioridade 110) é **Active**; R2 (100), **Standby**. Ao derrubar a interface de R1, R2 vira Active em cerca de 10 s (ou menos com timers ajustados). Com `preempt`, R1 reassume quando volta.

## Boas práticas
- Alinhe o papel de gateway ativo com a raiz do STP da mesma VLAN, para evitar caminhos subótimos.
- Ajuste timers (hello 1 s, hold 3 s) quando a convergência rápida for exigida.
- Use `track` para diminuir a prioridade se o uplink cair.
- Autentique os grupos FHRP.

## Erros comuns
> [!warning] Cuidado
> - Configurar o IP físico do router igual ao IP virtual.
> - Esquecer `preempt`: o roteador reserva continua ativo mesmo após o principal voltar.
> - Grupos com números ou versões diferentes nas pontas.

## Referências para aprofundar
- RFC 5798 (VRRPv3), RFC 2281 (HSRP).
- Cisco: *First Hop Redundancy Protocols Configuration Guide*.

## Veja também
[[Roteamento entre VLANs]] · [[Tabela de roteamento]] · [[ARP]] · [[_MOC - Roteamento e Comutacao]]

