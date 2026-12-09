---
titulo: "TCP: sequência, ACK e janela deslizante"
aliases:
  - "Janela deslizante"
  - "Controle de fluxo"
  - "Números de sequência"
  - "ACK cumulativo"
  - "SACK"
  - "RTO"
tags:
  - "redesdecomputadores"
  - "tcp"
tipo: "protocolo"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[TCP cabecalho]]"
  - "[[TCP handshake e encerramento de conexao]]"
  - "[[TCP controle de congestionamento]]"
  - "[[_MOC - Camada de Transporte]]"
---

# TCP: sequência, ACK e janela deslizante

## Resumo
Para ser **confiável**, o TCP numera cada byte, exige confirmações (ACKs) e retransmite o que se perde. Para ser **eficiente**, não espera o ACK de cada segmento: mantém várias dados "em voo" dentro de uma **janela deslizante**. O **controle de fluxo** garante que o remetente não sobrecarregue o receptor, usando a janela anunciada (*rwnd*).

## Conceitos-chave
- **Número de sequência:** posição, no fluxo de bytes, do primeiro byte do segmento.
- **ACK cumulativo:** confirma todos os bytes até `ack − 1` e indica o **próximo byte esperado**.
- **ACK duplicado:** receptor reenvia o mesmo ACK ao receber segmento fora de ordem. **Três ACKs duplicados** disparam a **retransmissão rápida** (*fast retransmit*).
- **SACK (RFC 2018):** informa blocos recebidos fora de ordem, reduzindo retransmissões desnecessárias.
- **RTO (Retransmission Timeout):** tempo de espera antes de retransmitir; calculado a partir do RTT (RFC 6298): `RTO = SRTT + 4 × RTTVAR`, com mínimo de 1 s no padrão (o Linux usa 200 ms).
- **Janela efetiva:** `min(rwnd, cwnd)`. A *rwnd* vem do receptor (fluxo); a *cwnd* vem do controle de congestionamento.
- **Window scaling (RFC 7323):** multiplica a janela de 16 bits por 2^N (N até 14), permitindo até ~1 GiB.

## Como funciona
```mermaid
sequenceDiagram
    participant A as Remetente
    participant B as Receptor
    A->>B: seq=1001 (1000 B)
    A->>B: seq=2001 (1000 B) perdido
    A->>B: seq=3001 (1000 B)
    B-->>A: ACK 2001 (recebeu o primeiro)
    B-->>A: ACK 2001 duplicado
    A->>B: Retransmite seq=2001
    B-->>A: ACK 4001 (cumulativo)
```

A janela "desliza" à medida que os ACKs chegam: bytes confirmados saem da janela e novos bytes entram. Se o receptor tem pouco buffer, anuncia janela pequena; com **janela zero**, o remetente pausa e usa um temporizador de sondagem (*persist timer*).

| Mecanismo | Detecta perda por | Reação |
|---|---|---|
| Timeout (RTO) | Ausência de ACK | Retransmite e reduz a cwnd drasticamente |
| 3 ACKs duplicados | Segmentos posteriores chegando | Retransmissão rápida |
| SACK | Lacunas explícitas | Retransmite só o que falta |

## Exemplo prático
> [!example] ACK cumulativo
> Cliente envia três segmentos de 1.000 bytes com seq 1001, 2001 e 3001. O segmento 2001 se perde. O servidor confirma `ack=2001` (primeiro) e, ao receber 3001, repete `ack=2001`. Após três duplicatas, o remetente retransmite 2001; o servidor já tem 3001 guardado e responde `ack=4001`.
>
> **Limite de janela e RTT:** sem window scaling, a janela máxima é 65.535 bytes. Com RTT de 50 ms, o throughput máximo é janela / RTT = 65.535 × 8 / 0,05 ≈ **10,5 Mbps**, qualquer que seja a banda do link.
>
> **Janela necessária:** para encher um link de 100 Mbps com RTT de 50 ms, BDP = 100.000.000 × 0,05 / 8 = **625.000 bytes**; é preciso window scaling.

```bash
sysctl net.ipv4.tcp_window_scaling net.ipv4.tcp_sack
ss -ti dst 203.0.113.10        # mostra rtt, cwnd, retrans
```

## Boas práticas
- Mantenha window scaling e SACK habilitados.
- Dimensione buffers de socket para o BDP em enlaces longos (WAN, satélite).
- Analise `tcp.analysis.retransmission` e `tcp.analysis.zero_window` no Wireshark.

## Erros comuns
> [!warning] Cuidado
> - Culpar a "banda" quando o limite é janela/RTT.
> - Confundir *rwnd* (receptor) com *cwnd* (congestionamento).
> - Achar que ACK confirma que a aplicação processou os dados: confirma apenas o recebimento pelo TCP.

## Referências para aprofundar
- RFC 9293, RFC 6298 (RTO), RFC 2018 (SACK), RFC 7323 (window scale).
- Kurose & Ross, seções 3.5.2 a 3.5.5.

## Veja também
[[TCP cabecalho]] · [[TCP handshake e encerramento de conexao]] · [[TCP controle de congestionamento]] · [[Desempenho de redes]] · [[_MOC - Camada de Transporte]]

