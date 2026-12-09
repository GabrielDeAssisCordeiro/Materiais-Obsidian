---
titulo: "NAT, PAT e endereços privados"
aliases:
  - "NAT"
  - "PAT"
  - "NAT overload"
  - "RFC 1918"
  - "CGNAT"
  - "Endereços privados"
tags:
  - "redesdecomputadores"
  - "ip"
tipo: "protocolo"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[IPv4 classes CIDR e mascaras]]"
  - "[[IPv4 cabecalho]]"
  - "[[SLAAC e transicao para IPv6]]"
  - "[[_MOC - Camada de Rede e Enderecamento]]"
---

# NAT, PAT e endereços privados

## Resumo
Os endereços IPv4 públicos são escassos. A solução de curto prazo foi reservar blocos **privados** (RFC 1918), não roteáveis na Internet, e usar **NAT** (*Network Address Translation*, RFC 3022) na borda para traduzi-los em endereços públicos. A variante mais comum, o **PAT** (ou NAT *overload*), permite que centenas de hosts internos compartilhem **um único IP público**, distinguindo as conexões pelas portas.

## Conceitos-chave
- **Faixas privadas (RFC 1918):** `10.0.0.0/8`, `172.16.0.0/12` (172.16.0.0 a 172.31.255.255) e `192.168.0.0/16`.
- **Outros blocos especiais:** `169.254.0.0/16` (link-local) e `100.64.0.0/10` (CGNAT, RFC 6598).
- **NAT estático:** mapeamento 1:1 fixo (publicar um servidor).
- **NAT dinâmico:** mapeia para um *pool* de endereços públicos.
- **PAT:** muitos para um, traduzindo também a porta de origem.
- **Inside local / inside global / outside:** terminologia Cisco para endereço interno antes e depois da tradução.
- **CGNAT:** o provedor aplica NAT adicional entre clientes e Internet.

## Como funciona
O router mantém uma **tabela de tradução**. Na saída, troca IP e porta de origem; na volta, consulta a tabela e faz o inverso.

```mermaid
sequenceDiagram
    participant PC as PC 192.168.1.10:50000
    participant R as Router NAT 200.1.1.1
    participant S as Servidor 203.0.113.10:443
    PC->>R: origem 192.168.1.10:50000 → destino 203.0.113.10:443
    Note over R: Cria entrada: 192.168.1.10:50000 ⇄ 200.1.1.1:62001
    R->>S: origem 200.1.1.1:62001 → destino 203.0.113.10:443
    S-->>R: resposta para 200.1.1.1:62001
    R-->>PC: resposta para 192.168.1.10:50000
```

| Tipo | Mapeamento | Uso típico |
|---|---|---|
| Estático | 1 interno ↔ 1 público | Servidores publicados |
| Dinâmico | Pool de públicos | Cenários corporativos antigos |
| PAT | N internos → 1 público (portas) | Residências e empresas |

Capacidade teórica do PAT: cerca de 65.000 portas por endereço público e por protocolo. O NAT **quebra o princípio fim a fim**: o destino vê o IP do router, não o do host; protocolos que embutem IPs na carga (FTP ativo, SIP) exigem ALG. Em IPv6, o NAT não é necessário.

## Exemplo prático
```cisco
Router(config)# access-list 1 permit 192.168.1.0 0.0.0.255
Router(config)# interface gigabitEthernet 0/0
Router(config-if)# ip nat inside
Router(config)# interface gigabitEthernet 0/1
Router(config-if)# ip nat outside
Router(config)# ip nat inside source list 1 interface gigabitEthernet 0/1 overload
Router# show ip nat translations
Pro  Inside global      Inside local       Outside local      Outside global
tcp  200.1.1.1:62001    192.168.1.10:50000 203.0.113.10:443   203.0.113.10:443
```
> [!example] Publicando um servidor
> `ip nat inside source static tcp 192.168.1.50 443 200.1.1.1 443` encaminha conexões recebidas em 200.1.1.1:443 para o servidor interno (*port forwarding*).

## Boas práticas
- Use NAT apenas na borda; mantenha plano de endereçamento privado sem sobreposição entre sites (evita conflito em VPN).
- Controle o tamanho da tabela e os *timeouts*; monitore esgotamento de portas.
- Planeje a migração para IPv6 para reduzir dependência de NAT.

## Erros comuns
> [!warning] Cuidado
> - Confundir NAT com segurança: ele não substitui um firewall, embora bloqueie conexões de entrada não solicitadas por efeito colateral.
> - Sobreposição de redes privadas em uma VPN site-to-site (ambos os lados usam `192.168.1.0/24`).
> - Esquecer `ip nat inside/outside` nas interfaces corretas.

## Referências para aprofundar
- RFC 1918, RFC 3022, RFC 6598, RFC 4787 (requisitos de NAT UDP).
- Cisco: *Configuring NAT for IP Address Conservation*.

## Veja também
[[IPv4 classes CIDR e mascaras]] · [[IPv4 cabecalho]] · [[SLAAC e transicao para IPv6]] · [[_MOC - Camada de Rede e Enderecamento]]

