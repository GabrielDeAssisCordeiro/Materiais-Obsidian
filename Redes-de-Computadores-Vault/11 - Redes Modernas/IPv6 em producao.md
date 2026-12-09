---
titulo: "IPv6 em produção"
aliases:
  - "IPv6 em produção"
  - "Dual stack"
  - "IPv6-only"
  - "NAT64"
  - "Plano de endereçamento IPv6"
tags:
  - "redesdecomputadores"
  - "ipv6"
tipo: "conceito"
nivel: "avancado"
criado: "2026-11-19"
relacionados:
  - "[[IPv6 formato e tipos de endereco]]"
  - "[[SLAAC e transicao para IPv6]]"
  - "[[DHCPv6]]"
  - "[[_MOC - Redes Modernas]]"
---

# IPv6 em produção

## Resumo
Implantar IPv6 em produção vai além de habilitar endereços: exige **plano de endereçamento**, **roteamento**, **segurança do primeiro salto**, **DNS**, **firewall** e **monitoramento**. O caminho mais usado é o **dual stack** (IPv4 e IPv6 juntos), evoluindo, quando possível, para redes **IPv6-only** com **NAT64/DNS64** para o legado.

## Conceitos-chave
- **Dual stack:** hosts e rede falam IPv4 e IPv6; o cliente escolhe por **Happy Eyeballs (RFC 8305)**, tentando ambos e preferindo o mais rápido.
- **IPv6-only + NAT64/DNS64:** a rede interna só usa IPv6; o NAT64 traduz para IPv4 quando o destino só tem IPv4.
- **Plano de endereçamento:** um prefixo **/48 por site** (ou /56), **/64 por VLAN**, e organização por **limites de nibble** (múltiplos de 4 bits) para facilitar a sumarização.
- **Enlaces ponto a ponto:** `/127` (RFC 6164) ou `/64`.
- **Roteamento:** **OSPFv3**, **IS-IS** ou **MP-BGP** (família IPv6).
- **Segurança do primeiro salto (FHS):** **RA Guard**, **DHCPv6 Guard**, **ND Inspection** e **Source Guard**, equivalentes ao DHCP snooping/DAI do IPv4.
- **ICMPv6:** não deve ser bloqueado indiscriminadamente (NDP, PMTUD).
- **Endereços temporários (RFC 8981):** privacidade; exigem **correlação de logs** por MAC/DHCPv6/NDP.
- **Aplicações e DNS:** registros **AAAA** e testes de IPv6 de ponta a ponta.

## Como funciona
Roteiro de implantação típico: (1) inventário e auditoria de IPv6 (equipamentos, aplicações, segurança); (2) obter prefixo do provedor/RIR (no Brasil, via LACNIC ou o provedor); (3) definir o plano; (4) habilitar IPv6 no núcleo e na borda; (5) dual stack nas VLANs; (6) DNS (AAAA); (7) segurança (ACLs IPv6, FHS); (8) monitoramento e (9) migração gradual.

```mermaid
flowchart LR
  A[Auditoria] --> B[Plano de endereçamento]
  B --> C[Borda e núcleo com IPv6]
  C --> D[Dual stack nas VLANs]
  D --> E[DNS AAAA e serviços externos]
  E --> F[Segurança de primeiro salto e ACLs]
  F --> G[Monitoramento e métricas]
  G --> H[Redução gradual do IPv4]
```

Plano de endereçamento de exemplo, prefixo `2001:db8:acad::/48`, usando o ID da VLAN como 4º grupo:

| VLAN | Finalidade | Prefixo IPv6 | IPv4 equivalente |
|---|---|---|---|
| 10 | Usuários | `2001:db8:acad:10::/64` | 192.168.10.0/24 |
| 20 | Voz | `2001:db8:acad:20::/64` | 192.168.20.0/24 |
| 30 | Convidados | `2001:db8:acad:30::/64` | 192.168.30.0/24 |
| 100 | Servidores | `2001:db8:acad:100::/64` | 10.0.100.0/24 |
| — | Enlaces P2P | `2001:db8:acad:ffff::/64` (fatiado em /127) | /30 |

Um `/48` comporta 2¹⁶ = **65.536 sub-redes /64**, o que dispensa a economia de endereços típica do IPv4.

## Exemplo prático
```cisco
! Dual stack + OSPFv3 + proteção de primeiro salto
Router(config)# ipv6 unicast-routing
Router(config)# interface vlan 10
Router(config-if)# ip address 192.168.10.1 255.255.255.0
Router(config-if)# ipv6 address 2001:db8:acad:10::1/64
Router(config-if)# ipv6 nd prefix 2001:db8:acad:10::/64 86400 3600
Router(config)# ipv6 router ospf 1
Router(config-rtr)# router-id 1.1.1.1
Router(config)# interface g0/0
Router(config-if)# ipv6 ospf 1 area 0

! Switch de acesso: RA Guard
Switch(config)# ipv6 nd raguard policy USUARIOS
Switch(config-nd-raguard)# device-role host
Switch(config)# interface range g0/1 - 24
Switch(config-if-range)# ipv6 nd raguard attach-policy USUARIOS
```
```bash
ping -6 2001:db8:acad:10::1
curl -6 -I https://ipv6.google.com
dig AAAA www.exemplo.com +short
ip -6 neigh                              # tabela de vizinhos (NDP)
```
> [!example] Verificação ponta a ponta
> Um site "tem IPv6" só se: (1) existe o registro AAAA, (2) o servidor escuta IPv6, (3) o firewall permite IPv6 (não só IPv4), (4) o caminho/ICMPv6 e o MTU funcionam. Teste de fora da rede com `curl -6` e ferramentas como o *test-ipv6.com*.

## Boas práticas
- Use **/64 em todas as LANs**; nunca subdivida abaixo disso em redes com SLAAC.
- Replique as políticas de segurança do IPv4 (firewall, ACLs, IPS); o IPv6 **ligado sem proteção** é uma porta aberta.
- Habilite **RA Guard** e **DHCPv6 Guard** nos switches de acesso; monitore RAs inesperados.
- Registre e correlacione endereços (NDP/DHCPv6) para auditoria, devido aos endereços temporários.
- Padronize a documentação (IPAM com IPv6) e as ferramentas de monitoramento.

## Erros comuns
> [!warning] Cuidado
> - Ativar IPv6 em hosts sem firewall IPv6 correspondente.
> - Bloquear ICMPv6 e quebrar NDP/PMTUD.
> - Planos de endereçamento "econômicos" que impedem a sumarização.
> - Esquecer o IPv6 em ACLs, logs, monitoramento e DNS reverso.
> - Dar a servidores públicos IPv6 sem AAAA coerente (ou AAAA sem serviço).

## Referências para aprofundar
- RFC 8200, RFC 6164, RFC 8305, RFC 8981, RFC 6146 (NAT64), RFC 7381 (*Enterprise IPv6 Deployment Guidelines*).
- LACNIC e IPv6.br (NIC.br): material de capacitação e boas práticas.

## Veja também
[[IPv6 formato e tipos de endereco]] · [[SLAAC e transicao para IPv6]] · [[DHCPv6]] · [[Seguranca de camada 2]] · [[_MOC - Redes Modernas]]

