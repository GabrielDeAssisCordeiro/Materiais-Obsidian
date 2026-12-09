---
titulo: "QUIC"
aliases:
  - "QUIC"
  - "HTTP/3"
  - "Transporte sobre UDP"
tags:
  - "redesdecomputadores"
  - "transporte"
tipo: "protocolo"
nivel: "avancado"
criado: "2026-11-19"
relacionados:
  - "[[UDP]]"
  - "[[TCP vs UDP]]"
  - "[[TCP cabecalho]]"
  - "[[_MOC - Camada de Transporte]]"
---

# QUIC

## Resumo
O **QUIC** (RFC 9000) é um protocolo de transporte moderno, **construído sobre UDP** (normalmente porta **443**), que incorpora **criptografia TLS 1.3** (RFC 9001), **múltiplos fluxos independentes** e **migração de conexão**. É a base do **HTTP/3** (RFC 9114). Nasceu no Google, foi padronizado pelo IETF em 2021 e hoje responde por grande parcela do tráfego web.

## Conceitos-chave
- **Roda em espaço de usuário sobre UDP:** evolui mais rápido que o TCP no kernel e atravessa a maioria dos NATs.
- **Handshake combinado:** transporte e TLS 1.3 em **1 RTT** (0-RTT em retomada de sessão), contra 2 RTTs de TCP + TLS 1.3.
- **Streams independentes:** a perda de um pacote afeta só o stream correspondente, eliminando o *head-of-line blocking* de transporte do HTTP/2 sobre TCP.
- **Connection ID:** a conexão sobrevive a mudança de IP ou rede (Wi-Fi → 4G).
- **Criptografia quase total:** o cabeçalho e a carga são cifrados; ferramentas de rede enxergam pouco.
- **Controle de congestionamento próprio** (RFC 9002), similar ao do TCP (NewReno, CUBIC, BBR).

## Como funciona
```mermaid
sequenceDiagram
    participant C as Cliente
    participant S as Servidor
    Note over C,S: TCP + TLS 1.3: 2 RTTs até o primeiro byte HTTP
    Note over C,S: QUIC: 1 RTT (0-RTT em retomada)
    C->>S: Initial (ClientHello, UDP 443)
    S-->>C: Initial + Handshake (ServerHello, certificado)
    C->>S: Handshake concluído + 1o pedido HTTP/3
    S-->>C: Resposta em stream independente
```

| Aspecto | HTTP/2 sobre TCP + TLS | HTTP/3 sobre QUIC |
|---|---|---|
| Transporte | TCP (porta 443) | UDP (porta 443) |
| Handshake até dados | 2 RTTs (TLS 1.3) | 1 RTT (0-RTT retomado) |
| Head-of-line blocking | Sim (no TCP) | Não (por stream) |
| Migração de rede | Reabre conexão | Mantém (Connection ID) |
| Criptografia | TLS sobre TCP | Integrada ao protocolo |
| Implementação | Kernel | Biblioteca (espaço de usuário) |

## Exemplo prático
> [!example] Ganho de latência
> RTT de 80 ms. Com TCP + TLS 1.3, a primeira requisição HTTP só sai após 2 RTTs = **160 ms**. Com QUIC (1 RTT), sai após **80 ms**; em retomada 0-RTT, o pedido já vai junto com o primeiro pacote (≈ **0 ms** de espera de handshake).

```bash
curl -I --http3 https://exemplo.com        # exige curl com suporte a HTTP/3
# Wireshark: filtro  quic   (e udp.port == 443)
```
O servidor anuncia o suporte pelo cabeçalho `Alt-Svc: h3=":443"` e o navegador migra na conexão seguinte.

## Boas práticas
- Libere **UDP 443** nos firewalls (além do TCP 443); mantenha *fallback* para TCP.
- Monitore o uso do QUIC com logs do servidor e do CDN.
- Considere o impacto em inspeção de tráfego: políticas que bloqueiam UDP 443 forçam o retorno ao TCP.

## Erros comuns
> [!warning] Cuidado
> - Bloquear UDP 443 sem perceber e "perder" o HTTP/3 (o navegador cai para HTTP/2).
> - Assumir que o QUIC é só "TCP sobre UDP": mudanças arquiteturais são profundas.
> - Esquecer que cabeçalhos cifrados dificultam troubleshooting por captura de pacotes.

## Referências para aprofundar
- RFC 9000, 9001, 9002 (QUIC), RFC 9114 (HTTP/3), RFC 9204 (QPACK).
- Langley et al., *The QUIC Transport Protocol* (SIGCOMM 2017).

## Veja também
[[UDP]] · [[TCP vs UDP]] · [[TCP handshake e encerramento de conexao]] · [[TCP cabecalho]] · [[_MOC - Camada de Transporte]]

