---
titulo: "SDN e OpenFlow"
aliases:
  - "SDN"
  - "OpenFlow"
  - "Controlador SDN"
  - "Plano de controle"
  - "Open vSwitch"
  - "P4"
tags:
  - "redesdecomputadores"
  - "redes-modernas"
tipo: "protocolo"
nivel: "avancado"
criado: "2026-11-19"
relacionados:
  - "[[Virtualizacao de redes]]"
  - "[[NFV]]"
  - "[[Tabela de roteamento]]"
  - "[[_MOC - Redes Modernas]]"
---

# SDN e OpenFlow

## Resumo
Em redes tradicionais, cada equipamento combina o **plano de controle** (decide por onde ir: protocolos de roteamento, STP) e o **plano de dados** (encaminha pacotes). Na **SDN** (*Software-Defined Networking*), esses planos são **separados**: um **controlador** logicamente centralizado decide e programa os equipamentos, que passam a apenas encaminhar. O **OpenFlow** foi o primeiro protocolo padronizado para essa comunicação.

## Conceitos-chave
- **Plano de dados:** encaminha pacotes com base em tabelas.
- **Plano de controle:** calcula as regras (rotas, políticas).
- **Plano de gerência:** configuração e monitoramento.
- **Controlador:** software (ONOS, OpenDaylight, Ryu, controladores comerciais) com visão global da topologia.
- **Interface sul (*southbound*):** controlador → equipamentos (**OpenFlow**, NETCONF, P4Runtime, gNMI).
- **Interface norte (*northbound*):** aplicações → controlador (APIs REST).
- **OpenFlow:** o controlador instala **entradas de fluxo** nas tabelas dos switches (TCP 6653).
- **Entrada de fluxo:** campos de correspondência (portas, MAC, IP, VLAN...), **prioridade**, **instruções/ações** (encaminhar, descartar, modificar, enviar ao controlador), **contadores** e *timeouts*.
- **Table-miss:** pacote sem regra é enviado ao controlador (*packet-in*) ou descartado.
- **P4:** linguagem para programar o próprio plano de dados.

## Como funciona
```mermaid
graph TD
  APP["Aplicações: balanceamento, segurança, engenharia de tráfego"] -- API REST (northbound) --> CTRL[Controlador SDN]
  CTRL -- OpenFlow / NETCONF (southbound) --> S1[Switch 1]
  CTRL --> S2[Switch 2]
  CTRL --> S3[Switch 3]
  S1 --- S2
  S2 --- S3
```

| Aspecto | Rede tradicional | SDN |
|---|---|---|
| Plano de controle | Distribuído em cada equipamento | Centralizado (lógico) |
| Configuração | Manual, por dispositivo | Programática, por política |
| Visão da rede | Local | Global |
| Mudança de política | Lenta | Rápida (software) |
| Risco | Falhas isoladas | Controlador como ponto crítico (exige HA) |

**Exemplo de fluxo reativo:** (1) pacote chega ao switch sem regra; (2) *packet-in* ao controlador; (3) controlador calcula o caminho e instala regras em cada switch; (4) os pacotes seguintes são encaminhados diretamente, sem consulta.

## Exemplo prático
```bash
# Topologia virtual com Mininet (um switch, 3 hosts) e Open vSwitch
sudo mn --topo single,3 --switch ovsk --controller none
mininet> sh ovs-ofctl add-flow s1 "priority=100,ip,nw_dst=10.0.0.2,actions=output:2"
mininet> sh ovs-ofctl add-flow s1 "priority=100,arp,actions=flood"
mininet> sh ovs-ofctl add-flow s1 "priority=10,actions=drop"
mininet> sh ovs-ofctl dump-flows s1
mininet> h1 ping -c 2 h2
```
> [!example] Política em software
> A regra de prioridade 100 encaminha para a porta 2 o tráfego IP destinado a `10.0.0.2`; a regra de prioridade 10 descarta tudo o mais. `h1` consegue pingar `h2`, mas `h3` (sem regra específica) não alcança destinos IP. Mudar a política é **apenas instalar outra regra**, sem tocar em cada equipamento por CLI.

## Boas práticas
- Garanta **alta disponibilidade do controlador** (cluster) e que os switches mantenham o encaminhamento se o controlador falhar.
- Proteja o canal de controle (TLS) e a API.
- Adote SDN gradualmente (campus, datacenter, WAN) e valide em laboratório (Mininet, Containerlab).
- Padronize APIs e modelos de dados (YANG, OpenConfig).

## Erros comuns
> [!warning] Cuidado
> - Achar que SDN é igual a OpenFlow; hoje há várias abordagens (overlays, controladores de datacenter, SD-WAN).
> - Controlador como ponto único de falha ou sem segurança.
> - Instalar fluxos demais, estourando a tabela TCAM dos switches.
> - Ignorar a latência do *packet-in* em fluxos curtos.

## Referências para aprofundar
- ONF, *OpenFlow Switch Specification*; McKeown et al., *OpenFlow: Enabling Innovation in Campus Networks*.
- RFC 7426 (arquitetura SDN); Kreutz et al., *Software-Defined Networking: A Comprehensive Survey*.

## Veja também
[[Virtualizacao de redes]] · [[NFV]] · [[Tabela de roteamento]] · [[SD-WAN]] · [[_MOC - Redes Modernas]]

