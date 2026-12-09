---
titulo: "EIGRP"
aliases:
  - "EIGRP"
  - "Enhanced Interior Gateway Routing Protocol"
  - "DUAL"
tags:
  - "redesdecomputadores"
  - "roteamento"
tipo: "protocolo"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[Roteamento dinamico - vetor de distancia e estado de enlace]]"
  - "[[OSPF]]"
  - "[[Distancia administrativa e metricas]]"
  - "[[_MOC - Roteamento e Comutacao]]"
---

# EIGRP

## Resumo
O **EIGRP** (*Enhanced Interior Gateway Routing Protocol*) é um protocolo de roteamento avançado desenvolvido pela Cisco, de **vetor de distância avançado** (às vezes chamado híbrido). Usa o algoritmo **DUAL** (*Diffusing Update Algorithm*) para garantir rotas livres de loop e convergência muito rápida. A Cisco publicou uma versão básica como RFC 7868 (informacional).

## Conceitos-chave
- **Protocolo IP 88.** Multicast `224.0.0.10` (IPv4) e `ff02::a` (IPv6). Hello a cada 5 s e hold de 15 s em enlaces rápidos.
- **AD:** 90 (interno), 170 (externo), 5 (rota de sumarização).
- **Sistema autônomo (ASN) do EIGRP:** número que os vizinhos precisam compartilhar.
- **Tabelas:** de vizinhos, de topologia e de roteamento.
- **Successor:** melhor rota (menor distância total). **Feasible successor:** rota de backup que satisfaz a **condição de viabilidade** (sua distância anunciada < distância viável do successor), garantindo ausência de loop.
- **Atualizações parciais e limitadas:** só mudanças, só para os routers afetados. Transporte confiável próprio (RTP).
- **Balanceamento desigual:** `variance` permite usar rotas de custos diferentes.

## Como funciona
**Métrica clássica (valores padrão K1 = K3 = 1):**
`métrica = 256 × (10⁷ / menor banda em kbps + soma dos atrasos em dezenas de µs)`.
A métrica "wide" (64 bits, usada no modo nomeado) funciona melhor com links de alta velocidade.

```mermaid
graph LR
  A[R1] -- Gi 1G --- B[R2]
  A -- 100M --- C[R3]
  B --- D[R4]
  C --- D
  D --- N[(10.4.0.0/24)]
```
Para chegar à rede 10.4.0.0/24, R1 calcula o custo pelos dois caminhos; o de menor métrica é o *successor*. Se o outro tiver distância anunciada menor que a distância viável do successor, ele é *feasible successor* e assume imediatamente se o primário cair, sem consultar ninguém.

| Aspecto | OSPF | EIGRP |
|---|---|---|
| Padrão | Aberto (IETF) | Cisco (RFC informacional) |
| Algoritmo | SPF | DUAL |
| Métrica | Custo (banda) | Banda e atraso |
| AD | 110 | 90 / 170 |
| Hierarquia | Áreas | Sumarização manual |
| Complexidade | Média | Baixa |

## Exemplo prático
```cisco
R1(config)# router eigrp 100
R1(config-router)# eigrp router-id 1.1.1.1
R1(config-router)# network 10.1.0.0 0.0.0.255
R1(config-router)# network 192.168.12.0 0.0.0.3
R1(config-router)# no auto-summary
R1(config-router)# passive-interface gigabitEthernet 0/0
R1# show ip eigrp neighbors
R1# show ip eigrp topology
```
> [!example] Cálculo clássico (valores ilustrativos)
> Menor banda do caminho = 100 Mbps = 100.000 kbps → 10⁷ / 100.000 = **100**. Atraso total = 200 µs = 20 (dezenas de µs). Métrica = 256 × (100 + 20) = **30.720**.

## Boas práticas
- Use o **modo nomeado** (`router eigrp NOME`) em implantações novas, com métrica wide.
- Sumarize nas fronteiras e use autenticação.
- Mantenha o mesmo ASN e os mesmos K-values nos vizinhos.

## Erros comuns
> [!warning] Cuidado
> - ASN diferente ou K-values divergentes: sem vizinhança.
> - **Stuck in Active (SIA):** o router não recebe resposta de consulta; reduza a área de consulta com sumarização.
> - Esquecer `no auto-summary` em IOS antigos.

## Referências para aprofundar
- RFC 7868 (EIGRP), documentação Cisco *EIGRP Configuration Guide*.
- Pepelnjak, *EIGRP Network Design Solutions*.

## Veja também
[[OSPF]] · [[Roteamento dinamico - vetor de distancia e estado de enlace]] · [[Distancia administrativa e metricas]] · [[Redistribuicao de rotas]] · [[_MOC - Roteamento e Comutacao]]

