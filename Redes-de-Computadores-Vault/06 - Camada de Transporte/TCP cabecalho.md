---
titulo: "TCP: cabeçalho e segmento"
aliases:
  - "TCP"
  - "Transmission Control Protocol"
  - "Segmento TCP"
  - "Cabeçalho TCP"
tags:
  - "redesdecomputadores"
  - "tcp"
tipo: "protocolo"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[TCP handshake e encerramento de conexao]]"
  - "[[TCP sequencia ACK e janela deslizante]]"
  - "[[TCP controle de congestionamento]]"
  - "[[_MOC - Camada de Transporte]]"
---

# TCP: cabeçalho e segmento

## Resumo
O **TCP** (*Transmission Control Protocol*, RFC 9293, que substitui a RFC 793) oferece um **fluxo de bytes confiável, ordenado e orientado a conexão** sobre o IP, que não garante nada. Para isso, usa números de sequência, confirmações, retransmissão, controle de fluxo e controle de congestionamento. É o transporte de HTTP/1.1, HTTP/2, SSH, SMTP e da maioria das aplicações que exigem integridade.

## Conceitos-chave
- **Orientado a conexão:** estabelece estado nas duas pontas antes de enviar dados (ver [[TCP handshake e encerramento de conexao]]).
- **Fluxo de bytes:** o TCP não preserva limites de "mensagens".
- **Full-duplex:** dados fluem nos dois sentidos.
- **Confiável:** detecta perda e retransmite; entrega em ordem e sem duplicatas.
- **MSS (Maximum Segment Size):** maior carga por segmento; negociado no SYN (1.460 em Ethernet/IPv4).
- **Protocolo IP número 6.**

## Como funciona
Cabeçalho (mínimo 20 bytes, máximo 60):

| Campo | Bits | Função |
|---|---|---|
| Porta de origem / destino | 16 + 16 | Identificam os processos |
| Número de sequência | 32 | Posição do primeiro byte do segmento |
| Número de confirmação (ACK) | 32 | Próximo byte esperado |
| Data offset | 4 | Tamanho do cabeçalho em palavras de 32 bits |
| Reservado | 4 | Zeros |
| Flags | 8 | CWR, ECE, URG, **ACK**, PSH, **RST**, **SYN**, **FIN** |
| Window | 16 | Janela de recepção (controle de fluxo) |
| Checksum | 16 | Cabeçalho + dados + pseudo-cabeçalho |
| Urgent pointer | 16 | Raro |
| Opções | até 40 B | MSS, window scale, SACK, timestamps |

| Flag | Significado |
|---|---|
| SYN | Sincronizar números de sequência (abrir conexão) |
| ACK | O campo de confirmação é válido |
| FIN | O remetente terminou de enviar |
| RST | Reiniciar/abortar a conexão |
| PSH | Entregar imediatamente à aplicação |

```mermaid
flowchart LR
  A[Aplicação: fluxo de bytes] --> B[TCP segmenta em MSS]
  B --> C[Adiciona cabeçalho: portas, seq, ack, janela]
  C --> D[IP]
  D --> E[Rede]
```

## Exemplo prático
```text
$ sudo tcpdump -nn -c 3 'tcp port 443'
IP 192.168.1.10.50001 > 203.0.113.10.443: Flags [S],  seq 0, win 64240, options [mss 1460,sackOK,TS val 1 ecr 0,nop,wscale 7], length 0
IP 203.0.113.10.443 > 192.168.1.10.50001: Flags [S.], seq 0, ack 1, win 65160, options [mss 1460,sackOK,TS val 9 ecr 1,nop,wscale 7], length 0
IP 192.168.1.10.50001 > 203.0.113.10.443: Flags [.],  seq 1, ack 1, win 502, length 0
```
> [!example] Leitura
> `[S]` = SYN; `[S.]` = SYN+ACK (o ponto representa ACK); `[.]` = ACK. `mss 1460` indica 1.500 − 40. `wscale 7` multiplica a janela por 2⁷ = 128. O tcpdump mostra números de sequência **relativos** por padrão (use `-S` para absolutos).

## Boas práticas
- Alinhe MSS e MTU (use *MSS clamping* em VPNs e túneis).
- Habilite window scaling e SACK (padrão em sistemas modernos).
- Observe retransmissões e janelas zero em capturas (`tcp.analysis.*` no Wireshark).

## Erros comuns
> [!warning] Cuidado
> - Esperar que um `send()` corresponda a um `recv()`: o TCP pode agrupar ou dividir os bytes.
> - Confundir PSH com prioridade; ele só pede entrega imediata ao receptor.
> - Esquecer que o TCP tem estado: firewalls stateful e NAT mantêm tabelas por conexão.

## Referências para aprofundar
- RFC 9293 (TCP), RFC 7323 (window scale e timestamps), RFC 2018 (SACK).
- Stevens, *TCP/IP Illustrated*, vol. 1.

## Veja também
[[TCP handshake e encerramento de conexao]] · [[TCP sequencia ACK e janela deslizante]] · [[TCP controle de congestionamento]] · [[Portas e sockets]] · [[_MOC - Camada de Transporte]]

