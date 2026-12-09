---
titulo: "HTTPS"
aliases:
  - "HTTPS"
  - "HTTP sobre TLS"
  - "TLS na web"
  - "HSTS"
tags:
  - "redesdecomputadores"
  - "aplicacao"
tipo: "protocolo"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[HTTP 1.1 HTTP 2 e HTTP 3]]"
  - "[[TCP cabecalho]]"
  - "[[Portas e sockets]]"
  - "[[_MOC - Camada de Aplicacao e Servicos]]"
---

# HTTPS

## Resumo
O **HTTPS** é o HTTP transportado sobre **TLS** (*Transport Layer Security*), geralmente na **porta 443**. O TLS acrescenta três garantias: **confidencialidade** (criptografia), **integridade** (detecção de alteração) e **autenticação do servidor** (certificado digital). Hoje a maior parte da Web usa HTTPS; navegadores marcam HTTP puro como "não seguro".

## Conceitos-chave
- **Certificado X.509:** liga um nome de domínio a uma chave pública, assinado por uma **autoridade certificadora (CA)** confiável (ver pasta de segurança para PKI).
- **Cadeia de confiança:** certificado do site → CA intermediária → CA raiz presente no navegador/SO.
- **Versões do TLS:** 1.2 (ainda comum) e **1.3** (RFC 8446; mais rápido e seguro). SSL e TLS 1.0/1.1 estão obsoletos.
- **SNI (Server Name Indication):** o cliente informa o nome desejado no ClientHello, permitindo vários sites no mesmo IP.
- **ALPN:** negocia o protocolo de aplicação (`h2`, `http/1.1`, `h3`).
- **HSTS:** cabeçalho `Strict-Transport-Security` que obriga o navegador a usar sempre HTTPS.
- **Let's Encrypt:** CA gratuita e automatizada (protocolo ACME).

## Como funciona
Handshake simplificado do TLS 1.3 sobre TCP:

```mermaid
sequenceDiagram
    participant C as Navegador
    participant S as Servidor
    C->>S: TCP SYN / SYN+ACK / ACK
    C->>S: ClientHello (versões, cifras, SNI, ALPN, chave efêmera)
    S-->>C: ServerHello + certificado + prova de posse da chave + Finished
    C->>S: Finished (chaves de sessão acordadas)
    C->>S: HTTP cifrado (GET / )
    S-->>C: HTTP cifrado (200 OK)
```

O cliente valida: (1) a assinatura da cadeia; (2) o prazo de validade; (3) se o nome do site consta no certificado (SAN); (4) a revogação (OCSP). Depois, usa **criptografia simétrica** (AES-GCM ou ChaCha20) com chaves derivadas de uma troca **efêmera** (ECDHE), o que dá **sigilo futuro** (*forward secrecy*): comprometer a chave do servidor depois não revela sessões antigas.

| Aspecto | HTTP | HTTPS |
|---|---|---|
| Porta | 80 | 443 |
| Criptografia | Não | Sim (TLS) |
| Autenticação do servidor | Não | Sim (certificado) |
| Handshake adicional | Nenhum | 1 RTT (TLS 1.3) |
| Risco de interceptação e adulteração | Alto | Baixo |

## Exemplo prático
```bash
curl -vI https://exemplo.com 2>&1 | grep -E "TLS|subject|issuer|expire"
openssl s_client -connect exemplo.com:443 -servername exemplo.com </dev/null | openssl x509 -noout -dates -subject -issuer
```
```nginx
server {
    listen 443 ssl http2;
    server_name exemplo.com;
    ssl_certificate     /etc/ssl/exemplo.fullchain.pem;
    ssl_certificate_key /etc/ssl/exemplo.key;
    ssl_protocols       TLSv1.2 TLSv1.3;
    add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
}
```
> [!example] Cadeado verde não é tudo
> O certificado garante que você está falando com o dono do **domínio**, não que o site seja confiável (um site de golpe também pode ter HTTPS válido).

## Boas práticas
- Automatize emissão e renovação de certificados (ACME) e monitore a validade.
- Use TLS 1.2+ com cifras modernas; desative protocolos antigos.
- Envie a **cadeia completa** (fullchain) e habilite HSTS.
- Redirecione HTTP para HTTPS com 301.

## Erros comuns
> [!warning] Cuidado
> - Certificado expirado ou nome divergente (erro `NET::ERR_CERT_*`).
> - Faltar o certificado intermediário (funciona em alguns clientes e falha em outros).
> - **Conteúdo misto:** página HTTPS carregando recursos por HTTP.
> - Desativar a validação de certificados em código "só para testar" e esquecer.

## Referências para aprofundar
- RFC 8446 (TLS 1.3), RFC 6797 (HSTS), RFC 8555 (ACME).
- Mozilla SSL Configuration Generator.

## Veja também
[[HTTP 1.1 HTTP 2 e HTTP 3]] · [[TCP cabecalho]] · [[Portas e sockets]] · [[Requisicao web atravessando as camadas]] · [[_MOC - Camada de Aplicacao e Servicos]]

