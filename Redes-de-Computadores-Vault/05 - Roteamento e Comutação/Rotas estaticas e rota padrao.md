---
titulo: "Rotas estáticas e rota padrão"
aliases:
  - "Static route"
  - "Rota padrão"
  - "Default route"
  - "Floating static"
  - "ip route"
tags:
  - "redesdecomputadores"
  - "roteamento"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-19"
relacionados:
  - "[[Tabela de roteamento]]"
  - "[[Distancia administrativa e metricas]]"
  - "[[Subnetting e VLSM]]"
  - "[[_MOC - Roteamento e Comutacao]]"
---

# Rotas estáticas e rota padrão

## Resumo
**Rotas estáticas** são configuradas manualmente pelo administrador. São simples, previsíveis, consomem pouco processamento e não geram tráfego de controle, mas **não se adaptam a falhas** sozinhas. São ideais para redes pequenas, redes *stub* (com uma única saída) e rotas padrão para a Internet.

## Conceitos-chave
- **Rota estática de rede:** destino específico via next hop ou interface.
- **Rota padrão:** `0.0.0.0/0` (IPv4) e `::/0` (IPv6); encaminha tudo que não tem entrada específica.
- **Rota de host:** prefixo /32 (ou /128).
- **Rota flutuante (floating static):** rota estática de backup com **distância administrativa maior** que a do protocolo dinâmico; só entra se a principal sumir.
- **Rota de sumarização:** uma estática abrangendo vários prefixos.
- **Distância administrativa padrão:** estática = 1 (via next hop) ou 0 (via interface conectada).

## Como funciona
Sintaxe Cisco: `ip route <rede> <máscara> <next-hop | interface> [distância]`.

```mermaid
graph LR
  LAN1["LAN 10.1.0.0/24"] --- R1[R1] ---|192.168.12.0/30| R2[R2] --- LAN2["LAN 10.2.0.0/24"]
  R2 --- Internet((Internet))
```

Em redes Ethernet, prefira especificar o **next hop** (ou next hop + interface). Apenas a interface faz o router realizar ARP para cada destino (proxy ARP), o que sobrecarrega.

## Exemplo prático
```cisco
! R1: rede remota 10.2.0.0/24 via R2
R1(config)# ip route 10.2.0.0 255.255.255.0 192.168.12.2
! R2: rota de retorno e rota padrão para a Internet
R2(config)# ip route 10.1.0.0 255.255.255.0 192.168.12.1
R2(config)# ip route 0.0.0.0 0.0.0.0 200.1.1.1
! Rota flutuante de backup, AD 200
R2(config)# ip route 0.0.0.0 0.0.0.0 201.2.2.1 200
! IPv6
R1(config)# ipv6 unicast-routing
R1(config)# ipv6 route 2001:db8:2::/64 2001:db8:12::2
R1# show ip route static
```
> [!example] Verificação
> Teste com `ping 10.2.0.10 source 10.1.0.1` em R1. Se falhar, confira a **rota de volta** em R2 e o gateway dos hosts.

## Boas práticas
- Use estáticas em redes *stub* e na borda; protocolos dinâmicos no núcleo.
- Combine rota flutuante com **IP SLA** para detectar falhas além do link local.
- Comente a configuração (`description`) e mantenha o diagrama atualizado.

## Erros comuns
> [!warning] Cuidado
> - **Rota de retorno ausente:** causa mais comum de "ping de ida funciona, volta não".
> - Next hop errado ou na VLAN errada.
> - Rota estática recursiva apontando para um next hop que depende dela mesma.
> - Esquecer que, ao cair o link remoto, a estática pode permanecer ativa se o next hop continuar alcançável.

## Referências para aprofundar
- Cisco: *IP Routing: Static Routes*.
- RFC 1812.

## Veja também
[[Tabela de roteamento]] · [[Distancia administrativa e metricas]] · [[Roteamento dinamico - vetor de distancia e estado de enlace]] · [[Subnetting e VLSM]] · [[_MOC - Roteamento e Comutacao]]

