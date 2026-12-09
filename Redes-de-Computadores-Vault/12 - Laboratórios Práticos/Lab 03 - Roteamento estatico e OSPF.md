---
titulo: "Lab 03: Roteamento estático e OSPF"
aliases:
  - "Lab 03"
tags:
  - "redesdecomputadores"
  - "laboratorios"
tipo: "laboratorio"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[Rotas estaticas e rota padrao]]"
  - "[[OSPF]]"
  - "[[Tabela de roteamento]]"
---

# Lab 03: Roteamento estático e OSPF

## Resumo
**Objetivo:** Interligar três routers primeiro com **rotas estáticas** e depois com **OSPF**, comparando as tabelas de roteamento.

**Pré-requisitos:** Conhecer [[Rotas estaticas e rota padrao]] e [[OSPF]]; Packet Tracer, GNS3 ou EVE-NG com 3 routers e 2 PCs.

**Duração estimada:** 45 a 90 minutos.

## Conceitos-chave
- **Ferramenta:** Packet Tracer (routers 2911 ou ISR) ou GNS3.
- **Endereçamento:** LAN1 `10.1.1.0/24` (R1), LAN2 `10.2.2.0/24` (R2), LAN3 `10.3.3.0/24` (R3); enlace R1–R2 `192.168.12.0/30` (R1 .1, R2 .2); enlace R2–R3 `192.168.23.0/30` (R2 .1, R3 .2). Gateways das LANs: `.1`.

## Como funciona
### Topologia
```mermaid
graph LR
  PC1["PC1 10.1.1.10"] --- R1["R1 LAN 10.1.1.1"]
  R1 -- "192.168.12.0/30" --- R2["R2 LAN 10.2.2.1"]
  R2 -- "192.168.23.0/30" --- R3["R3 LAN 10.3.3.1"]
  R3 --- PC3["PC3 10.3.3.10"]
```

### Passo a passo
**Parte A: estático**
1. Configure os IPs das interfaces (`ip address`, `no shutdown`) e teste vizinhos diretos com `ping`.
2. Configure as rotas (cada router precisa de **todas** as redes remotas):
```cisco
R1(config)# ip route 10.2.2.0 255.255.255.0 192.168.12.2
R1(config)# ip route 10.3.3.0 255.255.255.0 192.168.12.2
R1(config)# ip route 192.168.23.0 255.255.255.252 192.168.12.2
R2(config)# ip route 10.1.1.0 255.255.255.0 192.168.12.1
R2(config)# ip route 10.3.3.0 255.255.255.0 192.168.23.2
R3(config)# ip route 10.1.1.0 255.255.255.0 192.168.23.1
R3(config)# ip route 10.2.2.0 255.255.255.0 192.168.23.1
R3(config)# ip route 192.168.12.0 255.255.255.252 192.168.23.1
```
3. Teste `ping 10.3.3.10` de PC1 e `show ip route` (rotas `S`).

**Parte B: OSPF**
4. Remova as estáticas (`no ip route ...`) e configure o OSPF:
```cisco
R1(config)# router ospf 1
R1(config-router)# router-id 1.1.1.1
R1(config-router)# network 10.1.1.0 0.0.0.255 area 0
R1(config-router)# network 192.168.12.0 0.0.0.3 area 0
R1(config-router)# passive-interface gigabitEthernet 0/0
R2(config)# router ospf 1
R2(config-router)# router-id 2.2.2.2
R2(config-router)# network 10.2.2.0 0.0.0.255 area 0
R2(config-router)# network 192.168.12.0 0.0.0.3 area 0
R2(config-router)# network 192.168.23.0 0.0.0.3 area 0
R3(config)# router ospf 1
R3(config-router)# router-id 3.3.3.3
R3(config-router)# network 10.3.3.0 0.0.0.255 area 0
R3(config-router)# network 192.168.23.0 0.0.0.3 area 0
```
5. Verifique: `show ip ospf neighbor`, `show ip route ospf`, `show ip protocols`.
6. Derrube o enlace R2–R3 (`shutdown`) e observe a convergência; reative.

## Exemplo prático
> [!example] Resultado esperado
> - **Parte A:** `ping` de PC1 a PC3 com sucesso; `show ip route` de R1 mostra três linhas `S` com `[1/0]`.
> - **Parte B:** `show ip ospf neighbor` em R2 lista R1 e R3 em estado **FULL**.
> - `show ip route ospf` em R1 (com custo 1 por link, referência padrão de 100 Mbps):
> ```text
> O  10.2.2.0/24     [110/2] via 192.168.12.2
> O  10.3.3.0/24     [110/3] via 192.168.12.2
> O  192.168.23.0/30 [110/2] via 192.168.12.2
> ```
> O custo até `10.3.3.0/24` é **3** = enlace R1–R2 (1) + enlace R2–R3 (1) + interface LAN de R3 (1). A distância administrativa mudou de **1** (estática) para **110** (OSPF).

## Boas práticas
- Comece com `passive-interface` nas LANs e use **router-id** fixo.
- Compare as duas abordagens: a estática é simples, mas não reage a falhas; o OSPF reconverge sozinho.
- Salve as configurações e registre o plano de endereçamento.

## Erros comuns
> [!warning] Troubleshooting do laboratório
> - **Vizinhança presa em INIT/2-WAY:** timers Hello/Dead diferentes, máscaras diferentes, ou `network` apontando para a interface errada.
> - **Presa em EXSTART/EXCHANGE:** MTU divergente entre vizinhos.
> - **`network` com wildcard errado:** `0.0.0.3` para /30, `0.0.0.255` para /24.
> - **Ping de ida funciona e volta não (parte A):** falta a rota de retorno em algum router.
> - **Rota não aparece:** a interface está `down/down` ou está como `passive` onde não devia.

> [!question] Desafio extra
> 1. Adicione uma saída para a Internet em R1 (rota padrão estática para `0.0.0.0/0`) e propague-a com `default-information originate`.
> 2. Configure uma **rota estática flutuante** (AD 130) como backup de uma rota OSPF e teste a falha.
> 3. Altere o custo de um enlace (`ip ospf cost 50`) e veja a mudança de caminho.
> 4. Configure `auto-cost reference-bandwidth 10000` nos três routers e recalcule os custos esperados.

## Referências para aprofundar
- RFC 2328 (OSPF); Cisco: *OSPF Configuration Guide*.
- Notas [[Distancia administrativa e metricas]] e [[Roteamento dinamico - vetor de distancia e estado de enlace]].

## Veja também
[[Rotas estaticas e rota padrao]] · [[OSPF]] · [[Tabela de roteamento]] · [[Distancia administrativa e metricas]] · [[_MOC - Laboratorios Praticos]]

