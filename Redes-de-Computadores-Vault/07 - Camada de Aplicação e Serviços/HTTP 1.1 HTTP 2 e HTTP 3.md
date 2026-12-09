---
titulo: "HTTP/1.1, HTTP/2 e HTTP/3"
aliases:
  - "HTTP"
  - "HTTP/1.1"
  - "HTTP/2"
  - "HTTP/3"
  - "Web"
tags:
  - "redesdecomputadores"
  - "aplicacao"
tipo: "protocolo"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[HTTPS]]"
  - "[[TCP cabecalho]]"
  - "[[QUIC]]"
  - "[[_MOC - Camada de Aplicacao e Servicos]]"
---

# HTTP/1.1, HTTP/2 e HTTP/3

## Resumo
O **HTTP** (*HyperText Transfer Protocol*) é o protocolo de aplicação da Web: um **cliente** (navegador, app, `curl`) envia **requisições** a um **servidor**, que devolve **respostas**. É um protocolo **sem estado** (cada requisição é independente; sessões usam cookies ou tokens). A semântica comum está na RFC 9110; o que mudou entre as versões é a **forma de transportar** as mensagens.

## Conceitos-chave
- **Requisição:** método + caminho + versão + cabeçalhos + corpo. **Métodos:** GET (ler), POST (criar/enviar), PUT (substituir), PATCH (alterar parcialmente), DELETE (remover), HEAD, OPTIONS.
- **Resposta:** código de status + cabeçalhos + corpo. **Status:** 1xx informativo, 2xx sucesso (200 OK, 201, 204), 3xx redirecionamento (301, 302, 304), 4xx erro do cliente (400, 401, 403, 404, 429), 5xx erro do servidor (500, 502, 503, 504).
- **Cabeçalhos:** `Host`, `User-Agent`, `Accept`, `Content-Type`, `Cache-Control`, `Set-Cookie`, `Authorization`.
- **Idempotência:** GET, PUT e DELETE podem ser repetidos sem efeito extra.
- **Portas:** 80 (HTTP) e 443 (HTTPS).

## Como funciona
| Característica | HTTP/1.1 (RFC 9112) | HTTP/2 (RFC 9113) | HTTP/3 (RFC 9114) |
|---|---|---|---|
| Formato | Texto | Binário (quadros) | Binário (quadros) |
| Transporte | TCP | TCP (com TLS na prática) | **QUIC sobre UDP** |
| Multiplexação | Não (várias conexões) | **Sim**, streams em uma conexão | Sim, streams independentes |
| Compressão de cabeçalhos | Não | HPACK | QPACK |
| Head-of-line blocking | Na aplicação | No TCP | Eliminado |
| Conexão persistente | Keep-alive | Sempre | Sempre |

No HTTP/1.1, para carregar muitos recursos o navegador abre ~6 conexões TCP por domínio, e cada conexão atende uma requisição por vez. O HTTP/2 multiplexa dezenas de requisições em **uma** conexão TCP, mas uma perda de pacote bloqueia **todos** os streams (HOL blocking do TCP). O HTTP/3 resolve isso ao usar o [[QUIC]].

```mermaid
sequenceDiagram
    participant B as Navegador
    participant S as Servidor
    B->>S: GET /index.html HTTP/1.1, Host, Accept
    S-->>B: 200 OK, Content-Type text/html, corpo
    B->>S: GET /estilo.css (mesma conexão, keep-alive)
    S-->>B: 200 OK
```

## Exemplo prático
```text
GET /api/usuarios/42 HTTP/1.1
Host: api.exemplo.com
Accept: application/json
Authorization: Bearer <token>

HTTP/1.1 200 OK
Content-Type: application/json
Cache-Control: max-age=60
Content-Length: 41

{"id":42,"nome":"Ana","perfil":"admin"}
```
```bash
curl -v https://exemplo.com                     # mostra cabeçalhos
curl -I --http2 https://exemplo.com             # força HTTP/2
curl -s -o /dev/null -w "%{http_code} %{time_total}\n" https://exemplo.com
```
> [!example] Custo de conexões
> Página com 30 recursos em um domínio, RTT de 50 ms. HTTP/1.1 com 6 conexões: ~5 "rodadas" de requisições, cerca de 5 × 50 = 250 ms só em esperas, além dos handshakes. HTTP/2: todos os pedidos saem juntos em uma conexão (≈ 1 RTT de espera).

## Boas práticas
- Habilite HTTP/2 e HTTP/3 no servidor e CDN, mantendo fallback.
- Use cache (`Cache-Control`, `ETag`) e compressão (gzip, brotli).
- Retorne códigos de status corretos e use `429` com `Retry-After` para limitar taxa.

## Erros comuns
> [!warning] Cuidado
> - Usar GET para operações que alteram estado.
> - Esquecer o cabeçalho `Host` em HTTP/1.1 (obrigatório).
> - Achar que HTTP/2 elimina todos os gargalos: o TCP ainda limita; daí o HTTP/3.
> - Confundir 401 (não autenticado) com 403 (autenticado, mas sem permissão).

## Referências para aprofundar
- RFC 9110, 9111 (cache), 9112, 9113, 9114.
- MDN Web Docs, seção *HTTP*.

## Veja também
[[HTTPS]] · [[TCP cabecalho]] · [[QUIC]] · [[CDN]] · [[_MOC - Camada de Aplicacao e Servicos]]

