---
titulo: "Segurança de camada 2: port security, DHCP snooping e DAI"
aliases:
  - "Port security"
  - "DHCP snooping"
  - "DAI"
  - "IP Source Guard"
  - "BPDU Guard"
  - "Storm control"
tags:
  - "redesdecomputadores"
  - "seguranca"
tipo: "protocolo"
nivel: "avancado"
criado: "2026-11-19"
relacionados:
  - "[[Switches e tabela MAC]]"
  - "[[DHCP]]"
  - "[[ARP]]"
  - "[[_MOC - Seguranca de Redes]]"
---

# Segurança de camada 2: port security, DHCP snooping e DAI

## Resumo
A camada de enlace foi projetada sem autenticação: qualquer dispositivo ligado a uma porta de switch pode enviar quadros, anunciar-se como servidor DHCP ou responder consultas ARP. Os switches gerenciáveis oferecem **mecanismos defensivos** para essas ameaças: **port security**, **DHCP snooping**, **DAI**, **IP Source Guard**, proteções do **STP** e **storm control**.

## Conceitos-chave
- **Port security:** limita os MACs que podem usar uma porta (quantidade e/ou endereços específicos). Mitiga o esgotamento da tabela MAC (*MAC flooding*) e conexões não autorizadas.
- **Violação:** `protect` (descarta), `restrict` (descarta e registra) e `shutdown` (porta em *err-disabled*, o padrão).
- **MAC sticky:** aprende e grava os MACs dinamicamente na configuração.
- **DHCP snooping:** o switch classifica as portas em **confiáveis** (*trusted*, ligadas ao servidor DHCP legítimo ou a uplinks) e **não confiáveis** (usuários). Descarta respostas DHCP (OFFER/ACK) vindas de portas não confiáveis e constrói a **tabela de vinculação** (IP–MAC–porta–VLAN).
- **DAI (Dynamic ARP Inspection):** valida pacotes ARP em portas não confiáveis comparando-os com a tabela do DHCP snooping; descarta ARPs falsificados (mitiga *ARP spoofing*).
- **IP Source Guard (IPSG):** só permite tráfego IP cujo endereço de origem coincide com a tabela de vinculação.
- **STP:** **BPDU Guard** (desativa a porta de borda que receba BPDU), **Root Guard** (impede que uma porta se torne root).
- **Storm control:** limita broadcast/multicast/unicast desconhecido por porta.
- **Boas práticas de VLAN:** DTP desativado, VLAN nativa não usada e portas ociosas desligadas.

## Como funciona
```mermaid
graph LR
  PC["PC (porta não confiável)"] --- SW[Switch de acesso]
  RG["Servidor DHCP falso"] -. OFFER bloqueado .-> SW
  SW ---|uplink trusted| CORE[Switch core]
  CORE --- DHCPS[Servidor DHCP legítimo]
```

Fluxo de proteção: o DHCP snooping popula a tabela de vinculação (`192.168.10.50 | MAC AA | Gi0/5 | VLAN 10`) → o **DAI** usa essa tabela para validar ARPs → o **IPSG** a usa para validar os pacotes IP.

| Ameaça (conceito) | Proteção |
|---|---|
| Esgotar a tabela MAC | Port security |
| Servidor DHCP falso (*rogue*) | DHCP snooping |
| Resposta ARP falsa | DAI |
| IP de origem falsificado | IP Source Guard |
| Switch ou root indevido | BPDU Guard / Root Guard |
| Tempestade de broadcast | Storm control |
| Salto de VLAN | Desativar DTP, VLAN nativa dedicada |

## Exemplo prático
```cisco
! Port security na porta de acesso
Switch(config)# interface gigabitEthernet 0/5
Switch(config-if)# switchport mode access
Switch(config-if)# switchport access vlan 10
Switch(config-if)# switchport port-security
Switch(config-if)# switchport port-security maximum 2
Switch(config-if)# switchport port-security mac-address sticky
Switch(config-if)# switchport port-security violation restrict
Switch(config-if)# spanning-tree portfast
Switch(config-if)# spanning-tree bpduguard enable
Switch(config-if)# storm-control broadcast level 20

! DHCP snooping + DAI + IPSG
Switch(config)# ip dhcp snooping
Switch(config)# ip dhcp snooping vlan 10,20
Switch(config)# ip arp inspection vlan 10,20
Switch(config)# interface gigabitEthernet 0/24          ! uplink
Switch(config-if)# ip dhcp snooping trust
Switch(config-if)# ip arp inspection trust
Switch(config)# interface gigabitEthernet 0/5
Switch(config-if)# ip dhcp snooping limit rate 15
Switch(config-if)# ip verify source

Switch# show port-security interface gi0/5
Switch# show ip dhcp snooping binding
Switch# show ip arp inspection statistics
Switch# show errdisable recovery
```
> [!example] Interpretação
> Se alguém ligar um roteador doméstico (com DHCP) a uma porta de usuário, o snooping bloqueia as respostas DHCP dele, e o log indica a violação. Se um terceiro MAC aparecer em uma porta com `maximum 2`, a porta restringe ou desliga, conforme a política.

## Boas práticas
- Habilite **DHCP snooping antes do DAI** e confira que os uplinks estão como *trusted*.
- Configure `errdisable recovery` para que portas em violação voltem a funcionar automaticamente após um tempo.
- Desative portas não utilizadas e coloque-as em uma VLAN sem uso (ex.: 999).
- Documente exceções (servidores com IP estático precisam de entradas estáticas no DAI/snooping).
- Complemente com **802.1X** para autenticar quem se conecta.

## Erros comuns
> [!warning] Cuidado
> - Esquecer de marcar o uplink como *trusted* e derrubar o DHCP de toda a VLAN.
> - Port security com `maximum 1` em portas de telefone IP + PC (precisa de 2 ou mais).
> - Ativar DAI com hosts de IP estático sem vinculação: o ARP legítimo é descartado.
> - Habilitar PortFast sem BPDU Guard.

## Referências para aprofundar
- Cisco: *Catalyst Security Configuration Guide*; RFC 2131 (DHCP).
- NSA/CISA, *Network Infrastructure Security Guide*.

## Veja também
[[Switches e tabela MAC]] · [[DHCP]] · [[ARP]] · [[STP e RSTP]] · [[802.1X e RADIUS]] · [[_MOC - Seguranca de Redes]]

