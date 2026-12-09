---
titulo: "ICMP"
aliases:
  - "ICMP"
  - "ICMPv6"
  - "ping"
  - "traceroute"
  - "Internet Control Message Protocol"
tags:
  - "redesdecomputadores"
  - "ip"
tipo: "protocolo"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[IPv4 cabecalho]]"
  - "[[Fragmentacao e MTU]]"
  - "[[IPv6 formato e tipos de endereco]]"
  - "[[_MOC - Camada de Rede e Enderecamento]]"
---

# ICMP

## Resumo
O **ICMP** (*Internet Control Message Protocol*, RFC 792) é o protocolo de **diagnóstico e relato de erros** da camada de rede. Não transporta dados de aplicação: serve para informar que um destino é inalcançável, que o TTL expirou ou para testar a conectividade (`ping`). Viaja dentro de datagramas IP com **número de protocolo 1** (ICMPv6 usa 58).

## Conceitos-chave
- **Echo Request / Echo Reply (tipos 8 e 0):** base do `ping`.
- **Destination Unreachable (tipo 3):** códigos 0 (rede), 1 (host), 3 (porta) e **4 (fragmentação necessária com DF)**.
- **Time Exceeded (tipo 11):** TTL chegou a 0; base do `traceroute`.
- **Redirect (tipo 5):** o router informa um caminho melhor.
- **Parameter Problem (tipo 12).**
- **ICMPv6:** mais importante: inclui NDP (tipos 133 a 137) e **Packet Too Big** (tipo 2).

## Como funciona
Cabeçalho ICMP: **Type** (8 bits), **Code** (8), **Checksum** (16), seguidos de 4 bytes variáveis e dos dados (normalmente o cabeçalho IP e 8 bytes do pacote original que causou o erro).

```mermaid
sequenceDiagram
    participant H as Host
    participant R1 as Router 1
    participant R2 as Router 2
    participant D as Destino
    H->>R1: IP TTL=1
    R1-->>H: ICMP Time Exceeded (R1 revelado)
    H->>R2: IP TTL=2
    R2-->>H: ICMP Time Exceeded (R2 revelado)
    H->>D: IP TTL=3
    D-->>H: Resposta (destino alcançado)
```

O **traceroute** envia pacotes com TTL 1, 2, 3... e usa as mensagens *Time Exceeded* para descobrir cada salto. O **ping** mede RTT e perda. O **Path MTU Discovery** depende da mensagem *Fragmentation Needed* (ver [[Fragmentacao e MTU]]).

| Tipo | Código | Significado |
|---|---|---|
| 0 | 0 | Echo Reply |
| 3 | 0 / 1 / 3 / 4 | Rede, host, porta inalcançável / frag. necessária |
| 5 | 0 | Redirect |
| 8 | 0 | Echo Request |
| 11 | 0 | TTL excedido |

## Exemplo prático
```bash
$ ping -c 3 8.8.8.8
64 bytes from 8.8.8.8: icmp_seq=1 ttl=117 time=12.4 ms
64 bytes from 8.8.8.8: icmp_seq=2 ttl=117 time=12.1 ms
64 bytes from 8.8.8.8: icmp_seq=3 ttl=117 time=12.6 ms
--- 8.8.8.8 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss
```
> [!example] Interpretação
> **TTL 117** sugere origem com 128 inicial e 11 saltos. **Time ≈ 12 ms** é o RTT. Se aparecer `Destination Host Unreachable` vindo do gateway local, o problema está na rede interna; se vier de um router remoto, está no caminho.

## Boas práticas
- Permita os ICMP essenciais no firewall (echo, destination unreachable, time exceeded, packet too big). Rate-limit para mitigar abuso.
- Use `ping` e `traceroute` como primeira ferramenta em troubleshooting.
- Em IPv6, nunca bloqueie ICMPv6 indiscriminadamente.

## Erros comuns
> [!warning] Cuidado
> - "Sem resposta ao ping" não significa "host fora do ar": o ICMP pode estar filtrado.
> - Bloquear todo ICMP quebra o PMTUD e gera conexões que "travam" com dados grandes.
> - Interpretar `* * *` no traceroute como falha: muitos routers simplesmente não respondem.

## Referências para aprofundar
- RFC 792 (ICMP), RFC 4443 (ICMPv6), RFC 1191 (PMTUD).
- Ferramentas `ping`, `mtr`, `traceroute`.

## Veja também
[[IPv4 cabecalho]] · [[Fragmentacao e MTU]] · [[IPv6 formato e tipos de endereco]] · [[_MOC - Camada de Rede e Enderecamento]]

