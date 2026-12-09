---
titulo: "Lab 01: VLANs e trunk"
aliases:
  - "Lab 01"
tags:
  - "redesdecomputadores"
  - "laboratorios"
tipo: "laboratorio"
nivel: "iniciante"
criado: "2026-11-19"
relacionados:
  - "[[VLANs e 802.1Q]]"
  - "[[Trunking]]"
  - "[[Switches e tabela MAC]]"
---

# Lab 01: VLANs e trunk

## Resumo
**Objetivo:** Criar duas VLANs em dois switches, interligá-los por um trunk 802.1Q e comprovar o isolamento entre as VLANs.

**Pré-requisitos:** Conhecer VLANs e trunking (notas [[VLANs e 802.1Q]] e [[Trunking]]) e ter o Cisco Packet Tracer instalado (gratuito, Cisco Networking Academy) ou GNS3/EVE-NG.

**Duração estimada:** 45 a 90 minutos.

## Conceitos-chave
- **Ferramenta:** Cisco Packet Tracer (2 switches 2960 e 4 PCs).
- **Conceitos:** VLAN de acesso, trunk 802.1Q, VLAN nativa, tabela MAC.
- **Plano:** VLAN 10 (VENDAS) = `192.168.10.0/24`; VLAN 20 (TI) = `192.168.20.0/24`.

## Como funciona
### Topologia
```mermaid
graph LR
  PC1["PC1 192.168.10.11 VLAN 10"] --- SW1[SW1]
  PC2["PC2 192.168.20.11 VLAN 20"] --- SW1
  SW1 -- "Trunk Gi0/1 (VLANs 10 e 20)" --- SW2[SW2]
  PC3["PC3 192.168.10.12 VLAN 10"] --- SW2
  PC4["PC4 192.168.20.12 VLAN 20"] --- SW2
```

### Passo a passo
1. Monte a topologia: PC1 em Fa0/1 e PC2 em Fa0/2 de SW1; PC3 em Fa0/1 e PC4 em Fa0/2 de SW2; cabo entre Gi0/1 dos dois switches. Configure os IPs nos PCs (máscara `255.255.255.0`).
2. Crie as VLANs **nos dois switches**:
```cisco
Switch> enable
Switch# configure terminal
Switch(config)# hostname SW1
SW1(config)# vlan 10
SW1(config-vlan)# name VENDAS
SW1(config-vlan)# vlan 20
SW1(config-vlan)# name TI
SW1(config-vlan)# exit
```
3. Configure as portas de acesso (repita em SW2):
```cisco
SW1(config)# interface fastEthernet 0/1
SW1(config-if)# switchport mode access
SW1(config-if)# switchport access vlan 10
SW1(config-if)# interface fastEthernet 0/2
SW1(config-if)# switchport mode access
SW1(config-if)# switchport access vlan 20
```
4. Configure o trunk (nos dois switches):
```cisco
SW1(config)# interface gigabitEthernet 0/1
SW1(config-if)# switchport mode trunk
SW1(config-if)# switchport trunk native vlan 999
SW1(config-if)# switchport trunk allowed vlan 10,20
SW1(config-if)# end
SW1# write memory
```
5. Verifique: `show vlan brief`, `show interfaces trunk`, `show mac address-table`.
6. Teste: de PC1, `ping 192.168.10.12` (PC3) e `ping 192.168.20.11` (PC2).

## Exemplo prático
> [!example] Resultado esperado
> - `show vlan brief`: VLAN 10 com Fa0/1 e VLAN 20 com Fa0/2 em cada switch.
> - `show interfaces trunk`: Gi0/1 em modo `on`, encapsulamento `802.1q`, VLAN nativa 999, VLANs permitidas 10 e 20.
> - **PC1 → PC3 (mesma VLAN 10): sucesso** (o primeiro ping pode perder 1 pacote por causa do ARP).
> - **PC1 → PC2 ou PC4 (VLAN 20): falha** (`Request timed out` ou `Destination unreachable`), pois não há roteamento entre VLANs.
> - `show mac address-table` em SW2 mostra o MAC de PC1 aprendido pela porta **Gi0/1** (trunk), na VLAN 10.

## Boas práticas
- Nomeie as VLANs e documente o plano na planilha ou em [[Documentacao de rede]].
- Use VLAN nativa dedicada e sem hosts (999) nas duas pontas.
- Libere no trunk apenas as VLANs necessárias.
- Salve a configuração (`write memory`).

## Erros comuns
> [!warning] Troubleshooting do laboratório
> - **Ping falha na mesma VLAN:** a VLAN foi criada nos dois switches? A porta está em `switchport access vlan 10` (e não em outra)? O trunk permite a VLAN (`show interfaces trunk`)?
> - **Trunk não sobe:** um lado em `access`? Mismatch de VLAN nativa (aviso CDP)? Cabo errado (straight vs crossover não importa com Auto-MDIX, mas confira portas).
> - **Porta aparece em `inactive`:** a VLAN não existe no switch.
> - **IP/máscara errados nos PCs:** confira com `ipconfig`.

> [!question] Desafio extra
> 1. Adicione um router e configure **router-on-a-stick** (subinterfaces `.10` e `.20`) para que as VLANs se comuniquem (ver [[Roteamento entre VLANs]]).
> 2. Habilite **port security** (máximo 2 MACs) em Fa0/1 e simule uma violação.
> 3. Observe com o modo *simulation* do Packet Tracer a tag 802.1Q nos quadros do trunk.

## Referências para aprofundar
- Cisco Networking Academy: *Switching, Routing and Wireless Essentials*.
- IEEE 802.1Q.

## Veja também
[[VLANs e 802.1Q]] · [[Trunking]] · [[Switches e tabela MAC]] · [[Roteamento entre VLANs]] · [[_MOC - Laboratorios Praticos]]

