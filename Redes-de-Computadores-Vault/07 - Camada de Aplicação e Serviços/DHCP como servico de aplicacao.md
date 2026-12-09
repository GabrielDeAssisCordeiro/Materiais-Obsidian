---
titulo: "DHCP como serviço de aplicação"
aliases:
  - "DHCP aplicação"
  - "DHCP relay"
  - "Opção 82"
  - "DDNS"
  - "PXE"
tags:
  - "redesdecomputadores"
  - "aplicacao"
tipo: "protocolo"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[DHCP]]"
  - "[[DNS hierarquia e registros]]"
  - "[[ARP]]"
  - "[[_MOC - Camada de Aplicacao e Servicos]]"
---

# DHCP como serviço de aplicação

## Resumo
O [[DHCP]] foi apresentado na camada de rede como mecanismo de endereçamento; do ponto de vista do modelo TCP/IP, porém, ele é um **protocolo de aplicação** que roda sobre **UDP (portas 67/68)**. Aqui o foco é a integração com outros serviços: **DNS dinâmico**, **relay**, **informações de provisionamento** (opções) e **boot por rede (PXE)**.

## Conceitos-chave
- **Serviço de aplicação sobre UDP:** o cliente usa 0.0.0.0:68 e envia a 255.255.255.255:67, antes de ter IP.
- **DHCP relay (`giaddr`):** o roteador repassa broadcasts ao servidor central em outra rede, que escolhe o escopo pelo `giaddr`.
- **Opção 82 (Relay Agent Information, RFC 3046):** o switch/relay acrescenta circuito e agente remoto, permitindo políticas por porta.
- **DDNS (Dynamic DNS):** o servidor DHCP (ou o cliente) atualiza os registros A/AAAA e PTR no DNS a cada concessão.
- **Opções de provisionamento:** 66 e 67 (TFTP e arquivo de boot, PXE), 43 e 60 (informação específica do fabricante, usada por APs e telefones IP), 150 (TFTP Cisco), 119 (domínios de busca).
- **PXE:** inicialização por rede, que obtém IP e arquivo de boot via DHCP e baixa o sistema por TFTP/HTTP.
- **Failover e alta disponibilidade:** dois servidores com *split scope* (50/50) ou failover sincronizado.

## Como funciona
```mermaid
sequenceDiagram
    participant PC as PC (VLAN 20)
    participant R as Roteador / relay
    participant D as Servidor DHCP central
    participant N as Servidor DNS
    PC->>R: DISCOVER (broadcast)
    R->>D: DISCOVER unicast (giaddr = 192.168.20.1)
    D-->>R: OFFER (escopo da rede 192.168.20.0/24)
    R-->>PC: OFFER
    PC->>R: REQUEST
    R->>D: REQUEST
    D-->>R: ACK
    D->>N: Atualização DDNS (A e PTR)
    R-->>PC: ACK
```

| Opção | Código | Uso |
|---|---|---|
| Máscara | 1 | Sub-rede |
| Roteador | 3 | Gateway padrão |
| Servidores DNS | 6 | Resolução de nomes |
| Nome de domínio | 15 | Sufixo DNS |
| Servidor TFTP | 66 | Boot e provisionamento |
| Nome do arquivo de boot | 67 | PXE |
| Relay Agent Info | 82 | Política por porta |

## Exemplo prático
```cisco
! Relay na SVI da VLAN 20
Switch(config)# interface vlan 20
Switch(config-if)# ip helper-address 10.0.0.10
Switch# show ip dhcp relay information trusted-sources
```
```text
# Trecho de ISC DHCP (dhcpd.conf)
subnet 192.168.20.0 netmask 255.255.255.0 {
  range 192.168.20.100 192.168.20.200;
  option routers 192.168.20.1;
  option domain-name-servers 10.0.0.53;
  ddns-updates on;
}
```
> [!example] Telefones IP
> O telefone recebe, por DHCP, um IP na VLAN de voz e a opção 150 apontando o servidor TFTP com sua configuração, sem intervenção manual.

## Boas práticas
- Centralize o DHCP com relays nas VLANs e garanta redundância.
- Habilite **DHCP snooping** nos switches de acesso para só aceitar OFFERs de servidores autorizados.
- Integre DHCP e DNS (DDNS seguro) e mantenha o IPAM atualizado.
- Registre concessões para auditoria.

## Erros comuns
> [!warning] Cuidado
> - Esquecer o `ip helper-address` nas SVIs.
> - Dois servidores com escopos sobrepostos geram conflitos de IP.
> - Atualização DDNS sem autenticação: permite registros falsos no DNS.

## Referências para aprofundar
- RFC 2131, RFC 3046, RFC 4702 (FQDN via DHCP), RFC 4578 (PXE).
- ISC Kea DHCP: documentação oficial.

## Veja também
[[DHCP]] · [[DNS hierarquia e registros]] · [[ARP]] · [[DHCPv6]] · [[_MOC - Camada de Aplicacao e Servicos]]

