---
titulo: "E-mail: SMTP, IMAP e POP3"
aliases:
  - "SMTP"
  - "IMAP"
  - "POP3"
  - "E-mail"
  - "MX"
  - "SPF"
  - "DKIM"
  - "DMARC"
tags:
  - "redesdecomputadores"
  - "aplicacao"
tipo: "protocolo"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[DNS hierarquia e registros]]"
  - "[[TCP cabecalho]]"
  - "[[HTTPS]]"
  - "[[_MOC - Camada de Aplicacao e Servicos]]"
---

# E-mail: SMTP, IMAP e POP3

## Resumo
O e-mail combina vários protocolos. O **SMTP** (*Simple Mail Transfer Protocol*, RFC 5321) **envia** mensagens (do cliente ao servidor e entre servidores). O **IMAP** (RFC 3501 / 9051) e o **POP3** (RFC 1939) permitem ao usuário **ler** as mensagens guardadas no servidor. O DNS (registro **MX**) indica qual servidor recebe e-mail de cada domínio.

## Conceitos-chave
- **MUA (cliente de e-mail), MSA (submissão), MTA (transferência), MDA (entrega à caixa).**
- **SMTP:** porta **25** (entre servidores), **587** (submissão do cliente, com STARTTLS) e **465** (TLS implícito).
- **IMAP:** portas 143 (STARTTLS) e **993** (TLS). Mantém as mensagens no servidor e sincroniza vários dispositivos.
- **POP3:** portas 110 e **995** (TLS). Baixa as mensagens (em geral, removendo do servidor); simples, mas sem sincronização.
- **Formato da mensagem (RFC 5322):** cabeçalhos (`From`, `To`, `Subject`, `Date`) + corpo; anexos via MIME.
- **Autenticação do domínio:** **SPF** (quais IPs podem enviar), **DKIM** (assinatura digital) e **DMARC** (política sobre falhas de SPF/DKIM).

## Como funciona
```mermaid
sequenceDiagram
    participant U as Cliente Ana (MUA)
    participant S1 as Servidor SMTP de Ana
    participant D as DNS
    participant S2 as Servidor SMTP de Bruno
    participant B as Cliente Bruno (IMAP)
    U->>S1: SMTP 587: envia mensagem
    S1->>D: Consulta MX de exemplo.org
    D-->>S1: mail.exemplo.org
    S1->>S2: SMTP 25: entrega
    B->>S2: IMAP 993: lê a caixa
```

| Aspecto | POP3 | IMAP |
|---|---|---|
| Mensagens | Baixadas para o dispositivo | Permanecem no servidor |
| Vários dispositivos | Ruim | Bom |
| Pastas no servidor | Não | Sim |
| Uso de banda | Baixa após o download | Maior (sincronização) |

## Exemplo prático
Diálogo SMTP simplificado:

```text
S: 220 mail.exemplo.org ESMTP
C: EHLO cliente.exemplo.com
S: 250-mail.exemplo.org  250-STARTTLS  250 AUTH LOGIN
C: MAIL FROM:<ana@exemplo.com>
S: 250 OK
C: RCPT TO:<bruno@exemplo.org>
S: 250 OK
C: DATA
S: 354 Termine com <CRLF>.<CRLF>
C: Subject: Teste
C:
C: Olá, Bruno.
C: .
S: 250 Mensagem aceita
C: QUIT
```
```bash
dig exemplo.org MX +short
dig exemplo.org TXT +short          # procure v=spf1
openssl s_client -starttls smtp -connect mail.exemplo.org:587
```
> [!example] SPF
> `v=spf1 ip4:203.0.113.20 include:_spf.provedor.com -all` autoriza o IP 203.0.113.20 e os servidores do provedor; o `-all` instrui a rejeitar o restante.

## Boas práticas
- Exija **TLS** e autenticação na porta 587; bloqueie relay aberto.
- Publique SPF, DKIM e DMARC (começando com `p=none` e evoluindo para `quarantine` e `reject`).
- Configure DNS reverso (PTR) coerente com o nome do servidor de saída.
- Muitos provedores bloqueiam a saída na porta 25 de redes residenciais; use submissão (587).

## Erros comuns
> [!warning] Cuidado
> - **Open relay:** servidor que envia e-mail para qualquer um, fácil de abusar para spam.
> - Falta de PTR ou SPF: mensagens vão para spam.
> - Confundir porta 25 (servidor a servidor) com 587 (cliente a servidor).
> - Achar que e-mail é criptografado ponta a ponta: o TLS protege apenas cada salto.

## Referências para aprofundar
- RFC 5321, 5322, 3501, 9051, 1939, 7208 (SPF), 6376 (DKIM), 7489 (DMARC).
- M3AAWG (boas práticas).

## Veja também
[[DNS hierarquia e registros]] · [[TCP cabecalho]] · [[HTTPS]] · [[Portas e sockets]] · [[_MOC - Camada de Aplicacao e Servicos]]

