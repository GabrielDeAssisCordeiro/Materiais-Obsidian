---
titulo: "Padronização: IETF, IEEE, ITU e RFCs"
aliases:
  - "IETF"
  - "IEEE"
  - "ITU"
  - "RFC"
  - "ISO"
  - "Organismos de padronização"
tags:
  - "redesdecomputadores"
  - "fundamentos"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-19"
relacionados:
  - "[[Historia e evolucao da Internet]]"
  - "[[Encapsulamento - visao geral]]"
  - "[[O que e uma rede]]"
  - "[[_MOC - Fundamentos]]"
---

# Padronização: IETF, IEEE, ITU e RFCs

## Resumo
Redes funcionam porque equipamentos de fabricantes distintos seguem **padrões** comuns. Diversos organismos definem esses padrões, cada um em uma área: a IETF cuida dos protocolos da Internet (por meio de RFCs), o IEEE padroniza enlace e meio físico, a ITU trata de telecomunicações e a ISO criou o modelo OSI.

## Conceitos-chave
- **IETF (Internet Engineering Task Force):** desenvolve padrões da Internet (IP, TCP, DNS, HTTP, BGP). Trabalha em grupos abertos e por "consenso aproximado".
- **RFC (Request for Comments):** documentos numerados que registram padrões e práticas. Exemplos: RFC 791 (IPv4), RFC 8200 (IPv6), RFC 9293 (TCP), RFC 1918 (endereços privados).
- **IEEE 802:** família de padrões de LAN/MAN: 802.3 (Ethernet), 802.11 (Wi-Fi), 802.1Q (VLAN), 802.1X (controle de acesso).
- **ITU-T:** União Internacional de Telecomunicações; recomendações como a série G (transmissão) e H (áudio e vídeo).
- **ISO/IEC:** criou o modelo de referência OSI (ISO 7498).
- **W3C:** padrões da Web (HTML, CSS). **IANA/ICANN:** coordenam números, portas e nomes. **RIRs:** LACNIC (América Latina), ARIN, RIPE NCC, APNIC, AFRINIC distribuem endereços IP.
- **Anatel e ABNT:** regulação e normas no Brasil.

## Como funciona
Uma RFC passa por rascunhos (*Internet-Drafts*), revisão pública e publicação. Algumas são **Standards Track** (Proposed Standard → Internet Standard), outras são *Informational*, *Best Current Practice* ou *Experimental*. Uma RFC publicada **nunca é alterada**: se algo muda, uma nova RFC a substitui ("obsoletes"). Por exemplo, a RFC 9293 substitui a RFC 793 como especificação do TCP.

| Organismo | Foco | Exemplos |
|---|---|---|
| IETF | Protocolos da Internet | IP, TCP, DNS, HTTP, BGP, OSPF |
| IEEE | Enlace e meio físico | Ethernet, Wi-Fi, VLAN, 802.1X |
| ITU-T | Telecomunicações | G.709 (OTN), H.264 |
| ISO/IEC | Normas gerais | Modelo OSI (ISO 7498) |
| W3C | Web | HTML, CSS |
| IANA | Números e nomes | Portas, protocolos, zona raiz do DNS |

```mermaid
graph LR
  P[Ideia ou problema] --> D[Internet-Draft]
  D --> R[Revisão pública no IETF]
  R --> RFC[RFC publicada]
  RFC --> S[Standards Track ou informativa]
```

As palavras **MUST** (deve), **SHOULD** (recomenda-se) e **MAY** (pode) em maiúsculas nas RFCs têm significado preciso, definido na RFC 2119.

## Exemplo prático
> [!example] Lendo uma RFC
> Para saber por que o endereço `192.168.1.10` não aparece na Internet pública, procure a **RFC 1918**. Ela reserva três faixas privadas: `10.0.0.0/8`, `172.16.0.0/12` e `192.168.0.0/16`. Consulte `rfc-editor.org/rfc/rfc1918` e veja a seção de motivação.

## Boas práticas
- Prefira a fonte primária (RFC ou padrão IEEE) à explicação de terceiros.
- Verifique se a RFC não foi **obsoleta** por outra mais recente.
- Em projetos, exija conformidade com padrões abertos para evitar *vendor lock-in*.

## Erros comuns
> [!warning] Cuidado
> - Achar que toda RFC é padrão: muitas são informativas ou experimentais.
> - Citar a RFC 793 como especificação atual do TCP sem verificar a RFC 9293.
> - Confundir IETF (protocolos) com IEEE (enlace e físico).

> [!tip] Curiosidade
> A RFC 1149 (1º de abril de 1990) descreve IP sobre pombos-correio. É uma brincadeira de 1º de abril, mas já foi implementada de fato.

## Referências para aprofundar
- rfc-editor.org (índice de RFCs) e ietf.org.
- standards.ieee.org (programa Get IEEE 802, com padrões liberados após seis meses).
- itu.int/rec e iso.org.

## Veja também
[[Historia e evolucao da Internet]] · [[Encapsulamento - visao geral]] · [[O que e uma rede]] · [[_MOC - Fundamentos]]

