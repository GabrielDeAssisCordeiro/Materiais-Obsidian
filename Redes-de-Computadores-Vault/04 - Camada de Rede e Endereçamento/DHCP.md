---
titulo: "DHCP"
aliases:
  - "DHCP"
  - "DHCPv4"
  - "Dynamic Host Configuration Protocol"
  - "DORA"
  - "Relay"
tags:
  - "redesdecomputadores"
  - "ip"
tipo: "protocolo"
nivel: "iniciante"
criado: "2026-11-19"
relacionados:
  - "[[IPv4 cabecalho]]"
  - "[[IPv4 classes CIDR e mascaras]]"
  - "[[ARP]]"
  - "[[_MOC - Camada de Rede e Enderecamento]]"
---

# DHCP

## Resumo
O **DHCP** (*Dynamic Host Configuration Protocol*, RFC 2131) entrega automaticamente a hosts IPv4: **endereço**, **máscara**, **gateway padrão**, **servidores DNS** e outras opções, por um período chamado *lease*. Elimina a configuração manual e evita conflitos de IP. Usa UDP: **servidor porta 67, cliente porta 68**.

## Conceitos-chave
- **Escopo (pool):** faixa de endereços que o servidor pode oferecer, com exclusões para IPs fixos.
- **Lease:** tempo de empréstimo do endereço (padrão frequente: 24 h; redes de visitantes: 1 a 8 h).
- **Reserva:** associa um MAC a um IP fixo no servidor.
- **Opções comuns:** 1 máscara, 3 gateway, 6 DNS, 15 domínio, 51 tempo de lease, 53 tipo de mensagem, 66/67 boot por rede.
- **Relay agent (`ip helper-address`):** encaminha broadcasts DHCP a um servidor em outra sub-rede (usa o campo `giaddr`).
- **T1 e T2:** o cliente tenta renovar em **T1 = 50%** do lease (unicast) e, se falhar, em **T2 = 87,5%** (broadcast).

## Como funciona
O processo básico é **DORA**: Discover, Offer, Request, Acknowledge.

```mermaid
sequenceDiagram
    participant C as Cliente (0.0.0.0:68)
    participant S as Servidor (:67)
    C->>S: DISCOVER (broadcast 255.255.255.255)
    S-->>C: OFFER (IP 192.168.1.50, lease 24h)
    C->>S: REQUEST (aceito 192.168.1.50)
    S-->>C: ACK (confirmação e opções)
    Note over C: Usa o IP, faz ARP gratuito para checar conflito
```

Mensagem DHCP (BOOTP): `op`, `htype`, `hlen`, `hops`, `xid` (ID da transação), `secs`, `flags`, `ciaddr` (IP do cliente), `yiaddr` (IP oferecido), `siaddr`, `giaddr` (relay), `chaddr` (MAC do cliente), `sname`, `file` e **options** (começando pelo *magic cookie*).

| Mensagem | Direção | Função |
|---|---|---|
| DISCOVER | Cliente → todos | Procura servidores |
| OFFER | Servidor → cliente | Propõe configuração |
| REQUEST | Cliente → servidor | Aceita (ou renova) |
| ACK / NAK | Servidor → cliente | Confirma ou recusa |
| RELEASE | Cliente → servidor | Devolve o endereço |
| DECLINE | Cliente → servidor | Endereço em conflito |

## Exemplo prático
```cisco
Router(config)# ip dhcp excluded-address 192.168.1.1 192.168.1.20
Router(config)# ip dhcp pool LAN10
Router(dhcp-config)# network 192.168.1.0 255.255.255.0
Router(dhcp-config)# default-router 192.168.1.1
Router(dhcp-config)# dns-server 8.8.8.8 1.1.1.1
Router(dhcp-config)# lease 1
Router# show ip dhcp binding
```
> [!example] Cálculo de renovação
> Lease de 24 h: T1 = 12 h (renovação unicast com o mesmo servidor); T2 = 0,875 × 24 = **21 h** (tenta qualquer servidor por broadcast). Aos 24 h o endereço expira.

Em Linux: `sudo dhclient -v eth0` ou `nmcli`; em Windows: `ipconfig /release` e `ipconfig /renew`.

## Boas práticas
- Reserve IPs para impressoras, servidores e APs por MAC.
- Dimensione o pool com folga e ajuste o lease ao perfil (curto em Wi-Fi de visitantes).
- Ative **DHCP snooping** nos switches para barrar servidores DHCP não autorizados (tema da pasta de segurança).
- Em várias VLANs, use `ip helper-address` apontando para o servidor central.

## Erros comuns
> [!warning] Cuidado
> - **Rogue DHCP:** roteador doméstico ligado por engano na LAN entrega endereços errados.
> - Pool esgotado por leases longos em ambientes de alta rotatividade.
> - Esquecer o relay em VLANs sem servidor local: hosts caem em `169.254.x.x`.

## Referências para aprofundar
- RFC 2131 (DHCP), RFC 2132 (opções), RFC 3046 (relay information).
- Documentação do ISC Kea e do dnsmasq.

## Veja também
[[DHCPv6]] · [[ARP]] · [[IPv4 classes CIDR e mascaras]] · [[_MOC - Camada de Rede e Enderecamento]]

