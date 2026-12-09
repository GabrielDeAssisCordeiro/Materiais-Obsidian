---
titulo: "IPv6: formato e tipos de endereço"
aliases:
  - "IPv6"
  - "Endereços IPv6"
  - "RFC 8200"
  - "Link-local"
  - "Global unicast"
tags:
  - "redesdecomputadores"
  - "ipv6"
tipo: "protocolo"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[SLAAC e transicao para IPv6]]"
  - "[[IPv4 cabecalho]]"
  - "[[ICMP]]"
  - "[[_MOC - Camada de Rede e Enderecamento]]"
---

# IPv6: formato e tipos de endereço

## Resumo
O **IPv6** (RFC 8200) usa endereços de **128 bits** (cerca de 3,4 × 10³⁸ endereços), resolvendo o esgotamento do IPv4. Além do espaço maior, simplifica o cabeçalho, elimina o broadcast, torna obrigatório o suporte a multicast e incorpora autoconfiguração (SLAAC).

## Conceitos-chave
- **Formato:** 8 grupos de 16 bits em hexadecimal separados por `:`. Ex.: `2001:0db8:0000:0000:0000:ff00:0042:8329`.
- **Compressão:** zeros à esquerda de cada grupo podem ser omitidos e **uma** sequência de grupos zero consecutivos vira `::`. O exemplo acima fica `2001:db8::ff00:42:8329`.
- **Prefixo e ID de interface:** o padrão é `/64` (64 bits de rede + 64 de interface).
- **Tipos de endereço:** unicast, multicast e anycast. **Não há broadcast.**
- **Escopos:** global, link-local, local único.

## Como funciona
| Tipo | Prefixo | Observação |
|---|---|---|
| Global unicast | `2000::/3` | Roteável na Internet |
| Link-local | `fe80::/10` | Obrigatório em toda interface; não roteado |
| Unique local (ULA) | `fc00::/7` (usa-se `fd00::/8`) | Equivalente ao espaço privado |
| Multicast | `ff00::/8` | `ff02::1` todos os nós; `ff02::2` todos os routers |
| Loopback | `::1/128` | Equivalente a 127.0.0.1 |
| Não especificado | `::/128` | Origem antes de ter endereço |
| Documentação | `2001:db8::/32` | Para exemplos (RFC 3849) |

**Hierarquia típica:** o provedor recebe um `/32`; o cliente recebe `/48` (ou `/56` em residências); cada sub-rede é `/64`. Um `/48` oferece 2¹⁶ = **65.536 sub-redes /64**.

Cabeçalho IPv6 (fixo, 40 bytes): Version (4), Traffic Class (8), Flow Label (20), Payload Length (16), **Next Header** (8, equivalente ao Protocol), **Hop Limit** (8, equivalente ao TTL), Source (128) e Destination (128). Sem checksum de cabeçalho e **sem fragmentação por routers** (só pela origem). Opções ficam em *extension headers*.

```mermaid
graph LR
  A["2001:db8:acad::/48 (site)"] --> B["2001:db8:acad:1::/64 VLAN 10"]
  A --> C["2001:db8:acad:2::/64 VLAN 20"]
  A --> D["2001:db8:acad:ffff::/64 Enlaces"]
```

## Exemplo prático
> [!example] Compressão passo a passo
> Endereço: `2001:0DB8:0000:0000:0000:0000:0000:0001`
> 1. Remova zeros à esquerda: `2001:DB8:0:0:0:0:0:1`
> 2. Substitua a maior sequência de grupos 0 por `::` → `2001:DB8::1`
>
> Expansão: `fe80::1` → `fe80:0000:0000:0000:0000:0000:0000:0001`.
>
> **Prefixo:** `2001:db8:acad:1::/64`: os 64 primeiros bits (`2001:0db8:acad:0001`) são a rede.

```cisco
Router(config)# ipv6 unicast-routing
Router(config)# interface gigabitEthernet 0/0
Router(config-if)# ipv6 address 2001:db8:acad:1::1/64
Router(config-if)# ipv6 address fe80::1 link-local
Router# show ipv6 interface brief
```

## Boas práticas
- Use `/64` em todas as LANs (SLAAC depende dele); `/127` ou `/64` em enlaces ponto a ponto (RFC 6164).
- Não bloqueie ICMPv6: ele é essencial (NDP, PMTUD).
- Mantenha dual-stack até que a maioria dos serviços esteja em IPv6.

## Erros comuns
> [!warning] Cuidado
> - Usar `::` duas vezes no mesmo endereço (ambíguo e inválido).
> - Tentar sub-redes menores que /64 em LANs com SLAAC.
> - Esquecer o escopo (`%interface`) ao usar endereços link-local (`ping fe80::1%eth0`).

## Referências para aprofundar
- RFC 8200 (IPv6), RFC 4291 (arquitetura de endereçamento), RFC 5952 (representação textual).
- Hagen, *IPv6 Essentials*.

## Veja também
[[SLAAC e transicao para IPv6]] · [[IPv4 cabecalho]] · [[ICMP]] · [[DHCPv6]] · [[_MOC - Camada de Rede e Enderecamento]]

