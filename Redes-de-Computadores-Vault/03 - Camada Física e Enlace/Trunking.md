---
titulo: "Trunking"
aliases:
  - "Trunk"
  - "Porta tronco"
  - "DTP"
  - "VLAN nativa"
tags:
  - "redesdecomputadores"
  - "switching"
tipo: "protocolo"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[VLANs e 802.1Q]]"
  - "[[Switches e tabela MAC]]"
  - "[[STP e RSTP]]"
  - "[[_MOC - Camada Fisica e Enlace]]"
---

# Trunking

## Resumo
**Trunking** é o uso de um único enlace físico para transportar o tráfego de **várias VLANs** entre switches (ou entre switch e router/servidor). Em Ethernet, o método padrão é o **IEEE 802.1Q**, que marca cada quadro com seu VID.

## Conceitos-chave
- **Porta trunk:** aceita e envia quadros com tag 802.1Q (exceto os da VLAN nativa).
- **VLAN nativa:** quadros dessa VLAN trafegam sem tag; ambas as pontas devem concordar.
- **Allowed VLAN list:** lista de VLANs permitidas no trunk; padrão é "todas", o que deve ser restringido.
- **DTP (Dynamic Trunking Protocol):** protocolo Cisco que negocia trunk automaticamente (`dynamic auto`, `dynamic desirable`). Recomenda-se desabilitar.
- **ISL:** encapsulamento proprietário antigo da Cisco, substituído pelo 802.1Q.
- **Poda (pruning):** evitar enviar tráfego de VLANs desnecessárias a switches que não as usam.

## Como funciona
Quando um quadro de um host da VLAN 10 sai por um trunk, o switch insere a tag com VID 10. O switch do outro lado lê a tag, remove-a e entrega o quadro apenas às portas de acesso da VLAN 10. Quadros da VLAN nativa não recebem tag.

```mermaid
sequenceDiagram
    participant H1 as Host VLAN 10
    participant S1 as Switch 1
    participant S2 as Switch 2
    participant H2 as Host VLAN 10
    H1->>S1: Quadro sem tag
    S1->>S2: Quadro com tag VID=10 (trunk)
    S2->>H2: Quadro sem tag
```

| Modo DTP | Negocia? | Resultado se a outra ponta for |
|---|---|---|
| `trunk` | Sim (anuncia) | Trunk com `trunk`, `auto` e `desirable` |
| `dynamic desirable` | Ativamente | Trunk com `trunk`, `auto`, `desirable` |
| `dynamic auto` | Passivo | Trunk apenas com `trunk` ou `desirable` |
| `access` | Não | Acesso |

## Exemplo prático
```cisco
Switch(config)# interface gigabitEthernet 0/24
Switch(config-if)# switchport trunk encapsulation dot1q
Switch(config-if)# switchport mode trunk
Switch(config-if)# switchport trunk native vlan 999
Switch(config-if)# switchport trunk allowed vlan 10,20,99
Switch(config-if)# switchport nonegotiate
Switch# show interfaces trunk
```
(O comando `switchport trunk encapsulation dot1q` só existe em equipamentos que também suportam ISL.) A saída de `show interfaces trunk` exibe modo, encapsulamento, VLAN nativa e as listas de VLANs permitidas e ativas.

## Boas práticas
- Configure o trunk **explicitamente** (`mode trunk` + `nonegotiate`) em vez de depender do DTP.
- Use uma **VLAN nativa dedicada e sem uso** (ex.: 999) nas duas pontas.
- Libere apenas as VLANs necessárias (`allowed vlan`).
- Agregue trunks críticos com LACP (ver [[Agregacao de links LACP]]).

## Erros comuns
> [!warning] Cuidado
> - **Native VLAN mismatch:** a ponta A usa VLAN nativa 1 e a B usa 99; o CDP/STP alertam e o tráfego se mistura.
> - **VLAN hopping** por *double tagging* e DTP automático em portas de usuário: desabilite DTP e não use a VLAN nativa para dados de usuários.
> - VLAN não permitida no trunk: o host fica isolado sem erro óbvio.

## Referências para aprofundar
- IEEE 802.1Q.
- Cisco: *Configuring 802.1Q Trunking*.

## Veja também
[[VLANs e 802.1Q]] · [[Switches e tabela MAC]] · [[STP e RSTP]] · [[Agregacao de links LACP]] · [[_MOC - Camada Fisica e Enlace]]

