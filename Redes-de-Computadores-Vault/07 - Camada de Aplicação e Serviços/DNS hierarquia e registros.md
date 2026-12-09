---
titulo: "DNS: hierarquia e registros"
aliases:
  - "DNS"
  - "Domain Name System"
  - "Registros DNS"
  - "Zona DNS"
tags:
  - "redesdecomputadores"
  - "dns"
tipo: "protocolo"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[DNS resolucao e cache]]"
  - "[[Portas e sockets]]"
  - "[[UDP]]"
  - "[[_MOC - Camada de Aplicacao e Servicos]]"
---

# DNS: hierarquia e registros

## Resumo
O **DNS** (*Domain Name System*, RFC 1034 e 1035) é a "lista telefônica" da Internet: traduz nomes legíveis (`www.exemplo.com.br`) em endereços IP e guarda outras informações (servidores de e-mail, texto de verificação). É um banco de dados **hierárquico e distribuído**, o que permite escalar para bilhões de nomes sem ponto único de falha. Usa **UDP e TCP porta 53**.

## Conceitos-chave
- **Hierarquia:** raiz (`.`) → domínios de topo (TLD: `.com`, `.org`, `.br`) → domínios de segundo nível (`exemplo.com.br`) → subdomínios (`www`).
- **FQDN:** nome completo, terminado em ponto implícito: `www.exemplo.com.br.`.
- **Zona:** parte do espaço de nomes administrada por um conjunto de servidores. **Servidor autoritativo** responde com autoridade sobre a zona; **resolvedor recursivo** busca respostas para os clientes.
- **Servidores raiz:** 13 identidades (A a M) replicadas em centenas de instâncias via anycast.
- **TTL:** tempo, em segundos, que a resposta pode ficar em cache.
- **No Brasil:** o `.br` é administrado pelo NIC.br; os registros são feitos pelo Registro.br.

## Como funciona
Tipos de registro (RR):

| Tipo | Função | Exemplo |
|---|---|---|
| A | Nome → IPv4 | `www  A  203.0.113.10` |
| AAAA | Nome → IPv6 | `www  AAAA  2001:db8::10` |
| CNAME | Apelido para outro nome | `blog  CNAME  www` |
| MX | Servidor de e-mail (com prioridade) | `@  MX 10 mail` |
| NS | Servidores autoritativos da zona | `@  NS  ns1` |
| PTR | IP → nome (zona reversa) | `10  PTR  www.exemplo.com.` |
| SOA | Início de autoridade: serial, timers | `@  SOA ns1 admin ...` |
| TXT | Texto livre (SPF, verificações) | `@  TXT "v=spf1 ..."` |
| SRV | Localiza serviços (porta e host) | `_sip._tcp SRV ...` |
| CAA | Quais CAs podem emitir certificados | `@  CAA 0 issue "letsencrypt.org"` |

Mensagem DNS: cabeçalho de 12 bytes (ID, flags, e contagens QDCOUNT, ANCOUNT, NSCOUNT, ARCOUNT de 16 bits cada) seguido das seções de pergunta, resposta, autoridade e adicional. Respostas maiores que 512 bytes (sem EDNS) ou truncadas migram para TCP. Variantes seguras: **DNS over TLS** (porta 853) e **DNS over HTTPS** (443), além do **DNSSEC** (assinaturas digitais que garantem a autenticidade das respostas).

```mermaid
graph TD
  R["Raiz ."] --> COM[".com"]
  R --> BR[".br"]
  BR --> COMBR[".com.br"]
  COMBR --> EX["exemplo.com.br"]
  EX --> WWW["www.exemplo.com.br"]
  EX --> MAILH["mail.exemplo.com.br"]
```

## Exemplo prático
```text
$ORIGIN exemplo.com.br.
$TTL 3600
@     IN SOA ns1.exemplo.com.br. admin.exemplo.com.br. ( 2026111801 7200 3600 1209600 3600 )
@     IN NS  ns1.exemplo.com.br.
@     IN MX  10 mail.exemplo.com.br.
ns1   IN A   203.0.113.2
www   IN A   203.0.113.10
mail  IN A   203.0.113.20
blog  IN CNAME www.exemplo.com.br.
```
```bash
dig www.exemplo.com.br A +short
dig exemplo.com.br MX
dig -x 203.0.113.10                # consulta reversa
nslookup -type=ns exemplo.com.br
```
> [!example] Serial
> O formato `AAAAMMDDNN` (2026111801 = 18/11/2026, revisão 01) facilita saber quando a zona mudou; os servidores secundários só transferem a zona se o serial aumentar.

## Boas práticas
- Tenha pelo menos **dois servidores autoritativos** em redes distintas.
- Use TTL baixo (300 s) antes de migrações e alto (3.600 s ou mais) em rotina.
- Ative DNSSEC onde possível e restrinja transferências de zona (AXFR) a servidores secundários.
- Não use CNAME no apex da zona (`@`).

## Erros comuns
> [!warning] Cuidado
> - **CNAME com outros registros** no mesmo nome (proibido).
> - Esquecer o ponto final em nomes absolutos nos arquivos de zona (vira `nome.zona.zona`).
> - Servidor recursivo aberto na Internet: usado em ataques de amplificação.
> - Propagação: o "tempo de propagação" é, na verdade, a expiração do TTL nos caches.

## Referências para aprofundar
- RFC 1034, RFC 1035, RFC 4033 a 4035 (DNSSEC), RFC 7858 (DoT), RFC 8484 (DoH).
- Liu & Albitz, *DNS and BIND*.

## Veja também
[[DNS resolucao e cache]] · [[Portas e sockets]] · [[UDP]] · [[Requisicao web atravessando as camadas]] · [[_MOC - Camada de Aplicacao e Servicos]]

