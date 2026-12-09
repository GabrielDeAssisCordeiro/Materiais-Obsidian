---
titulo: "MOC - Camada de Rede e Endereçamento"
aliases:
  - "Camada de Rede e Endereçamento"
tags:
  - "redesdecomputadores"
  - "ip"
tipo: "moc"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[IPv4 cabecalho]]"
  - "[[IPv4 classes CIDR e mascaras]]"
  - "[[Subnetting e VLSM]]"
  - "[[Exercicios resolvidos de subnetting]]"
  - "[[Home]]"
---

# MOC - Camada de Rede e Endereçamento

## Resumo
Mapa da camada de rede: como os dispositivos são **endereçados** (IPv4 e IPv6), como as redes são **divididas** (subnetting e VLSM), como funciona a **tradução** de endereços (NAT), os mecanismos de **controle e diagnóstico** (ICMP, MTU) e a **configuração automática** (DHCP, SLAAC).

## Conceitos-chave
Prefixo, máscara, sub-rede, TTL, MTU, NAT, SLAAC e lease.

## Como funciona
Ordem de estudo:

1. [[IPv4 cabecalho]]: Cabeçalho, TTL, protocolo e encaminhamento
2. [[IPv4 classes CIDR e mascaras]]: Máscaras, prefixos, classes históricas e sumarização
3. [[Subnetting e VLSM]]: Subnetting uniforme e VLSM passo a passo
4. [[Exercicios resolvidos de subnetting]]: Sete exercícios resolvidos e conferidos
5. [[NAT e PAT e enderecos privados]]: RFC 1918, NAT estático, dinâmico e PAT
6. [[IPv6 formato e tipos de endereco]]: Formato, compressão, tipos e cabeçalho IPv6
7. [[SLAAC e transicao para IPv6]]: Autoconfiguração, NDP, EUI-64 e transição
8. [[ICMP]]: ping, traceroute e mensagens de erro
9. [[Fragmentacao e MTU]]: MTU, MSS, fragmentação e PMTUD
10. [[DHCP]]: DORA, opções, relay e renovação
11. [[DHCPv6]]: Stateful, stateless e delegação de prefixo

```mermaid
flowchart LR
  A[IPv4] --> B[Máscaras e CIDR] --> C[Subnetting e VLSM] --> D[NAT] --> E[IPv6] --> F[ICMP e MTU] --> G[DHCP]
```

## Exemplo prático
> [!example] Meta
> Dado um bloco `/24`, elaborar um plano de endereçamento VLSM para uma empresa com quatro redes e enlaces ponto a ponto, e configurá-lo em um router.

## Boas práticas
- Resolva os exercícios de subnetting todos os dias na semana 3; o objetivo é calcular de cabeça em menos de um minuto.
- Marque a semana 3 no [[Roteiro de estudos]].

## Erros comuns
> [!warning] Atenção
> Errar o alinhamento de blocos e o −2 dos hosts causa a maior parte dos erros em provas.

## Referências para aprofundar
- Kurose & Ross, cap. 4. RFCs 791, 8200, 2131, 4632.

## Veja também
[[Home]] · [[_MOC - Camada Fisica e Enlace]] · [[_MOC - Roteamento e Comutacao]]

