---
titulo: "SLAAC e transição para IPv6"
aliases:
  - "SLAAC"
  - "Autoconfiguração IPv6"
  - "NDP"
  - "Dual stack"
  - "NAT64"
  - "EUI-64"
tags:
  - "redesdecomputadores"
  - "ipv6"
tipo: "protocolo"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[IPv6 formato e tipos de endereco]]"
  - "[[DHCPv6]]"
  - "[[NAT e PAT e enderecos privados]]"
  - "[[_MOC - Camada de Rede e Enderecamento]]"
---

# SLAAC e transição para IPv6

## Resumo
No IPv6, um host pode configurar o próprio endereço **sem servidor**, usando **SLAAC** (*Stateless Address Autoconfiguration*, RFC 4862) e o **NDP** (*Neighbor Discovery Protocol*, RFC 4861, sobre ICMPv6). A coexistência com o IPv4 é resolvida por mecanismos de transição: **dual stack**, **túneis** e **tradução**.

## Conceitos-chave
- **RS (Router Solicitation, ICMPv6 tipo 133)** e **RA (Router Advertisement, tipo 134):** o host pergunta e o router anuncia prefixo, gateway e flags.
- **NS / NA (tipos 135 / 136):** substituem o ARP (resolução de endereços e detecção de duplicidade).
- **DAD (Duplicate Address Detection):** o host testa se o endereço já existe antes de usá-lo.
- **Flags do RA:** **A** (usar SLAAC), **M** (usar DHCPv6 stateful), **O** (DHCPv6 só para outras informações, como DNS).
- **EUI-64:** forma de gerar o ID de interface a partir do MAC. **Endereços temporários** (RFC 8981) e *stable privacy* (RFC 7217) são os usados hoje por padrão, por privacidade.
- **Solicited-node multicast:** `ff02::1:ffXX:XXXX`, com os 24 bits finais do endereço, usado pelo NDP.

## Como funciona
```mermaid
sequenceDiagram
    participant H as Host
    participant R as Router
    H->>H: Cria endereço link-local fe80:: e executa DAD
    H->>R: RS para ff02::2
    R-->>H: RA (prefixo 2001:db8:acad:1::/64, flags, gateway)
    H->>H: Monta endereço global e executa DAD
    Note over H: Gateway padrão = endereço link-local do router
```

**EUI-64 a partir do MAC:** (1) divida o MAC ao meio; (2) insira `ff:fe`; (3) inverta o 7º bit do primeiro byte (bit U/L).

**Transição IPv4 → IPv6:**

| Técnica | Como funciona | Observação |
|---|---|---|
| Dual stack | Hosts e rede com IPv4 e IPv6 | Mais comum e recomendado |
| Túnel (6in4, GRE, 6rd) | Encapsula IPv6 em IPv4 | Para atravessar redes só IPv4 |
| NAT64 + DNS64 | Traduz IPv6 ⇄ IPv4 | Redes IPv6-only acessando legado |
| 464XLAT | CLAT no cliente + NAT64 | Muito usado em redes móveis |

## Exemplo prático
> [!example] EUI-64
> MAC `00:1A:2B:3C:4D:5E`.
> 1. Insira `fffe` no meio: `00:1A:2B:FF:FE:3C:4D:5E`.
> 2. Primeiro byte `00` = `00000000`; inverta o 7º bit → `00000010` = `02`.
> 3. ID de interface: `021A:2BFF:FE3C:4D5E`.
> 4. Com o prefixo `2001:db8:acad:1::/64`: **`2001:db8:acad:1:21a:2bff:fe3c:4d5e`**.

```bash
ip -6 addr show dev eth0
ip -6 route show
ping -6 2001:db8:acad:1::1
```

## Boas práticas
- Habilite dual stack e valide IPv6 com testes reais (`curl -6`).
- Anuncie RA somente de routers legítimos; use **RA Guard** nos switches.
- Use SLAAC para endereços e DHCPv6 stateless para DNS, quando necessário.

## Erros comuns
> [!warning] Cuidado
> - **RA falso** (rogue RA) redireciona o tráfego; mitigue com RA Guard.
> - Filtrar ICMPv6 e quebrar NDP.
> - Usar prefixos diferentes de /64 e perder SLAAC.

## Referências para aprofundar
- RFC 4861, RFC 4862, RFC 8981, RFC 6146 (NAT64), RFC 6877 (464XLAT).
- Estatísticas de adoção de IPv6 (Google, APNIC Labs).

## Veja também
[[IPv6 formato e tipos de endereco]] · [[DHCPv6]] · [[ARP]] · [[NAT e PAT e enderecos privados]] · [[_MOC - Camada de Rede e Enderecamento]]

