---
titulo: "Exemplo: requisição web atravessando as camadas"
aliases:
  - "Requisição web"
  - "Do clique à página"
  - "Fluxo de uma requisição HTTP"
tags:
  - "redesdecomputadores"
  - "modelos-de-referencia"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[Encapsulamento e desencapsulamento passo a passo]]"
  - "[[Modelo OSI]]"
  - "[[Modelo TCP-IP]]"
  - "[[_MOC - Modelos de Referencia]]"
---

# Exemplo: requisição web atravessando as camadas

## Resumo
O que acontece quando você digita `https://www.exemplo.com` e pressiona Enter? Esta nota percorre a sequência completa, de DNS a HTTP, indicando **qual camada** age em cada etapa e **quais pacotes** aparecem em uma captura. É o melhor exercício integrador do bloco de modelos.

## Conceitos-chave
- **Resolução de nome (DNS):** converte `www.exemplo.com` em um endereço IP, normalmente por UDP, porta 53.
- **ARP:** descobre o MAC do gateway (ou do destino local) a partir do IP.
- **Three-way handshake:** SYN, SYN+ACK, ACK para abrir a conexão TCP.
- **TLS handshake:** negociação de criptografia antes de enviar HTTP (porta 443).
- **HTTP:** requisição `GET` e resposta com código de status e conteúdo.
- **Porta efêmera:** porta de origem alta (49152 a 65535) escolhida pelo cliente.

## Como funciona
```mermaid
sequenceDiagram
    participant C as Cliente 192.168.1.10
    participant G as Gateway / DNS 192.168.1.1
    participant S as Servidor 203.0.113.10
    C->>G: ARP: quem tem 192.168.1.1?
    G-->>C: ARP: eu, MAC R1
    C->>G: DNS (UDP 53): www.exemplo.com?
    G-->>C: DNS: 203.0.113.10
    C->>S: TCP SYN (porta 443)
    S-->>C: TCP SYN+ACK
    C->>S: TCP ACK
    C->>S: TLS ClientHello
    S-->>C: TLS ServerHello + certificado
    C->>S: HTTP GET / (criptografado)
    S-->>C: HTTP 200 OK + HTML
    C->>S: TCP FIN / encerramento
```

| Etapa | Camada principal | Protocolo | Observação em captura |
|---|---|---|---|
| 1 | Enlace | ARP | Broadcast `ff:ff:ff:ff:ff:ff` |
| 2 | Aplicação / Transporte | DNS sobre UDP | Consulta tipo A ou AAAA |
| 3 | Transporte | TCP | Flags SYN, SYN-ACK, ACK |
| 4 | Aplicação | TLS | ClientHello com SNI |
| 5 | Aplicação | HTTP | Dados cifrados em HTTPS |
| 6 | Transporte | TCP | FIN/ACK ou RST |

Em cada pacote, o quadro Ethernet leva o MAC do **gateway** como destino (o servidor está em outra rede), o IP leva `203.0.113.10` (endereço de documentação da RFC 5737) e o TCP leva a porta 443. Se o navegador usar HTTP/3, o transporte passa a ser UDP (QUIC) na porta 443.

## Exemplo prático
> [!example] Reproduza no Wireshark
> Execute `ipconfig /flushdns` (Windows) ou `resolvectl flush-caches` (Linux), inicie a captura e acesse um site. Use o filtro `dns || arp || tcp.flags.syn==1 || tls.handshake` e identifique cada etapa da tabela acima. Em um lab de [[Encapsulamento e desencapsulamento passo a passo]] você também confirma a troca de MAC a cada salto.

## Boas práticas
- Se a página falha, descubra **em qual etapa** parou: nome não resolve (DNS)? Conexão não abre (TCP)? Certificado inválido (TLS)? HTTP retorna 5xx?
- Registre o tempo de cada etapa; o navegador (aba *Rede*) mostra DNS, conexão, TLS e espera.

## Erros comuns
> [!warning] Cuidado
> - Assumir que "internet fora" significa falta de IP: muitas vezes é apenas DNS quebrado.
> - Ignorar o cache: DNS e ARP têm cache, então nem sempre aparecem na captura.
> - Esquecer que o handshake TLS soma ao menos uma ida e volta antes do primeiro dado HTTP (no TLS 1.3, uma).

## Referências para aprofundar
- RFC 1034 e 1035 (DNS), RFC 9293 (TCP), RFC 8446 (TLS 1.3), RFC 9110 (HTTP).
- Kurose & Ross, seção 1.5 e cap. 2.

## Veja também
[[Encapsulamento e desencapsulamento passo a passo]] · [[Modelo OSI]] · [[Modelo TCP-IP]] · [[_MOC - Modelos de Referencia]]

