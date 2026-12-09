---
titulo: "OSPF"
aliases:
  - "OSPF"
  - "Open Shortest Path First"
  - "OSPFv2"
  - "OSPFv3"
  - "Áreas OSPF"
tags:
  - "redesdecomputadores"
  - "roteamento"
tipo: "protocolo"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[Roteamento dinamico - vetor de distancia e estado de enlace]]"
  - "[[Distancia administrativa e metricas]]"
  - "[[Tabela de roteamento]]"
  - "[[_MOC - Roteamento e Comutacao]]"
---

# OSPF

## Resumo
O **OSPF** (*Open Shortest Path First*) é o IGP de **estado de enlace** mais usado em redes corporativas. É aberto (RFC 2328 para IPv4 e RFC 5340 para IPv6), classless, converge rápido e escala por meio de **áreas**. Cada router constrói o mesmo banco de dados topológico (LSDB) e roda o algoritmo **SPF (Dijkstra)** para calcular as melhores rotas.

## Conceitos-chave
- **Protocolo IP 89** (não usa TCP nem UDP). Multicast `224.0.0.5` (todos os routers OSPF) e `224.0.0.6` (DR e BDR).
- **Router ID:** identificador de 32 bits (maior IP de loopback, senão maior IP de interface ativa, ou configurado manualmente).
- **Adjacência de vizinhos:** vizinhos precisam concordar em área, sub-rede, timers (Hello/Dead), tipo de área e autenticação.
- **Custo:** `referência ÷ banda` (ver [[Distancia administrativa e metricas]]). AD = **110**.
- **Áreas:** a **área 0 (backbone)** conecta todas as demais. **ABR** liga áreas; **ASBR** injeta rotas externas.
- **DR/BDR:** em redes de broadcast (Ethernet), eleitos para reduzir adjacências; vence maior prioridade, depois maior Router ID.
- **Timers padrão:** Hello 10 s e Dead 40 s (broadcast e ponto a ponto).
- **Tipos de pacote:** 1 Hello, 2 DBD, 3 LSR, 4 LSU, 5 LSAck.

## Como funciona
Estados de vizinhança: **Down → Init → 2-Way → ExStart → Exchange → Loading → Full**. Os routers trocam *Hellos*, sincronizam as LSDBs e, a cada mudança, inundam LSAs (LSUs). Todos os routers de uma área têm LSDBs idênticas.

```mermaid
graph TD
  subgraph Area0["Área 0 (backbone)"]
    R1[R1] --- R2[R2 ABR]
    R1 --- R3[R3 ABR]
  end
  subgraph Area1["Área 1"]
    R2 --- R4[R4]
  end
  subgraph Area2["Área 2"]
    R3 --- R5[R5]
  end
```

| LSA | Nome | Originado por | Alcance |
|---|---|---|---|
| 1 | Router LSA | Todo router | Área |
| 2 | Network LSA | DR | Área |
| 3 | Summary LSA | ABR | Entre áreas |
| 4 | ASBR Summary | ABR | Entre áreas |
| 5 | External LSA | ASBR | Todo o domínio |
| 7 | NSSA External | ASBR em NSSA | Área NSSA |

## Exemplo prático
```cisco
R1(config)# router ospf 1
R1(config-router)# router-id 1.1.1.1
R1(config-router)# network 192.168.12.0 0.0.0.3 area 0
R1(config-router)# network 10.1.0.0 0.0.0.255 area 0
R1(config-router)# passive-interface gigabitEthernet 0/0
R1(config-router)# auto-cost reference-bandwidth 10000
! Alternativa moderna, por interface:
R1(config-if)# ip ospf 1 area 0
R1# show ip ospf neighbor
Neighbor ID  Pri  State     Dead Time  Address       Interface
2.2.2.2      1    FULL/DR   00:00:35   192.168.12.2  Gi0/1
R1# show ip route ospf
```
> [!example] Cálculo de custo
> Caminho com links de 1 Gbps + 100 Mbps + 1 Gbps, com referência de 10 Gbps: custos 10 + 100 + 10 = **120**. Com a referência padrão (100 Mbps) seria 1 + 1 + 1 = 3, e o OSPF não distinguiria links de 100 Mbps e 1 Gbps.

## Boas práticas
- Defina **Router ID** manualmente e use loopbacks.
- Use `passive-interface default` e libere só nos enlaces de roteamento.
- Autentique (OSPF com SHA/HMAC) e limite a área 0 a um núcleo pequeno.
- Em enlaces ponto a ponto Ethernet, use `ip ospf network point-to-point` (sem DR/BDR).

## Erros comuns
> [!warning] Cuidado
> - **Hello/Dead timers diferentes** ou **máscaras diferentes** impedem a adjacência.
> - Presos em **2-Way** em redes de broadcast: é normal entre routers que não são DR/BDR.
> - Presos em **ExStart/Exchange**: costuma ser **MTU incompatível** entre os vizinhos.
> - Áreas não conectadas à área 0.

## Referências para aprofundar
- RFC 2328, RFC 5340, RFC 5709 (autenticação).
- Doyle, *OSPF and IS-IS: Choosing an IGP*.

## Veja também
[[Roteamento dinamico - vetor de distancia e estado de enlace]] · [[Distancia administrativa e metricas]] · [[EIGRP]] · [[Redistribuicao de rotas]] · [[_MOC - Roteamento e Comutacao]]

