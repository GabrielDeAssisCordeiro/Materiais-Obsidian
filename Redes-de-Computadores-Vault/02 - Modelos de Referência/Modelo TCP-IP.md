---
titulo: "Modelo TCP/IP"
aliases:
  - "TCP/IP"
  - "Pilha TCP/IP"
  - "Modelo DoD"
  - "Modelo da Internet"
tags:
  - "redesdecomputadores"
  - "modelos-de-referencia"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-19"
relacionados:
  - "[[Modelo OSI]]"
  - "[[Comparacao OSI vs TCP-IP]]"
  - "[[Encapsulamento e desencapsulamento passo a passo]]"
  - "[[_MOC - Modelos de Referencia]]"
---

# Modelo TCP/IP

## Resumo
O **modelo TCP/IP** descreve a pilha de protocolos realmente usada na Internet. Nasceu do projeto ARPANET, antes do OSI, e tem **quatro camadas**: Aplicação, Transporte, Internet e Acesso à Rede (também chamada de Enlace ou Interface de Rede). Muitos livros usam uma versão híbrida de **cinco camadas**, separando Física e Enlace.

## Conceitos-chave
- **Aplicação:** reúne as camadas 5 a 7 do OSI. Os próprios protocolos de aplicação cuidam de formato, sessão e criptografia.
- **Transporte:** comunicação entre processos por **portas**. TCP (confiável, orientado a conexão) e UDP (leve, sem conexão); QUIC roda sobre UDP.
- **Internet:** endereçamento e roteamento com **IP** (IPv4 e IPv6), mais ICMP.
- **Acesso à rede:** como o pacote é enviado no enlace local (Ethernet, Wi-Fi, PPP) e como se transforma em bits.
- **Princípio fim a fim:** inteligência nas pontas (hosts), núcleo simples (routers que apenas encaminham IP).
- **"Hourglass":** a pilha tem formato de ampulheta: muitas aplicações e muitas tecnologias de enlace, mas um único IP no centro.

## Como funciona
| Camada TCP/IP | Equivalente OSI | Protocolos | PDU |
|---|---|---|---|
| Aplicação | 7, 6, 5 | HTTP, HTTPS, DNS, SMTP, SSH, DHCP | Mensagem |
| Transporte | 4 | TCP, UDP, QUIC | Segmento / datagrama |
| Internet | 3 | IPv4, IPv6, ICMP, IPsec | Pacote |
| Acesso à rede | 2 e 1 | Ethernet, Wi-Fi, ARP, PPP | Quadro / bits |

```mermaid
flowchart LR
  subgraph Pilha
    A[Aplicação] --> T[Transporte] --> I[Internet] --> N[Acesso à rede]
  end
  A -.HTTP DNS SMTP.-> A
  T -.TCP UDP.-> T
  I -.IP ICMP.-> I
  N -.Ethernet Wi-Fi.-> N
```

A definição original foi consolidada na RFC 1122 (camadas de host) e na RFC 1812 (routers). Cada camada acrescenta seu cabeçalho (ver [[Encapsulamento e desencapsulamento passo a passo]]). O IP oferece entrega de **melhor esforço**: sem garantia de entrega, ordem ou ausência de duplicatas. A confiabilidade, quando necessária, é responsabilidade do TCP ou da aplicação.

## Exemplo prático
> [!example] Onde cada protocolo atua
> Ao acessar `https://exemplo.com`: o navegador usa **HTTP** sobre **TLS** (aplicação), o **TCP** na porta 443 (transporte), o **IP** do servidor (Internet) e o **Wi-Fi** ou **Ethernet** (acesso à rede). Antes disso, o **DNS** (aplicação, usando UDP na porta 53) traduz o nome em IP.

## Boas práticas
- Memorize os protocolos principais por camada e suas portas.
- Ao ler capturas de pacotes, siga a ordem de baixo para cima: Ethernet → IP → TCP/UDP → aplicação.

## Erros comuns
> [!warning] Cuidado
> - Dizer que o TCP/IP é "só" dois protocolos; é uma família completa.
> - Imaginar que a camada "Internet" é a Web. Ela é a camada de rede (IP).
> - Esquecer que ARP e DHCP não se encaixam com perfeição nas camadas; aparecem em materiais diferentes em camadas distintas.

## Referências para aprofundar
- RFC 1122, RFC 1812, RFC 9293 (TCP) e RFC 768 (UDP).
- Comer, *Internetworking with TCP/IP*.

## Veja também
[[Modelo OSI]] · [[Comparacao OSI vs TCP-IP]] · [[PDUs por camada]] · [[Padronizacao - IETF IEEE ITU e RFCs]] · [[_MOC - Modelos de Referencia]]

