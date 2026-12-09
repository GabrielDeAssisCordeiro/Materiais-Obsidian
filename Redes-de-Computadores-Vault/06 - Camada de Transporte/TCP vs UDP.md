---
titulo: "Comparação entre TCP e UDP"
aliases:
  - "TCP vs UDP"
  - "Diferenças entre TCP e UDP"
tags:
  - "redesdecomputadores"
  - "transporte"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-19"
relacionados:
  - "[[TCP cabecalho]]"
  - "[[UDP]]"
  - "[[QUIC]]"
  - "[[_MOC - Camada de Transporte]]"
---

# Comparação entre TCP e UDP

## Resumo
TCP e UDP são os dois protocolos de transporte clássicos da Internet. O **TCP** entrega um fluxo de bytes confiável e ordenado, ao custo de handshake, estado e controle de congestionamento. O **UDP** entrega datagramas independentes com mínimo overhead, deixando a confiabilidade (se necessária) para a aplicação. A escolha depende do que a aplicação precisa.

## Conceitos-chave
- **Confiabilidade:** TCP garante; UDP não.
- **Orientação a conexão:** TCP sim; UDP não.
- **Unidade de dados:** TCP = fluxo de bytes; UDP = datagramas com limites preservados.
- **Overhead:** cabeçalho de 20 bytes (TCP) vs. 8 (UDP).
- **Controle de fluxo e de congestionamento:** presentes no TCP; ausentes no UDP.
- **Broadcast e multicast:** só o UDP os suporta.

## Como funciona
| Característica | TCP | UDP |
|---|---|---|
| Conexão | Sim (handshake) | Não |
| Confiabilidade | Retransmissão e ACKs | Nenhuma |
| Ordem de entrega | Garantida | Não garantida |
| Controle de fluxo | Sim (janela) | Não |
| Controle de congestionamento | Sim | Não |
| Cabeçalho | 20 a 60 bytes | 8 bytes |
| Latência inicial | 1 RTT (handshake) | 0 |
| Multicast/broadcast | Não | Sim |
| Exemplos | HTTP/1.1 e 2, SSH, SMTP, FTP, BGP | DNS, DHCP, NTP, VoIP, jogos, QUIC |

```mermaid
flowchart TD
  A{A aplicação precisa de entrega completa e ordenada?} -- Sim --> B{Latência mínima é crítica?}
  A -- Não --> U[UDP]
  B -- Não --> T[TCP]
  B -- Sim --> Q[QUIC ou UDP com confiabilidade própria]
```

Regra prática: **dados que não podem se perder** (páginas, arquivos, e-mails, transações) → TCP. **Dados sensíveis ao tempo e tolerantes a perda** (voz, vídeo ao vivo, jogos, telemetria) → UDP. Protocolos modernos como QUIC constroem confiabilidade **sobre o UDP** para obter vantagens dos dois mundos.

## Exemplo prático
> [!example] Custo de um fluxo curto
> Uma consulta DNS (pergunta e resposta, ~60 bytes) com UDP usa 2 pacotes. Com TCP, usaria 3 (handshake) + 2 (dados) + 4 (encerramento) = 9 pacotes, além de estado no servidor.
>
> **Chamada de voz:** com UDP/RTP, um pacote perdido gera um pequeno ruído; com TCP, a retransmissão pararia o áudio por alguns RTTs, o que é pior para o ouvinte.

## Boas práticas
- Use TCP por padrão, a menos que haja razão forte para UDP.
- Para UDP, implemente limitação de taxa e tolerância a perda.
- Filtre ambos os protocolos em firewalls conscientemente (por exemplo, DNS usa os dois).

## Erros comuns
> [!warning] Cuidado
> - Dizer que "UDP é inseguro e TCP é seguro": nenhum dos dois cifra dados; segurança vem de TLS, DTLS ou IPsec.
> - Esquecer que UDP pode ser mais vulnerável a abuso por falsificação de origem.
> - Achar que TCP é lento por natureza; o desempenho depende de RTT, perda e janela.

> [!question] Para refletir
> Por que um jogo online usa UDP mesmo precisando de alguns dados confiáveis (como a compra de um item)?

## Referências para aprofundar
- RFC 9293, RFC 768, RFC 8085.
- Kurose & Ross, cap. 3.

## Veja também
[[TCP cabecalho]] · [[UDP]] · [[QUIC]] · [[Portas e sockets]] · [[_MOC - Camada de Transporte]]

