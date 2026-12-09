---
titulo: "ACLs"
aliases:
  - "ACL"
  - "Access Control List"
  - "Wildcard mask"
  - "access-list"
  - "Lista de controle de acesso"
tags:
  - "redesdecomputadores"
  - "seguranca"
tipo: "protocolo"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[Firewalls]]"
  - "[[DMZ]]"
  - "[[IPv4 classes CIDR e mascaras]]"
  - "[[_MOC - Seguranca de Redes]]"
---

# ACLs

## Resumo
Uma **ACL** (*Access Control List*) é uma lista ordenada de regras `permit` ou `deny` aplicada a uma **interface** (entrada ou saída) ou a uma linha (VTY), para filtrar tráfego por endereço IP, protocolo e porta. Em routers e switches L3, é o filtro de pacotes **stateless** básico, usado para controlar acessos entre VLANs, proteger a administração e limitar redes não confiáveis.

## Conceitos-chave
- **Padrão (standard):** filtra só pelo **IP de origem** (números 1 a 99 e 1300 a 1999).
- **Estendida (extended):** filtra por origem, destino, protocolo e portas (100 a 199 e 2000 a 2699).
- **Nomeada:** `ip access-list extended NOME`, mais fácil de editar (sequências).
- **Máscara curinga (wildcard):** **inverso** da máscara: bits `0` = "deve coincidir", bits `1` = "pode ser qualquer". `wildcard = 255.255.255.255 − máscara`.
- **Palavras-chave:** `host X` = `X 0.0.0.0`; `any` = `0.0.0.0 255.255.255.255`.
- **Ordem:** a primeira regra que casa é aplicada; no fim há um **`deny any` implícito**.
- **Direção:** *in* (antes do roteamento) ou *out* (depois). Uma ACL por interface, por direção e por protocolo.
- **Colocação:** ACLs **estendidas** perto da **origem**; **padrão** perto do **destino**.

## Como funciona
Tabela de máscaras curinga:

| Prefixo | Máscara | Wildcard |
|---|---|---|
| /16 | 255.255.0.0 | 0.0.255.255 |
| /24 | 255.255.255.0 | 0.0.0.255 |
| /26 | 255.255.255.192 | 0.0.0.63 |
| /27 | 255.255.255.224 | 0.0.0.31 |
| /30 | 255.255.255.252 | 0.0.0.3 |
| /32 (host) | 255.255.255.255 | 0.0.0.0 |

```mermaid
flowchart TD
  A[Pacote chega na interface] --> B[Regra 1 casa?]
  B -- Sim --> X[Aplica permit ou deny]
  B -- Não --> C[Regra 2 casa?]
  C -- Sim --> X
  C -- Não --> D[... demais regras]
  D --> E[Nenhuma casou: deny implícito]
```

## Exemplo prático
```cisco
! Cenário: VLAN 20 (192.168.20.0/24) só pode acessar DNS e HTTPS no servidor
! 10.0.0.53 e 10.0.0.10; todo o resto da rede de servidores é bloqueado,
! e a saída para Internet é liberada.
Switch(config)# ip access-list extended VLAN20-IN
Switch(config-ext-nacl)# 10 permit udp 192.168.20.0 0.0.0.255 host 10.0.0.53 eq 53
Switch(config-ext-nacl)# 20 permit tcp 192.168.20.0 0.0.0.255 host 10.0.0.10 eq 443
Switch(config-ext-nacl)# 30 deny   ip  192.168.20.0 0.0.0.255 10.0.0.0 0.0.0.255 log
Switch(config-ext-nacl)# 40 permit ip  192.168.20.0 0.0.0.255 any
Switch(config)# interface vlan 20
Switch(config-if)# ip access-group VLAN20-IN in

! Padrão: restringir acesso VTY (SSH) à rede de gerência
Switch(config)# access-list 10 permit 192.168.99.0 0.0.0.63
Switch(config)# line vty 0 4
Switch(config-line)# access-class 10 in

Switch# show access-lists
Switch# show ip interface vlan 20 | include access list
```
> [!example] Leitura da máscara curinga
> `permit 192.168.10.0 0.0.0.63` casa endereços de **192.168.10.0 a 192.168.10.63** (os 6 bits finais são livres, 2⁶ = 64 endereços). O host `192.168.10.70` **não** casa.
>
> **Teste de ordem:** se a linha `permit ip any any` for escrita **antes** do `deny`, nenhuma negação será aplicada, pois a primeira regra já casa com tudo.

## Boas práticas
- Use ACLs **nomeadas** com números de sequência (10, 20, 30...) para inserir regras depois.
- Comece pela regra mais **específica** e termine com a mais geral; comente com `remark`.
- Registre (`log`) apenas negações de interesse, para não sobrecarregar a CPU.
- Teste em janela de manutenção e com acesso de console; **não** aplique ACL de entrada na interface de gerenciamento sem permitir seu próprio IP.
- Para estado de conexões, prefira firewall; use a palavra-chave `established` (TCP) com cautela, pois confere apenas flags ACK/RST.

## Erros comuns
> [!warning] Cuidado
> - Esquecer o **`deny` implícito** e bloquear tráfego legítimo (por exemplo, OSPF, DHCP, ICMP).
> - Aplicar na direção errada (in vs. out).
> - Usar máscara em vez de **wildcard**.
> - ACL IPv4 não filtra IPv6: crie ACLs IPv6 separadas.
> - Editar ACLs numeradas antigas sem sequências, apagando a lista inteira por engano.

## Referências para aprofundar
- Cisco: *IP Access Control Lists Configuration Guide*.
- RFC 2827 / BCP 38 (filtragem de ingresso anti-spoofing).

## Veja também
[[Firewalls]] · [[DMZ]] · [[IPv4 classes CIDR e mascaras]] · [[Roteamento entre VLANs]] · [[_MOC - Seguranca de Redes]]

