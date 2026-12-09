---
titulo: "MOC - Redes Modernas"
aliases:
  - "Redes Modernas"
tags:
  - "redesdecomputadores"
  - "redes-modernas"
tipo: "moc"
nivel: "avancado"
criado: "2026-11-19"
relacionados:
  - "[[Virtualizacao de redes]]"
  - "[[SDN e OpenFlow]]"
  - "[[NFV]]"
  - "[[SD-WAN]]"
  - "[[Home]]"
---

# MOC - Redes Modernas

## Resumo
Mapa das redes modernas: virtualização e programabilidade (SDN, NFV), WAN e nuvem, arquitetura de datacenter, automação com IaC, containers, computação de borda e a adoção do IPv6 em produção.

## Conceitos-chave
Overlay, underlay, plano de controle, VNF, VPC, spine-leaf, VXLAN, idempotência, CNI e dual stack.

## Como funciona
Ordem de estudo:

1. [[Virtualizacao de redes]]: VLAN, VRF, namespaces, switches virtuais e overlays
2. [[SDN e OpenFlow]]: Separação dos planos de controle e de dados; OpenFlow
3. [[NFV]]: Funções de rede em software e orquestração
4. [[SD-WAN]]: WAN sobre múltiplos transportes com políticas por aplicação
5. [[Redes em nuvem]]: VPC, sub-redes, security groups, NAT e peering
6. [[Datacenter spine-leaf e VXLAN]]: Topologia Clos, overlay VXLAN e EVPN
7. [[Automacao de redes]]: Ansible, Netmiko e boas práticas
8. [[NETCONF YANG e Infrastructure as Code]]: Modelos YANG, NETCONF/RESTCONF e Terraform
9. [[Containers e redes]]: Docker, Kubernetes, CNI e NetworkPolicy
10. [[Edge computing]]: Processamento próximo à origem dos dados
11. [[IPv6 em producao]]: Plano de endereçamento, dual stack e segurança

```mermaid
flowchart LR
  A[Virtualização] --> B[SDN] --> C[NFV] --> D[SD-WAN] --> E[Nuvem] --> F[Spine-leaf e VXLAN]
  F --> G[Automação] --> H[NETCONF, YANG e IaC] --> I[Containers] --> J[Edge] --> K[IPv6 em produção]
```

## Exemplo prático
> [!example] Meta
> Descrever uma arquitetura moderna: VPC em duas AZs, aplicação em Kubernetes com NetworkPolicy, rede do datacenter em spine-leaf com VXLAN e a automação de tudo com Terraform e Ansible, tudo com dual stack IPv6.

## Boas práticas
- Reproduza os conceitos em laboratório (Containerlab, Mininet, Docker, Terraform em conta gratuita).
- Marque a semana 9 no [[Roteiro de estudos]].

## Erros comuns
> [!warning] Atenção
> Adotar tecnologias novas sem dominar os fundamentos de endereçamento, roteamento e segurança gera redes difíceis de operar.

## Referências para aprofundar
- Kurose & Ross, caps. 4 a 8 (visão geral); documentação de ONF, ETSI, IETF e dos provedores de nuvem.

## Veja também
[[Home]] · [[_MOC - Gerenciamento e Troubleshooting]] · [[_MOC - Laboratorios Praticos]]

