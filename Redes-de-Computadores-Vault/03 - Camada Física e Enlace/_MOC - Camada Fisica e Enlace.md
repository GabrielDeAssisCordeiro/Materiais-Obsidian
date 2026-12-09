---
titulo: "MOC - Camada Física e Enlace"
aliases:
  - "Camada Física e Enlace"
tags:
  - "redesdecomputadores"
  - "enlace"
tipo: "moc"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[Sinais e codificacao]]"
  - "[[Cabeamento UTP fibra e coaxial]]"
  - "[[Padroes Ethernet]]"
  - "[[Enderecamento MAC]]"
  - "[[Home]]"
---

# MOC - Camada Física e Enlace

## Resumo
Mapa das camadas **física** (bits no meio) e de **enlace** (entrega de quadros no mesmo segmento): sinais, cabos, Ethernet, endereçamento MAC, switching, VLANs, prevenção de loops e agregação de links.

## Conceitos-chave
Quadro, MAC, domínio de colisão, domínio de broadcast, VLAN, trunk e árvore geradora.

## Como funciona
Ordem de estudo:

1. [[Sinais e codificacao]]: Nyquist, Shannon, codificação de linha e modulação
2. [[Cabeamento UTP fibra e coaxial]]: UTP, T568A/B, fibra, conectores e PoE
3. [[Padroes Ethernet]]: Evolução do IEEE 802.3, de 10 Mbps a 400 Gbps
4. [[Enderecamento MAC]]: Estrutura do MAC, unicast, multicast e broadcast
5. [[Quadro Ethernet]]: Campos, tamanhos mínimo e máximo, EtherType
6. [[Deteccao e correcao de erros]]: Paridade, checksum, CRC e Hamming com exemplos
7. [[CSMA-CD]]: Acesso ao meio half-duplex, colisões e backoff
8. [[Switches e tabela MAC]]: Aprendizado, flooding, forwarding e domínios
9. [[VLANs e 802.1Q]]: Segmentação lógica e tag 802.1Q
10. [[Trunking]]: Enlaces tronco, VLAN nativa e DTP
11. [[STP e RSTP]]: Prevenção de loops, eleição do root e RSTP
12. [[Agregacao de links LACP]]: EtherChannel e balanceamento por fluxo
13. [[ARP]]: Resolução IP→MAC e cache

```mermaid
flowchart LR
  A[Sinais] --> B[Cabos] --> C[Ethernet] --> D[MAC e quadro]
  D --> E[Switch] --> F[VLAN e trunk] --> G[STP e LACP] --> H[ARP]
```

## Exemplo prático
> [!example] Meta
> Montar e explicar uma LAN com duas VLANs, trunk entre switches, STP e agregação. O laboratório de VLANs e trunk da pasta de laboratórios aplica esses conceitos.

## Boas práticas
- Faça à mão os cálculos de CRC e de MAC multicast.
- Execute os comandos `show` em um simulador (Packet Tracer) a cada nota.
- Marque a semana 2 no [[Roteiro de estudos]].

## Erros comuns
> [!warning] Atenção
> Confundir domínio de colisão com domínio de broadcast é a dúvida mais comum desta pasta.

## Referências para aprofundar
- Kurose & Ross, cap. 6. IEEE 802.3, 802.1Q e 802.1D.

## Veja também
[[Home]] · [[_MOC - Modelos de Referencia]] · [[_MOC - Camada de Rede e Enderecamento]]

