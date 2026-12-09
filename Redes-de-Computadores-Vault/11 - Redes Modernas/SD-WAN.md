---
titulo: "SD-WAN"
aliases:
  - "SD-WAN"
  - "WAN definida por software"
  - "Overlay WAN"
  - "Zero Touch Provisioning"
tags:
  - "redesdecomputadores"
  - "redes-modernas"
tipo: "conceito"
nivel: "avancado"
criado: "2026-11-19"
relacionados:
  - "[[SDN e OpenFlow]]"
  - "[[VPN IPsec SSL e WireGuard]]"
  - "[[QoS conceitos]]"
  - "[[_MOC - Redes Modernas]]"
---

# SD-WAN

## Resumo
A **SD-WAN** (*Software-Defined WAN*) aplica os princípios de SDN à rede de longa distância: constrói uma **rede overlay** sobre **vários meios de transporte** (MPLS, banda larga, 4G/5G) e decide, **por aplicação e em tempo real**, qual caminho usar, com gerenciamento centralizado. Permite substituir ou complementar links MPLS caros por Internet comum, mantendo desempenho e segurança.

## Conceitos-chave
- **Equipamentos de borda (CPE/edge):** instalados nos sites; criam túneis (normalmente IPsec ou DTLS) sobre qualquer link.
- **Orquestrador/controlador centralizado:** define políticas e configurações para todos os sites, com painel único.
- **Transportes múltiplos:** MPLS, fibra dedicada, banda larga, 4G/5G; usados **simultaneamente** (ativo/ativo).
- **Roteamento por aplicação (*application-aware*):** identifica aplicações (voz, ERP, SaaS) e escolhe o melhor caminho conforme SLA (latência, jitter, perda).
- **Monitoramento de caminhos:** sondas medem continuamente os parâmetros de cada link.
- **ZTP (*Zero Touch Provisioning*):** o equipamento novo se configura sozinho ao ser ligado.
- **Segurança integrada:** criptografia, firewall, segmentação por VRF; evolução para **SASE** (SD-WAN + segurança na nuvem).
- **Acesso direto à nuvem (*cloud on-ramp / local breakout*):** tráfego para SaaS sai direto da filial, sem passar pela matriz.

## Como funciona
```mermaid
graph TD
  ORQ[Orquestrador e controlador na nuvem] -.políticas.-> E1[Edge Matriz]
  ORQ -.políticas.-> E2[Edge Filial A]
  ORQ -.políticas.-> E3[Edge Filial B]
  E1 --- MPLS[(MPLS)]
  E1 --- INT[(Internet banda larga)]
  E2 --- INT
  E2 --- LTE[(4G/5G)]
  E3 --- INT
  E3 --- MPLS
  INT --> CLOUD[SaaS e nuvem pública]
```

| Aspecto | WAN tradicional (MPLS) | SD-WAN |
|---|---|---|
| Transporte | MPLS dedicado | Qualquer link (híbrido) |
| Custo por Mbps | Alto | Menor (banda larga) |
| Configuração | Por equipamento, manual | Central e automática (ZTP) |
| Escolha de caminho | Roteamento estático/dinâmico simples | Por aplicação e SLA em tempo real |
| Acesso à nuvem | Via matriz (*backhaul*) | Direto (*breakout*) |
| Visibilidade | Limitada | Painel por aplicação e link |

**Política exemplo:** voz → link com latência < 150 ms, jitter < 30 ms e perda < 1%; se o link primário violar o SLA, o tráfego muda para o secundário em menos de 1 s.

## Exemplo prático
> [!example] Decisão por SLA
> Filial com dois links: fibra (RTT 20 ms, perda 0,1%) e 4G (RTT 60 ms, perda 2%). A política de **voz** exige perda < 1% e RTT < 150 ms: apenas a fibra atende. Se a fibra degradar (perda de 3%), o SD-WAN move a voz ao 4G apenas se ele atender o SLA; senão, **replica pacotes** pelos dois caminhos (FEC/duplicação). O tráfego de **backup** (sem SLA) usa o link mais barato.
>
> **Custo:** MPLS 50 Mbps = R$ 4.000/mês; banda larga empresarial 300 Mbps = R$ 800/mês. Substituir o MPLS por dois links de banda larga (R$ 1.600/mês) reduz o custo mensal de transporte em 60% e multiplica a banda por 12 (valores ilustrativos).

## Boas práticas
- Mantenha pelo menos **dois links de operadoras diferentes** por site crítico.
- Defina classes de aplicação e SLAs antes de configurar as políticas; meça antes e depois.
- Integre segurança (firewall, filtragem, segmentação) ou adote SASE.
- Planeje o endereçamento e o roteamento entre o overlay e as redes locais (BGP/OSPF).

## Erros comuns
> [!warning] Cuidado
> - Achar que SD-WAN "cria" banda ou qualidade em um link ruim.
> - Substituir todo o MPLS de uma vez, sem fase piloto.
> - Ignorar o impacto do **MTU** (encapsulamento IPsec) em aplicações sensíveis.
> - Dependência de um único fornecedor e de seu orquestrador na nuvem sem plano de contingência.

## Referências para aprofundar
- MEF 70 (definição de SD-WAN); documentação de Cisco, VMware, Fortinet, Versa e Palo Alto.
- Gartner/IDC (análises de mercado) e RFC 4364 (VPNs BGP/MPLS) para comparação.

## Veja também
[[SDN e OpenFlow]] · [[VPN IPsec SSL e WireGuard]] · [[QoS conceitos]] · [[BGP e sistemas autonomos]] · [[_MOC - Redes Modernas]]

