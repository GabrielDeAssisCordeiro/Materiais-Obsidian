---
titulo: "MOC - Camada de Transporte"
aliases:
  - "Camada de Transporte"
tags:
  - "redesdecomputadores"
  - "transporte"
tipo: "moc"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[Portas e sockets]]"
  - "[[UDP]]"
  - "[[TCP cabecalho]]"
  - "[[TCP handshake e encerramento de conexao]]"
  - "[[Home]]"
---

# MOC - Camada de Transporte

## Resumo
Mapa da camada de transporte: como processos se comunicam fim a fim por meio de portas, como o TCP garante entrega confiável com controle de fluxo e de congestionamento, como o UDP oferece comunicação leve e como o QUIC combina ambos.

## Conceitos-chave
Porta, socket, 5-tupla, segmento, ACK, janela, cwnd e RTT.

## Como funciona
Ordem de estudo:

1. [[Portas e sockets]]: Portas, sockets e multiplexação
2. [[UDP]]: Cabeçalho, usos e comportamento sem conexão
3. [[TCP cabecalho]]: Cabeçalho, flags e serviços do TCP
4. [[TCP handshake e encerramento de conexao]]: Handshake de três vias e estados
5. [[TCP sequencia ACK e janela deslizante]]: ACK cumulativo, janela, SACK e RTO
6. [[TCP controle de congestionamento]]: Slow start, AIMD, CUBIC e BBR
7. [[TCP vs UDP]]: Quando usar cada protocolo
8. [[QUIC]]: Transporte sobre UDP e HTTP/3

```mermaid
flowchart LR
  A[Portas e sockets] --> B[UDP] --> C[TCP] --> D[Handshake] --> E[Janela] --> F[Congestionamento] --> G[TCP vs UDP] --> H[QUIC]
```

## Exemplo prático
> [!example] Meta
> Capturar um handshake TCP no Wireshark, identificar SYN, SYN+ACK e ACK, e calcular o throughput máximo a partir de janela e RTT.

## Boas práticas
- Resolva à mão os cálculos de janela/RTT e de cwnd.
- Execute o laboratório de captura de handshake da pasta de laboratórios.
- Marque a semana 5 no [[Roteiro de estudos]].

## Erros comuns
> [!warning] Atenção
> Confundir controle de fluxo (receptor) com controle de congestionamento (rede) é a dúvida mais comum.

## Referências para aprofundar
- Kurose & Ross, cap. 3. RFC 9293, RFC 9000.

## Veja também
[[Home]] · [[_MOC - Roteamento e Comutacao]] · [[_MOC - Camada de Aplicacao e Servicos]]

