---
titulo: "MOC - Laboratórios Práticos"
aliases:
  - "Laboratórios Práticos"
tags:
  - "redesdecomputadores"
  - "laboratorios"
tipo: "moc"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[Lab 01 - VLANs e trunk]]"
  - "[[Lab 02 - Subnetting e plano de enderecamento]]"
  - "[[Lab 03 - Roteamento estatico e OSPF]]"
  - "[[Lab 04 - DHCP e NAT]]"
  - "[[Home]]"
---

# MOC - Laboratórios Práticos

## Resumo
Oito laboratórios guiados, que cobrem o curso de ponta a ponta. Todos usam ferramentas **gratuitas**: Cisco Packet Tracer, GNS3, EVE-NG, Containerlab, Wireshark e utilitários Linux. Cada laboratório tem objetivo, pré-requisitos, topologia, passo a passo, resultado esperado, troubleshooting e um desafio extra.

## Conceitos-chave
- **Packet Tracer:** simulador gratuito da Cisco Networking Academy (ótimo para os labs 1, 3, 4 e 7).
- **GNS3 e EVE-NG:** emulação de equipamentos reais (imagens próprias necessárias).
- **Containerlab:** laboratórios de rede com containers (Linux, FRR, Nokia SR Linux).
- **Linux:** VMs (VirtualBox) ou containers para os labs de DNS, Wireshark e WireGuard.
- **Wireshark/tcpdump:** observação do tráfego em todos os labs.

## Como funciona
Ordem sugerida (alinhada ao [[Roteiro de estudos]]):

1. [[Lab 01 - VLANs e trunk]]: VLANs, trunk 802.1Q e isolamento
2. [[Lab 02 - Subnetting e plano de enderecamento]]: VLSM em um /22 com validação em Python
3. [[Lab 03 - Roteamento estatico e OSPF]]: Estático vs. OSPF em três routers
4. [[Lab 04 - DHCP e NAT]]: Servidor DHCP e PAT com rede ISP simulada
5. [[Lab 05 - DNS local com dnsmasq e BIND]]: dnsmasq e BIND: cache e zona autoritativa
6. [[Lab 06 - Captura do handshake TCP no Wireshark]]: SYN, SYN/ACK, ACK e encerramento na captura
7. [[Lab 07 - Firewall e ACLs]]: ACLs entre zonas e firewall stateful com nftables
8. [[Lab 08 - VPN site-to-site com WireGuard]]: Túnel WireGuard entre dois sites

| Lab | Semana do roteiro | Nível | Ferramenta principal |
|---|---|---|---|
| 1 | 2 | Iniciante | Packet Tracer |
| 2 | 3 | Intermediário | Python |
| 3 | 4 | Intermediário | Packet Tracer / GNS3 |
| 4 | 3 e 4 | Intermediário | Packet Tracer |
| 5 | 5 e 6 | Intermediário | Linux (dnsmasq, BIND) |
| 6 | 5 | Iniciante | Wireshark |
| 7 | 7 | Intermediário | Packet Tracer + nftables |
| 8 | 7 e 9 | Avançado | Linux (WireGuard) |

```mermaid
flowchart LR
  A[Lab 1 VLANs] --> B[Lab 2 Subnetting] --> C[Lab 3 Roteamento] --> D[Lab 4 DHCP e NAT]
  D --> E[Lab 5 DNS] --> F[Lab 6 Wireshark] --> G[Lab 7 Firewall] --> H[Lab 8 VPN]
```

## Exemplo prático
> [!example] Como estudar um laboratório
> 1. Leia o objetivo e monte a topologia sem copiar os comandos.
> 2. Configure usando a nota teórica como consulta.
> 3. Compare com o resultado esperado e use o troubleshooting.
> 4. Faça o **desafio extra** e registre o aprendizado em uma nota diária.

## Boas práticas
- Faça um *snapshot* de VMs e salve as configurações a cada etapa.
- Anote os comandos `show` e capturas em `Anexos/`.
- Execute tudo em **ambiente isolado**; nunca teste varreduras ou capturas em redes de terceiros.

## Erros comuns
> [!warning] Atenção
> Copiar e colar comandos sem entender o resultado limita o aprendizado. Pare em cada etapa e preveja o que deve acontecer.

## Referências para aprofundar
- Cisco Networking Academy (Packet Tracer), docs do GNS3, EVE-NG e Containerlab.
- Documentação do Wireshark, BIND, dnsmasq e WireGuard.

## Veja também
[[Home]] · [[Roteiro de estudos]] · [[_MOC - Redes Modernas]] · [[_MOC - Revisao]]

