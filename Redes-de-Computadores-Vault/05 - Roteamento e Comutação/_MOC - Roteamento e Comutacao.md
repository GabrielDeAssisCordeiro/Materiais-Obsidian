---
titulo: "MOC - Roteamento e Comutação"
aliases:
  - "Roteamento e Comutação"
tags:
  - "redesdecomputadores"
  - "roteamento"
tipo: "moc"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[Tabela de roteamento]]"
  - "[[Rotas estaticas e rota padrao]]"
  - "[[Roteamento dinamico - vetor de distancia e estado de enlace]]"
  - "[[RIP]]"
  - "[[Home]]"
---

# MOC - Roteamento e Comutação

## Resumo
Mapa de roteamento e comutação de camada 3: como os routers decidem o caminho, como aprendem rotas (estáticas e dinâmicas), como interligam VLANs, como garantem redundância de gateway e como priorizam tráfego.

## Conceitos-chave
Tabela de roteamento, prefixo mais longo, AD, métrica, IGP, EGP, AS, SVI, FHRP e QoS.

## Como funciona
Ordem de estudo:

1. [[Tabela de roteamento]]: Longest prefix match, FIB e leitura do show ip route
2. [[Rotas estaticas e rota padrao]]: Estáticas, padrão, flutuantes e IPv6
3. [[Roteamento dinamico - vetor de distancia e estado de enlace]]: Vetor de distância vs. estado de enlace, Dijkstra
4. [[RIP]]: Protocolo por saltos, versões e timers
5. [[OSPF]]: Áreas, LSAs, DR/BDR e configuração
6. [[EIGRP]]: DUAL, successor e métrica composta
7. [[BGP e sistemas autonomos]]: Sistemas autônomos, eBGP/iBGP e atributos
8. [[Distancia administrativa e metricas]]: Seleção de rotas e custos
9. [[Redistribuicao de rotas]]: Redistribuição com métricas semente e filtros
10. [[Roteamento entre VLANs]]: Router-on-a-stick e SVI
11. [[HSRP e VRRP]]: Redundância de gateway
12. [[QoS conceitos]]: DSCP, filas, policing e shaping

```mermaid
flowchart LR
  A[Tabela] --> B[Estáticas] --> C[Dinâmico] --> D[RIP] --> E[OSPF] --> F[EIGRP] --> G[BGP]
  G --> H[AD e métricas] --> I[Redistribuição] --> J[Inter-VLAN] --> K[HSRP e VRRP] --> L[QoS]
```

## Exemplo prático
> [!example] Meta
> Montar uma topologia com três routers, OSPF na área 0, rota padrão estática redistribuída e roteamento entre VLANs com gateway redundante.

## Boas práticas
- Pratique `show ip route` até ler a tabela como um texto.
- Faça os laboratórios de roteamento estático e OSPF da pasta de laboratórios.
- Marque a semana 4 no [[Roteiro de estudos]].

## Erros comuns
> [!warning] Atenção
> Esquecer a rota de retorno e misturar métricas de protocolos diferentes são os erros mais comuns.

## Referências para aprofundar
- Kurose & Ross, cap. 5. Doyle & Carroll, *Routing TCP/IP*.

## Veja também
[[Home]] · [[_MOC - Camada de Rede e Enderecamento]] · [[_MOC - Camada de Transporte]]

