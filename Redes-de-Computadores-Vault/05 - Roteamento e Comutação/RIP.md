---
titulo: "RIP"
aliases:
  - "RIP"
  - "RIPv2"
  - "RIPng"
  - "Routing Information Protocol"
tags:
  - "redesdecomputadores"
  - "roteamento"
tipo: "protocolo"
nivel: "iniciante"
criado: "2026-11-19"
relacionados:
  - "[[Roteamento dinamico - vetor de distancia e estado de enlace]]"
  - "[[Distancia administrativa e metricas]]"
  - "[[Tabela de roteamento]]"
  - "[[_MOC - Roteamento e Comutacao]]"
---

# RIP

## Resumo
O **RIP** (*Routing Information Protocol*) é o protocolo de vetor de distância mais simples. A métrica é a **contagem de saltos**; o máximo é 15 e **16 significa inalcançável**. É fácil de configurar, mas converge devagar e escala mal, por isso hoje aparece em redes pequenas, laboratórios e provas.

## Conceitos-chave
- **Versões:** RIPv1 (RFC 1058, classful, broadcast), RIPv2 (RFC 2453, classless, multicast, autenticação) e RIPng (RFC 2080, para IPv6).
- **Transporte:** UDP porta **520** (RIPng: 521). RIPv2 usa multicast `224.0.0.9`.
- **Distância administrativa:** 120.
- **Temporizadores:** atualização a cada **30 s**; rota inválida após **180 s**; hold-down 180 s; remoção (flush) após **240 s**.
- **Prevenção de loops:** split horizon, route poisoning, hold-down e triggered updates.
- **Auto-summary:** resume em limites de classe; deve ser desativado com `no auto-summary`.

## Como funciona
A cada 30 s, cada router envia **toda a sua tabela** aos vizinhos. Ao receber uma rota, soma 1 salto à métrica e a instala se for melhor. Se o router não ouve falar de uma rota por 180 s, marca-a como inválida (métrica 16).

```mermaid
graph LR
  A[R1] ---|1 salto| B[R2] ---|1 salto| C[R3] --- N["Rede 10.3.0.0/24"]
```
R1 aprende `10.3.0.0/24` de R2 com métrica 2 (R3 anuncia com 1, R2 anuncia com 2).

| Característica | RIPv1 | RIPv2 | RIPng |
|---|---|---|---|
| IP | IPv4 | IPv4 | IPv6 |
| Máscara na atualização | Não | Sim | Prefixo |
| Envio | Broadcast | Multicast 224.0.0.9 | ff02::9 |
| Autenticação | Não | Sim | Via IPsec |

## Exemplo prático
```cisco
R1(config)# router rip
R1(config-router)# version 2
R1(config-router)# no auto-summary
R1(config-router)# network 10.0.0.0
R1(config-router)# network 192.168.12.0
R1(config-router)# passive-interface gigabitEthernet 0/0
R1# show ip protocols
R1# show ip route rip
R    10.3.0.0/24 [120/2] via 192.168.12.2, 00:00:12, GigabitEthernet0/1
```
Em `[120/2]`, **120** é a distância administrativa e **2** a métrica (saltos).

## Boas práticas
- Use sempre RIPv2 com `no auto-summary` e `passive-interface` nas LANs.
- Limite o RIP a redes pequenas com topologia simples.

## Erros comuns
> [!warning] Cuidado
> - Esquecer `version 2` (o padrão envia v1 e recebe v1 e v2).
> - Redes discontíguas com auto-summary ativo causam rotas erradas.
> - Ignorar que a **velocidade do enlace não entra na métrica**: um caminho de 2 saltos a 10 Mbps pode vencer outro de 3 saltos a 10 Gbps.

## Referências para aprofundar
- RFC 1058, RFC 2453, RFC 2080.
- Cisco: *Configuring RIP*.

## Veja também
[[Roteamento dinamico - vetor de distancia e estado de enlace]] · [[Distancia administrativa e metricas]] · [[OSPF]] · [[_MOC - Roteamento e Comutacao]]

