---
titulo: "DHCPv6"
aliases:
  - "DHCPv6"
  - "Prefix Delegation"
  - "DHCP para IPv6"
tags:
  - "redesdecomputadores"
  - "ipv6"
tipo: "protocolo"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[DHCP]]"
  - "[[SLAAC e transicao para IPv6]]"
  - "[[IPv6 formato e tipos de endereco]]"
  - "[[_MOC - Camada de Rede e Enderecamento]]"
---

# DHCPv6

## Resumo
O **DHCPv6** (RFC 8415) é o serviço de configuração dinâmica para IPv6. Diferentemente do DHCP para IPv4, **não entrega o gateway padrão**, que vem sempre do *Router Advertisement* (ver [[SLAAC e transicao para IPv6]]). Pode atuar em modo **stateful** (atribui endereços e controla leases) ou **stateless** (só entrega parâmetros como DNS). Também faz **delegação de prefixos** (*Prefix Delegation*, PD) a routers de clientes.

## Conceitos-chave
- **Portas UDP:** cliente **546**, servidor **547**. Mensagens a `ff02::1:2` (todos os agentes DHCP em link-local).
- **DUID:** identificador único do cliente (não depende do MAC); **IAID** identifica a interface.
- **IA_NA / IA_TA / IA_PD:** associações de endereços não temporários, temporários e de prefixos.
- **Stateful:** flag **M=1** no RA; o servidor controla quem tem qual endereço.
- **Stateless:** flag **O=1**; o endereço vem de SLAAC e o DHCPv6 apenas informa DNS e domínio (`Information-Request`).
- **Prefix Delegation:** o provedor delega, por exemplo, um `/56` ou `/60` ao roteador residencial, que o fatia em `/64`.

## Como funciona
Troca em 4 mensagens (stateful): **Solicit → Advertise → Request → Reply**. Existe também o *Rapid Commit* (2 mensagens).

```mermaid
sequenceDiagram
    participant C as Cliente
    participant S as Servidor DHCPv6
    C->>S: SOLICIT (ff02::1:2)
    S-->>C: ADVERTISE (oferta)
    C->>S: REQUEST
    S-->>C: REPLY (endereço, DNS, lifetimes)
```

| Aspecto | DHCPv4 | DHCPv6 |
|---|---|---|
| Portas | 67 / 68 | 547 / 546 |
| Descoberta | Broadcast | Multicast `ff02::1:2` |
| Gateway padrão | Sim (opção 3) | **Não** (vem do RA) |
| Identificação | MAC (chaddr) | DUID |
| Mensagens | DORA | Solicit, Advertise, Request, Reply |
| Delegação de prefixo | Não | Sim (IA_PD) |

## Exemplo prático
```cisco
Router(config)# ipv6 dhcp pool LAN-V6
Router(config-dhcpv6)# address prefix 2001:db8:acad:1::/64
Router(config-dhcpv6)# dns-server 2001:4860:4860::8888
Router(config-dhcpv6)# domain-name exemplo.local
Router(config)# interface gigabitEthernet 0/0
Router(config-if)# ipv6 dhcp server LAN-V6
Router(config-if)# ipv6 nd managed-config-flag
```
O comando `ipv6 nd managed-config-flag` define M=1 nos RAs, orientando clientes a usar DHCPv6. Para stateless, use `ipv6 nd other-config-flag`.

> [!example] Residência
> O provedor entrega ao roteador doméstico, via DHCPv6-PD, o prefixo `2001:db8:1200::/56`. O roteador cria até 2⁸ = **256 sub-redes /64** (por exemplo, rede principal, convidados e IoT) e as anuncia via RA.

## Boas práticas
- Prefira SLAAC para endereços e DHCPv6 stateless para DNS, salvo exigência de auditoria (aí use stateful).
- Em redes corporativas, registre DUID e endereços nos logs para rastreabilidade.
- Proteja contra servidores DHCPv6 falsos (DHCPv6 Guard).

## Erros comuns
> [!warning] Cuidado
> - Esperar que o DHCPv6 entregue o gateway.
> - Android não suporta DHCPv6 stateful para endereços: depende de SLAAC.
> - Liberar 546/547 no firewall em apenas um sentido.

## Referências para aprofundar
- RFC 8415 (DHCPv6), RFC 3633 / 8415 (PD), RFC 7084 (CPE IPv6).
- Documentação do ISC Kea.

## Veja também
[[DHCP]] · [[SLAAC e transicao para IPv6]] · [[IPv6 formato e tipos de endereco]] · [[_MOC - Camada de Rede e Enderecamento]]

