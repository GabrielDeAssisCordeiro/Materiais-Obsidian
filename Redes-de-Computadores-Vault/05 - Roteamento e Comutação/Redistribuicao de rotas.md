---
titulo: "Redistribuição de rotas"
aliases:
  - "Route redistribution"
  - "Redistribute"
  - "Rotas externas"
  - "Route-map"
tags:
  - "redesdecomputadores"
  - "roteamento"
tipo: "conceito"
nivel: "avancado"
criado: "2026-11-19"
relacionados:
  - "[[OSPF]]"
  - "[[EIGRP]]"
  - "[[Distancia administrativa e metricas]]"
  - "[[_MOC - Roteamento e Comutacao]]"
---

# Redistribuição de rotas

## Resumo
**Redistribuição** é o processo de injetar rotas aprendidas por uma fonte (outro protocolo de roteamento, rotas estáticas ou conectadas) em outro protocolo. É necessária em fusões de empresas, migrações de protocolo e na fronteira com redes de terceiros. Como cada protocolo tem métrica e tipo de rota próprios, a redistribuição exige cuidado para evitar **loops** e **roteamento subótimo**.

## Conceitos-chave
- **Router de fronteira (ASBR):** executa dois ou mais protocolos e redistribui entre eles.
- **Métrica semente (seed metric):** valor que o protocolo de destino atribui às rotas injetadas; deve ser definida porque métricas não são comparáveis (EIGRP e RIP exigem; OSPF usa padrão 20).
- **Rotas externas:** OSPF as marca como E1 ou E2; EIGRP, como **EX** (AD 170).
- **Redistribuição unilateral (one-way) e bilateral (two-way):** a bilateral em mais de um ponto cria risco de *feedback loop*.
- **Route-map, prefix-list e tags:** filtram o que é redistribuído e marcam rotas para evitar reinjeção.
- **Subnets:** no OSPF, `redistribute ... subnets` é necessário para incluir redes com sub-máscaras.

## Como funciona
```mermaid
graph LR
  subgraph OSPF["Domínio OSPF"]
    A[R1] --- B[R2 ASBR]
  end
  subgraph EIGRP["Domínio EIGRP"]
    B --- C[R3]
  end
  B -- redistribui rotas nos dois sentidos --> B
```
O ASBR aprende as rotas OSPF e as anuncia ao EIGRP (com métrica semente), e vice-versa. No OSPF, rotas externas **E2** (padrão) mantêm o custo externo fixo ao longo do domínio; **E1** soma o custo interno até o ASBR.

| Origem → Destino | Comando típico | Métrica semente |
|---|---|---|
| Estática → OSPF | `redistribute static subnets` | 20 (E2) |
| EIGRP → OSPF | `redistribute eigrp 100 subnets` | 20 (E2) |
| OSPF → EIGRP | `redistribute ospf 1 metric 10000 100 255 1 1500` | Banda, atraso, confiabilidade, carga, MTU |
| OSPF → RIP | `redistribute ospf 1 metric 3` | Saltos |

## Exemplo prático
```cisco
! ASBR entre OSPF 1 e EIGRP 100
R2(config)# ip prefix-list SO-LAN seq 10 permit 10.0.0.0/8 le 24
R2(config)# route-map OSPF-PARA-EIGRP permit 10
R2(config-route-map)# match ip address prefix-list SO-LAN
R2(config-route-map)# set tag 100
R2(config)# router eigrp 100
R2(config-router)# redistribute ospf 1 metric 10000 100 255 1 1500 route-map OSPF-PARA-EIGRP
R2(config)# router ospf 1
R2(config-router)# redistribute eigrp 100 subnets route-map EIGRP-PARA-OSPF
R2# show ip route eigrp | include EX
R2# show ip ospf database external
```
> [!example] Evitando reinjeção
> Ao redistribuir EIGRP→OSPF marque as rotas com `tag 100`; no sentido inverso, **negue** rotas com `tag 100` na route-map. Assim, uma rota que veio do EIGRP não volta ao EIGRP vinda do OSPF.

## Boas práticas
- Redistribua em **um único ponto** sempre que possível; se houver dois, use tags e filtros.
- Filtre explicitamente o que sai (route-map + prefix-list).
- Considere substituir a redistribuição por **migração completa** de protocolo.

## Erros comuns
> [!warning] Cuidado
> - Esquecer a **métrica semente** em EIGRP/RIP (rotas não são injetadas).
> - Esquecer `subnets` no OSPF (só redes classful seriam redistribuídas).
> - Loops e roteamento subótimo causados por redistribuição bilateral sem filtros.

## Referências para aprofundar
- Cisco: *Redistributing Routing Protocols*.
- Doyle & Carroll, *Routing TCP/IP*, vol. 2.

## Veja também
[[OSPF]] · [[EIGRP]] · [[Distancia administrativa e metricas]] · [[BGP e sistemas autonomos]] · [[_MOC - Roteamento e Comutacao]]

