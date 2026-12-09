---
titulo: "BGP e sistemas autônomos"
aliases:
  - "BGP"
  - "Border Gateway Protocol"
  - "AS"
  - "eBGP"
  - "iBGP"
  - "Sistema autônomo"
tags:
  - "redesdecomputadores"
  - "roteamento"
tipo: "protocolo"
nivel: "avancado"
criado: "2026-11-19"
relacionados:
  - "[[Roteamento dinamico - vetor de distancia e estado de enlace]]"
  - "[[Distancia administrativa e metricas]]"
  - "[[OSPF]]"
  - "[[_MOC - Roteamento e Comutacao]]"
---

# BGP e sistemas autônomos

## Resumo
O **BGP** (*Border Gateway Protocol*, versão 4, RFC 4271) é o protocolo de roteamento **entre sistemas autônomos** e sustenta a Internet inteira. Um **sistema autônomo (AS)** é um conjunto de redes sob uma mesma política de roteamento, identificado por um **ASN**. O BGP é um protocolo de **vetor de caminhos**: anuncia prefixos junto com a lista de ASes atravessados, e o roteamento obedece mais a **políticas** (contratos, custo) do que a métricas técnicas.

## Conceitos-chave
- **ASN:** 16 bits (1 a 65535) ou 32 bits (RFC 6793). **ASNs privados:** 64512 a 65534 (16 bits) e 4200000000 a 4294967294 (32 bits).
- **Transporte:** TCP porta **179**; os vizinhos (*peers*) são configurados manualmente.
- **eBGP:** entre ASes diferentes (AD 20). **iBGP:** dentro do mesmo AS (AD 200); exige malha completa, *route reflectors* ou confederações.
- **Mensagens:** OPEN, UPDATE, KEEPALIVE (60 s) e NOTIFICATION; hold time padrão de 180 s.
- **Atributos principais:** AS_PATH (evita loops: o router rejeita rotas com seu próprio ASN), NEXT_HOP, LOCAL_PREF (preferência dentro do AS), MED (sugestão a vizinhos), ORIGIN, e *weight* (Cisco, local).
- **Tipos de relação comercial:** cliente-provedor (trânsito) e *peering* (troca de tráfego entre pares).

## Como funciona
O BGP escolhe **uma** melhor rota por prefixo com critérios em sequência (Cisco): maior *weight*, maior **LOCAL_PREF**, rota originada localmente, menor **AS_PATH**, menor ORIGIN, menor **MED**, eBGP sobre iBGP, menor métrica IGP até o next hop, e desempates. Operadoras controlam o tráfego manipulando esses atributos (por exemplo, *AS-path prepending* para tornar um caminho menos atraente).

```mermaid
graph LR
  A["AS 65001 (cliente)"] -- eBGP --- B["AS 65010 (provedor 1)"]
  A -- eBGP --- C["AS 65020 (provedor 2)"]
  B -- eBGP --- D["AS 65030 (destino)"]
  C -- eBGP --- D
```
Para o prefixo de AS 65030, o AS 65001 vê dois caminhos: `65010 65030` e `65020 65030`, ambos de comprimento 2. O desempate recai em outros atributos, como LOCAL_PREF.

| Característica | IGP (OSPF/EIGRP) | BGP |
|---|---|---|
| Escopo | Dentro de um AS | Entre ASes |
| Objetivo | Menor caminho | Política e estabilidade |
| Vizinhos | Descobertos (Hello) | Configurados (TCP 179) |
| Convergência | Rápida | Lenta, por design |
| Tabela | Milhares de rotas | Internet: centenas de milhares de prefixos |

## Exemplo prático
```cisco
R1(config)# router bgp 65001
R1(config-router)# bgp router-id 1.1.1.1
R1(config-router)# neighbor 198.51.100.2 remote-as 65010
R1(config-router)# network 203.0.113.0 mask 255.255.255.0
R1(config-router)# neighbor 198.51.100.2 prefix-list SO-MEUS out
R1# show ip bgp summary
R1# show ip bgp 8.8.8.0/24
```
> [!example] Prepending
> Para que o tráfego de entrada prefira o provedor 1, o AS 65001 anuncia ao provedor 2 o caminho `65001 65001 65001`, mais longo. Os outros ASes tendem a preferir o caminho mais curto via provedor 1.

## Boas práticas
- Filtre **entrada e saída** com prefix-lists e limite de prefixos (`maximum-prefix`).
- Adote **RPKI/ROV** (validação de origem) e boas práticas MANRS contra sequestro e vazamento de rotas.
- Autentique sessões (TCP-AO ou MD5) e use GTSM (TTL).

## Erros comuns
> [!warning] Cuidado
> - **Vazamento de rotas** (route leak) ou anúncio indevido de prefixos de terceiros pode derrubar serviços inteiros.
> - Esquecer que o BGP exige que o prefixo esteja na tabela IP para ser anunciado com `network`.
> - Esperar convergência em segundos: o BGP é intencionalmente conservador.

## Referências para aprofundar
- RFC 4271, RFC 6793, RFC 7454 (BCP de segurança), RFC 6811 (RPKI).
- Halabi, *Internet Routing Architectures*; manrs.org.

## Veja também
[[Roteamento dinamico - vetor de distancia e estado de enlace]] · [[Distancia administrativa e metricas]] · [[OSPF]] · [[Redistribuicao de rotas]] · [[_MOC - Roteamento e Comutacao]]

