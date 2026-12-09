---
titulo: "TCP: handshake e encerramento de conexão"
aliases:
  - "Three-way handshake"
  - "SYN"
  - "FIN"
  - "TIME_WAIT"
  - "Estados TCP"
tags:
  - "redesdecomputadores"
  - "tcp"
tipo: "protocolo"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[TCP cabecalho]]"
  - "[[TCP sequencia ACK e janela deslizante]]"
  - "[[Portas e sockets]]"
  - "[[_MOC - Camada de Transporte]]"
---

# TCP: handshake e encerramento de conexão

## Resumo
Uma conexão TCP é aberta com um **handshake de três vias** (SYN, SYN+ACK, ACK), que sincroniza os números de sequência iniciais e negocia opções (MSS, window scale, SACK). É encerrada, normalmente, com **quatro segmentos** (FIN/ACK em cada sentido) ou, abruptamente, com **RST**.

## Conceitos-chave
- **ISN (Initial Sequence Number):** número de sequência inicial, escolhido de forma imprevisível.
- **SYN e FIN consomem 1 número de sequência** cada.
- **Estados principais:** LISTEN, SYN_SENT, SYN_RECEIVED, ESTABLISHED, FIN_WAIT_1, FIN_WAIT_2, CLOSE_WAIT, LAST_ACK, TIME_WAIT, CLOSED.
- **Half-close:** um lado fecha seu envio (FIN) mas ainda recebe.
- **TIME_WAIT:** o lado que fecha primeiro espera 2 × MSL (no Linux, 60 s) para garantir a entrega do último ACK e descartar segmentos atrasados.
- **RST:** encerramento imediato; resposta a segmentos para portas fechadas.

## Como funciona
**Abertura:**
1. Cliente → servidor: `SYN, seq = x`.
2. Servidor → cliente: `SYN+ACK, seq = y, ack = x + 1`.
3. Cliente → servidor: `ACK, seq = x + 1, ack = y + 1`.

```mermaid
sequenceDiagram
    participant C as Cliente
    participant S as Servidor
    C->>S: SYN seq=1000
    S-->>C: SYN+ACK seq=5000 ack=1001
    C->>S: ACK seq=1001 ack=5001
    Note over C,S: ESTABLISHED
    C->>S: FIN seq=1001+n
    S-->>C: ACK
    S->>C: FIN
    C-->>S: ACK
    Note over C: TIME_WAIT por 2 x MSL
```

**Encerramento:** cada sentido é fechado separadamente: `FIN` → `ACK` e depois o outro `FIN` → `ACK`. Em muitos casos, o `ACK` e o segundo `FIN` vêm juntos.

| Estado | Quem | Significado |
|---|---|---|
| LISTEN | Servidor | Aguardando conexões |
| SYN_SENT | Cliente | SYN enviado |
| SYN_RECEIVED | Servidor | SYN recebido, SYN+ACK enviado |
| ESTABLISHED | Ambos | Conexão aberta |
| CLOSE_WAIT | Quem recebeu FIN | Aguardando a aplicação fechar |
| TIME_WAIT | Quem fechou primeiro | Espera de segurança |

## Exemplo prático
> [!example] Números reais
> O cliente escolhe ISN = 1000 e envia `SYN seq=1000`. O servidor escolhe ISN = 5000 e responde `seq=5000, ack=1001`. O cliente confirma `ack=5001`. A partir daí, o primeiro byte de dados do cliente tem seq = **1001** e o do servidor tem seq = **5001**.
>
> **Custo em tempo:** o handshake consome **1 RTT** antes do primeiro dado. Com TLS 1.3 sobre TCP, soma-se mais 1 RTT; com RTT de 50 ms, a primeira requisição HTTP sai após ≈ 100 ms.

```bash
ss -tan state time-wait | wc -l          # contagem de TIME_WAIT
sudo tcpdump -nn 'tcp[tcpflags] & (tcp-syn|tcp-fin|tcp-rst) != 0'
nc -zv 203.0.113.10 443                  # testa o handshake (conexão aberta?)
```

## Boas práticas
- Em servidores de alta carga, monitore filas de `SYN` e `TIME_WAIT`; ajuste `somaxconn` e backlog.
- Use **SYN cookies** (proteção contra SYN flood) e limites de taxa de conexão.
- Prefira *keep-alive* e reuso de conexões (HTTP persistente) para reduzir handshakes.

## Erros comuns
> [!warning] Cuidado
> - Muitos `CLOSE_WAIT` indicam que a aplicação não está fechando sockets (bug).
> - Interpretar `RST` como "queda de rede": pode ser apenas porta fechada ou firewall.
> - Achar que TIME_WAIT é um problema por si só: é um comportamento protetivo normal.

## Referências para aprofundar
- RFC 9293 (máquina de estados), RFC 4987 (SYN flooding), RFC 6528 (ISN).
- Kurose & Ross, seção 3.5.6.

## Veja também
[[TCP cabecalho]] · [[TCP sequencia ACK e janela deslizante]] · [[Portas e sockets]] · [[_MOC - Camada de Transporte]]

