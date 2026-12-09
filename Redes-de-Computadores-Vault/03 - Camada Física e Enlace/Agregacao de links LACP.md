---
titulo: "Agregação de links: LACP"
aliases:
  - "LACP"
  - "802.3ad"
  - "802.1AX"
  - "EtherChannel"
  - "Port-channel"
  - "LAG"
tags:
  - "redesdecomputadores"
  - "switching"
tipo: "protocolo"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[STP e RSTP]]"
  - "[[Trunking]]"
  - "[[Switches e tabela MAC]]"
  - "[[_MOC - Camada Fisica e Enlace]]"
---

# Agregação de links: LACP

## Resumo
A **agregação de links** combina vários enlaces físicos em um único enlace lógico (LAG, *EtherChannel* ou *port-channel*), aumentando a capacidade e fornecendo **redundância**. O **LACP** (*Link Aggregation Control Protocol*, IEEE 802.3ad, hoje 802.1AX) negocia dinamicamente a formação do grupo entre dois dispositivos.

## Conceitos-chave
- **LAG:** grupo de portas físicas tratadas como uma só interface lógica.
- **LACP:** protocolo aberto de negociação (quadros LACPDU em multicast `01:80:C2:00:00:02`).
- **PAgP:** protocolo proprietário da Cisco, equivalente.
- **Modos LACP:** `active` (inicia a negociação) e `passive` (responde). Pelo menos uma ponta deve ser `active`.
- **Modo estático (`on`):** forma o canal sem negociação; mais arriscado.
- **Balanceamento por fluxo (hash):** o tráfego é distribuído por hash de MAC, IP ou portas; **um fluxo único não ultrapassa a velocidade de um membro**.
- **Limites:** até 8 portas ativas por LAG no padrão (mais com *standby*).
- **STP e LAG:** o STP enxerga o port-channel como **um único enlace**, então não bloqueia membros individuais.

## Como funciona
Os membros devem ter **configuração idêntica**: velocidade, duplex, VLANs, modo access/trunk, VLAN nativa. O hash escolhe o membro para cada fluxo, preservando a ordem dos quadros dentro dele. Se um membro cai, os fluxos são redistribuídos nos membros restantes.

```mermaid
graph LR
  SW1[Switch A] ===|Gi0/1| SW2[Switch B]
  SW1 ===|Gi0/2| SW2
  SW1 ===|Gi0/3| SW2
  SW1 ===|Gi0/4| SW2
```

| Combinação (A / B) | Resultado |
|---|---|
| active / active | Canal formado |
| active / passive | Canal formado |
| passive / passive | **Não forma** |
| on / on | Formado, sem negociação |
| active / on | **Não forma** |

## Exemplo prático
```cisco
Switch(config)# interface range gigabitEthernet 0/1 - 4
Switch(config-if-range)# channel-group 1 mode active
Switch(config-if-range)# exit
Switch(config)# interface port-channel 1
Switch(config-if)# switchport mode trunk
Switch(config-if)# switchport trunk allowed vlan 10,20
Switch# show etherchannel summary
```
> [!example] Capacidade
> Quatro links de 1 Gbps formam um canal de 4 Gbps de capacidade **agregada**. Uma única transferência TCP entre dois hosts usa apenas **um** membro (1 Gbps). Já vários fluxos, com IPs e portas diferentes, se distribuem entre os quatro.

## Boas práticas
- Use LACP (`active`) em vez de modo estático.
- Escolha o algoritmo de hash conforme o tráfego (IP origem e destino, mais portas L4).
- Distribua os membros por placas ou módulos diferentes para tolerância a falhas.

## Erros comuns
> [!warning] Cuidado
> - Parâmetros diferentes entre os membros (VLAN, duplex): o canal não forma ou entra em *suspended*.
> - Modo passive nas duas pontas.
> - Esperar que um download único use toda a capacidade agregada.

## Referências para aprofundar
- IEEE 802.1AX (antigo 802.3ad).
- Cisco: *Configuring EtherChannel*.

## Veja também
[[STP e RSTP]] · [[Trunking]] · [[Switches e tabela MAC]] · [[_MOC - Camada Fisica e Enlace]]

