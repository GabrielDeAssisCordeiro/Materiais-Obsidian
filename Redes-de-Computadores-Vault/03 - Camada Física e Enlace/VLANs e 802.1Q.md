---
titulo: "VLANs e 802.1Q"
aliases:
  - "VLAN"
  - "802.1Q"
  - "Tag VLAN"
  - "Rede local virtual"
tags:
  - "redesdecomputadores"
  - "switching"
tipo: "protocolo"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[Switches e tabela MAC]]"
  - "[[Trunking]]"
  - "[[Quadro Ethernet]]"
  - "[[_MOC - Camada Fisica e Enlace]]"
---

# VLANs e 802.1Q

## Resumo
**VLAN** (*Virtual LAN*) divide logicamente um switch físico em vários domínios de broadcast independentes. Hosts de VLANs diferentes não se enxergam na camada 2, mesmo ligados ao mesmo switch. O padrão **IEEE 802.1Q** define como identificar a VLAN em enlaces compartilhados, por meio de uma **tag de 4 bytes** inserida no quadro Ethernet.

## Conceitos-chave
- **VLAN ID (VID):** 12 bits, valores 1 a 4094 utilizáveis (0 e 4095 são reservados). A VLAN 1 é a padrão.
- **Porta de acesso (access):** pertence a uma única VLAN; envia e recebe quadros **sem tag**.
- **Porta tronco (trunk):** transporta várias VLANs com tag (ver [[Trunking]]).
- **VLAN nativa:** VLAN cujo tráfego trafega **sem tag** em um trunk (padrão: VLAN 1).
- **VLAN de voz:** VLAN extra em portas de acesso para telefones IP.
- **Motivos para usar:** segurança (isolamento), desempenho (menos broadcast), organização (por departamento) e flexibilidade.

## Como funciona
A tag 802.1Q é inserida entre o MAC de origem e o EtherType:

| Campo | Bits | Função |
|---|---|---|
| TPID | 16 | `0x8100`, identifica o quadro como marcado |
| PCP | 3 | Prioridade (802.1p, CoS 0 a 7) |
| DEI | 1 | Elegível a descarte |
| VID | 12 | Identificador da VLAN |

Como a tag acrescenta 4 bytes, o quadro máximo passa de 1.518 para **1.522 bytes**, e o FCS é recalculado. O switch encaminha o quadro apenas para portas da mesma VLAN (de acesso) ou para troncos que permitam essa VLAN.

```mermaid
graph TD
  SW1[Switch 1] --- |trunk 10,20| SW2[Switch 2]
  PC1[PC VLAN 10] --- SW1
  PC2[PC VLAN 20] --- SW1
  PC3[PC VLAN 10] --- SW2
  PC4[PC VLAN 20] --- SW2
```

Para que VLANs diferentes se comuniquem, é necessário **roteamento entre VLANs** (router-on-a-stick ou switch L3, tratados na pasta de roteamento).

## Exemplo prático
```cisco
Switch(config)# vlan 10
Switch(config-vlan)# name VENDAS
Switch(config-vlan)# vlan 20
Switch(config-vlan)# name TI
Switch(config-vlan)# exit
Switch(config)# interface range gigabitEthernet 0/1 - 12
Switch(config-if-range)# switchport mode access
Switch(config-if-range)# switchport access vlan 10
Switch(config-if-range)# exit
Switch# show vlan brief
```
> [!example] Verificação
> `show vlan brief` lista cada VLAN e suas portas de acesso. Se um host não obtém comunicação, confirme se a porta está na VLAN correta e se a VLAN existe no switch (VLAN inexistente deixa a porta inativa).

## Boas práticas
- Nomeie as VLANs e documente o plano (ID, nome, sub-rede).
- Não use a VLAN 1 para dados de usuário; mantenha portas não usadas em uma VLAN "buraco negro" e desativadas (`shutdown`).
- Separe VLAN de gerenciamento, de voz e de convidados.

## Erros comuns
> [!warning] Cuidado
> - Esquecer de criar a VLAN no switch ou de liberá-la no trunk.
> - **Native VLAN mismatch** entre pontas do trunk gera alertas e vazamento de tráfego entre VLANs.
> - Achar que VLAN é segurança completa: sem ACLs/firewall, o roteamento entre VLANs expõe tudo.

## Referências para aprofundar
- IEEE 802.1Q-2022.
- Documentação Cisco: *Configuring VLANs*.

## Veja também
[[Trunking]] · [[Switches e tabela MAC]] · [[Quadro Ethernet]] · [[_MOC - Camada Fisica e Enlace]]

