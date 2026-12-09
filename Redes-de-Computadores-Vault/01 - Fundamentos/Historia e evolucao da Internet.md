---
titulo: "História e evolução da Internet"
aliases:
  - "História da Internet"
  - "ARPANET"
  - "Evolução da Internet"
tags:
  - "redesdecomputadores"
  - "fundamentos"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-19"
relacionados:
  - "[[O que e uma rede]]"
  - "[[Comutacao de circuitos e de pacotes]]"
  - "[[Padronizacao - IETF IEEE ITU e RFCs]]"
  - "[[_MOC - Fundamentos]]"
---

# História e evolução da Internet

## Resumo
A Internet nasceu de pesquisas financiadas pelo governo dos Estados Unidos nos anos 1960 e cresceu por meio da adoção de padrões abertos. Compreender essa história explica decisões que ainda aparecem hoje: por que o IP é simples, por que o roteamento é descentralizado e por que o IPv4 acabou.

## Conceitos-chave
- **Comutação de pacotes:** ideia teórica de Paul Baran, Donald Davies e Leonard Kleinrock (anos 1960). Ver [[Comutacao de circuitos e de pacotes]].
- **ARPANET:** primeira rede de longa distância com comutação de pacotes. Em 29 de outubro de 1969 houve a primeira transmissão entre UCLA e o Stanford Research Institute.
- **Internetworking:** interligar redes distintas. Vint Cerf e Bob Kahn propuseram o TCP/IP em 1974.
- **Flag day de 1983:** em 1º de janeiro de 1983, a ARPANET migrou do NCP para TCP/IP.
- **NSFNET:** backbone acadêmico (1985–1995) que abriu a rede à comunidade científica.
- **World Wide Web:** criada por Tim Berners-Lee no CERN (1989–1991), com HTTP, HTML e URL.

## Como funciona
A evolução pode ser vista em fases:

```mermaid
timeline
    title Marcos da Internet
    1969 : Primeiro enlace da ARPANET
    1973 : Ethernet (Metcalfe, Xerox PARC)
    1974 : Proposta do TCP/IP (Cerf e Kahn)
    1983 : ARPANET adota TCP/IP e surge o DNS
    1989 : RNP no Brasil e proposta da Web
    1993 : Navegador Mosaic
    1995 : NSFNET desativada e Internet comercial
    1997 : Primeiro padrão Wi-Fi (802.11)
    1998 : IPv6 especificado
    2007 : Smartphones em massa
    2011 : Esgotamento do estoque livre da IANA para IPv4
    2022 : HTTP/3 padronizado (RFC 9114)
```

**Anos 1970–1980:** surgem Ethernet, TCP/IP (RFC 791 e RFC 793, 1981) e o DNS, que substituiu o arquivo central `HOSTS.TXT`. **Anos 1990:** a Web e os navegadores popularizam a rede; provedores comerciais ocupam o espaço do backbone governamental. **Anos 2000:** banda larga, redes sem fio, VoIP e redes sociais. **Anos 2010 em diante:** nuvem, CDNs, mobilidade (4G/5G), IoT e automação.

No Brasil, a Rede Nacional de Ensino e Pesquisa (RNP) iniciou operações em 1989 e a Internet comercial começou em 1995, com a criação do Comitê Gestor da Internet (CGI.br). O registro de endereços na América Latina é feito pelo LACNIC, que também esgotou seu estoque IPv4 regular, o que acelera a adoção do IPv6.

## Exemplo prático
> [!example] Por que o IPv4 acabou?
> O IPv4 tem 32 bits, ou seja, 2³² = 4.294.967.296 endereços. Na década de 1980 parecia inesgotável, mas o crescimento de PCs, celulares e servidores consumiu o espaço. As respostas foram CIDR, NAT e, em definitivo, o IPv6 (128 bits, cerca de 3,4 × 10³⁸ endereços).

## Boas práticas
- Ao estudar um protocolo, procure a **RFC original** e leia a motivação histórica.
- Use a história para fixar relações: Ethernet (1973) → enlace; TCP/IP (1974–1983) → rede e transporte; Web (1991) → aplicação.

## Erros comuns
> [!warning] Mitos
> - A Internet **não** foi criada para sobreviver a uma guerra nuclear; a motivação principal foi compartilhar recursos computacionais entre centros de pesquisa. A resiliência a falhas foi um benefício do projeto distribuído.
> - Datas variam conforme se considera a *proposta*, o *padrão* ou a *adoção em massa*. Verifique a fonte.

## Referências para aprofundar
- Leiner et al., *A Brief History of the Internet* (Internet Society).
- RFC 791 (IP), RFC 793 / RFC 9293 (TCP), RFC 1034 e 1035 (DNS).

## Veja também
[[Padronizacao - IETF IEEE ITU e RFCs]] · [[O que e uma rede]] · [[Comutacao de circuitos e de pacotes]] · [[_MOC - Fundamentos]]

