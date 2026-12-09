---
titulo: "UDP"
aliases:
  - "UDP"
  - "User Datagram Protocol"
  - "Datagrama UDP"
tags:
  - "redesdecomputadores"
  - "transporte"
tipo: "protocolo"
nivel: "iniciante"
criado: "2026-11-19"
relacionados:
  - "[[Portas e sockets]]"
  - "[[TCP cabecalho]]"
  - "[[TCP vs UDP]]"
  - "[[_MOC - Camada de Transporte]]"
---

# UDP

## Resumo
O **UDP** (*User Datagram Protocol*, RFC 768) é o protocolo de transporte **mínimo**: sem conexão, sem retransmissão, sem controle de fluxo ou de congestionamento e sem garantia de ordem. Acrescenta ao IP apenas **portas** e um **checksum**. É ideal quando a baixa latência importa mais que a confiabilidade ou quando a própria aplicação implementa o que precisa.

## Conceitos-chave
- **Sem conexão:** cada datagrama é independente; não há handshake.
- **Cabeçalho de 8 bytes**, o menor possível.
- **Melhor esforço:** pode perder, duplicar ou reordenar datagramas.
- **Preserva limites de mensagem:** um `send` corresponde a um datagrama (diferente do fluxo de bytes do TCP).
- **Checksum:** opcional em IPv4, **obrigatório** em IPv6; cobre cabeçalho, dados e um pseudo-cabeçalho com IPs.
- **Usos:** DNS, DHCP, NTP, SNMP, VoIP/RTP, streaming ao vivo, jogos, TFTP e **QUIC**.

## Como funciona
| Campo | Tamanho | Função |
|---|---|---|
| Porta de origem | 16 bits | Porta do remetente (opcional, pode ser 0) |
| Porta de destino | 16 bits | Porta do serviço |
| Length | 16 bits | Cabeçalho + dados (mín. 8) |
| Checksum | 16 bits | Detecção de erros |
| Dados | variável | Mensagem da aplicação |

O tamanho máximo de dados em IPv4 é 65.535 − 20 (IP) − 8 (UDP) = **65.507 bytes**, mas, na prática, mensagens acima do MTU (cerca de 1.472 bytes de dados em Ethernet) provocam **fragmentação IP**; por isso, as aplicações usam datagramas pequenos. O UDP não reduz a taxa em congestionamento: aplicações de grande volume devem implementar controle próprio, ou prejudicam outros fluxos.

```mermaid
sequenceDiagram
    participant C as Cliente
    participant S as Servidor (UDP 53)
    C->>S: Datagrama (consulta DNS)
    S-->>C: Datagrama (resposta)
    Note over C,S: Sem handshake e sem estado de conexão
```

## Exemplo prático
```python
# servidor UDP simples (porta 9999)
import socket
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.bind(("0.0.0.0", 9999))
while True:
    dados, origem = s.recvfrom(2048)
    s.sendto(b"eco: " + dados, origem)
```
```bash
echo "ola" | nc -u 127.0.0.1 9999      # cliente
```
> [!example] Eficiência
> Uma consulta DNS cabe em um datagrama: cabeçalho UDP 8 B + mensagem DNS ~40 B. Com TCP, seriam necessários o handshake (3 segmentos) e o encerramento (4) em volta de 2 mensagens, ou seja, 9 pacotes contra 2 no UDP.

## Boas práticas
- Mantenha datagramas abaixo do MTU do caminho (≈ 1.200 bytes em QUIC por segurança).
- Implemente timeout, retransmissão e limite de taxa na aplicação se precisar de confiabilidade.
- Proteja serviços UDP expostos contra abuso de amplificação (limite de resposta e filtragem).

## Erros comuns
> [!warning] Cuidado
> - Assumir que o UDP "é mais rápido" em qualquer cenário: ele elimina o overhead, mas não cria banda.
> - Ignorar perda e ordem em protocolos construídos sobre UDP.
> - Deixar serviços como DNS recursivo abertos ao público (usados em ataques de amplificação).

## Referências para aprofundar
- RFC 768, RFC 8085 (diretrizes de uso do UDP).
- Kurose & Ross, seção 3.3.

## Veja também
[[Portas e sockets]] · [[TCP cabecalho]] · [[TCP vs UDP]] · [[QUIC]] · [[_MOC - Camada de Transporte]]

