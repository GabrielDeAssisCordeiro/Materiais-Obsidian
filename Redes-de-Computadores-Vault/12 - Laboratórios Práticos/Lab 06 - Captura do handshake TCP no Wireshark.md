---
titulo: "Lab 06: Captura do handshake TCP no Wireshark"
aliases:
  - "Lab 06"
tags:
  - "redesdecomputadores"
  - "laboratorios"
tipo: "laboratorio"
nivel: "iniciante"
criado: "2026-11-19"
relacionados:
  - "[[TCP handshake e encerramento de conexao]]"
  - "[[Wireshark e tcpdump]]"
  - "[[TCP cabecalho]]"
---

# Lab 06: Captura do handshake TCP no Wireshark

## Resumo
**Objetivo:** Capturar e analisar o handshake de três vias, a troca de dados e o encerramento de uma conexão TCP, identificando flags, números de sequência e ACK.

**Pré-requisitos:** Conhecer [[TCP handshake e encerramento de conexao]] e [[TCP cabecalho]]; Wireshark instalado e Python 3 (ou qualquer servidor web local). Em Linux, o Wireshark precisa de permissão de captura (grupo `wireshark`).

**Duração estimada:** 45 a 90 minutos.

## Conceitos-chave
- **Ferramentas:** Wireshark (interface `Loopback: lo` ou `Adapter for loopback traffic capture` no Windows), `curl`, `python3 -m http.server`.
- **Filtro de captura:** `tcp port 8000`; **filtro de exibição:** `tcp.port == 8000`.

## Como funciona
### Topologia
```mermaid
sequenceDiagram
    participant C as curl (cliente)
    participant S as http.server (porta 8000)
    C->>S: SYN
    S-->>C: SYN, ACK
    C->>S: ACK
    C->>S: GET / (PSH, ACK)
    S-->>C: HTTP 200 + dados
    C->>S: FIN, ACK
    S-->>C: FIN, ACK
    C->>S: ACK
```

### Passo a passo
1. Inicie o servidor em um terminal: `python3 -m http.server 8000`.
2. Abra o Wireshark, selecione a interface de loopback e inicie a captura com o filtro de captura `tcp port 8000`.
3. Em outro terminal: `curl -s http://127.0.0.1:8000/ > /dev/null`.
4. Pare a captura e aplique o filtro de exibição `tcp.port == 8000`.
5. **Identifique os três primeiros pacotes** e preencha a tabela (use *Edit → Preferences → Protocols → TCP → Relative sequence numbers* desmarcado para ver valores absolutos):

| Nº | Flags | Seq | Ack | Observação |
|---|---|---|---|---|
| 1 | SYN | x | 0 | Opções: MSS, SACK, timestamps, window scale |
| 2 | SYN, ACK | y | x + 1 | |
| 3 | ACK | x + 1 | y + 1 | |

6. Selecione um pacote e expanda **Transmission Control Protocol**; localize `Source Port` (efêmera), `Destination Port` (8000), `Flags`, `Window` e `Options`.
7. Use **Statistics → Flow Graph** (TCP flows) e **Analyze → Follow → TCP Stream** para ver o diálogo HTTP.
8. Meça o **tempo do handshake**: `Statistics → TCP Stream Graphs → Round Trip Time` ou a diferença de tempo entre SYN e ACK final (coluna *Time*).
9. Repita a captura com um servidor remoto (`tcpdump -nn -w hand.pcap 'host exemplo.com and tcp port 80'` + `curl http://exemplo.com`) e compare os RTTs.

## Exemplo prático
> [!example] Resultado esperado
> - Pacotes 1 a 3: **SYN**, **SYN, ACK**, **ACK**, com `Ack = Seq + 1` em cada resposta (SYN consome 1 número de sequência).
> - Depois, `PSH, ACK` com a requisição `GET / HTTP/1.0` (o `http.server` do Python responde em HTTP/1.0 e fecha a conexão), a resposta `HTTP/1.0 200 OK` com os dados e, por fim, os `FIN, ACK` e `ACK` finais.
> - Em loopback o **MSS** é bem maior que 1.460 (o MTU de `lo` é 65.536) e o RTT é da ordem de microssegundos. Em um servidor remoto, o tempo SYN → SYN/ACK é aproximadamente 1 RTT da rede (ex.: 40 ms).
> - Por que o *Follow TCP Stream* mostra o texto HTTP em claro: não há TLS (é HTTP puro).

## Boas práticas
- Capture apenas o necessário e proteja os arquivos `.pcap`.
- Salve a captura em `Anexos/` do vault para consulta.
- Cuide para capturar só em redes e hosts autorizados.

## Erros comuns
> [!warning] Troubleshooting do laboratório
> - **Nenhum pacote aparece:** interface errada (use loopback para `127.0.0.1`), filtro de captura incorreto ou falta de permissão.
> - **Só vê `RST`:** o servidor não está escutando na porta 8000 (confirme com `ss -tln | grep 8000`).
> - **Números de sequência pequenos (0, 1):** o Wireshark mostra valores **relativos**; desmarque a opção para ver os absolutos.
> - **Checksum "incorreto":** efeito do *checksum offload* da placa; ignore em capturas locais.

> [!question] Desafio extra
> 1. Force **retransmissões** em ambiente de laboratório: `sudo tc qdisc add dev lo root netem loss 10%`, repita o `curl` com arquivos maiores e filtre `tcp.analysis.retransmission`. Remova com `sudo tc qdisc del dev lo root`.
> 2. Compare o handshake de **HTTP** com o de **HTTPS** (adicione o *TLS ClientHello*; filtro `tls.handshake.type == 1`).
> 3. Calcule o throughput máximo teórico com janela de 65.535 bytes e o RTT medido.

## Referências para aprofundar
- RFC 9293; Chappell, *Wireshark Network Analysis*; documentação do Wireshark.
- Nota [[TCP sequencia ACK e janela deslizante]].

## Veja também
[[TCP handshake e encerramento de conexao]] · [[TCP cabecalho]] · [[Wireshark e tcpdump]] · [[TCP sequencia ACK e janela deslizante]] · [[_MOC - Laboratorios Praticos]]

