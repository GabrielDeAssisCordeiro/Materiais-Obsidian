---
titulo: "Lab 04: DHCP e NAT"
aliases:
  - "Lab 04"
tags:
  - "redesdecomputadores"
  - "laboratorios"
tipo: "laboratorio"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[DHCP]]"
  - "[[NAT e PAT e enderecos privados]]"
  - "[[Rotas estaticas e rota padrao]]"
---

# Lab 04: DHCP e NAT

## Resumo
**Objetivo:** Configurar um router como servidor DHCP da LAN e como gateway NAT (PAT) para acesso a uma rede "Internet" simulada.

**Pré-requisitos:** Conhecer [[DHCP]] e [[NAT e PAT e enderecos privados]]; Packet Tracer ou GNS3 (1 router de borda, 1 router "ISP", 1 switch, 3 PCs).

**Duração estimada:** 45 a 90 minutos.

## Conceitos-chave
- **Ferramenta:** Packet Tracer.
- **Endereçamento:** LAN `192.168.1.0/24` (gateway `.1`); enlace com o ISP `203.0.113.0/30` (R1 `.2`, ISP `.1`); rede de teste "Internet": loopback do ISP `198.51.100.1/24` (endereços de documentação, RFC 5737).

## Como funciona
### Topologia
```mermaid
graph LR
  PC1[PC1 DHCP] --- SW[Switch]
  PC2[PC2 DHCP] --- SW
  PC3[PC3 DHCP] --- SW
  SW --- R1["R1 LAN 192.168.1.1 | WAN 203.0.113.2"]
  R1 -- "203.0.113.0/30" --- ISP["ISP 203.0.113.1 | loopback 198.51.100.1"]
```

### Passo a passo
1. Configure as interfaces de R1 e do ISP (R1: `g0/0` = `192.168.1.1/24`, `g0/1` = `203.0.113.2/30`; ISP: `g0/0` = `203.0.113.1/30`, `loopback0` = `198.51.100.1/24`).
2. **DHCP em R1:**
```cisco
R1(config)# ip dhcp excluded-address 192.168.1.1 192.168.1.20
R1(config)# ip dhcp pool LAN
R1(dhcp-config)# network 192.168.1.0 255.255.255.0
R1(dhcp-config)# default-router 192.168.1.1
R1(dhcp-config)# dns-server 198.51.100.1
R1(dhcp-config)# lease 1
```
3. Nos PCs, selecione **DHCP** e verifique o IP recebido (`ipconfig`).
4. **Rota padrão e NAT (PAT) em R1:**
```cisco
R1(config)# ip route 0.0.0.0 0.0.0.0 203.0.113.1
R1(config)# access-list 1 permit 192.168.1.0 0.0.0.255
R1(config)# interface gigabitEthernet 0/0
R1(config-if)# ip nat inside
R1(config)# interface gigabitEthernet 0/1
R1(config-if)# ip nat outside
R1(config)# ip nat inside source list 1 interface gigabitEthernet 0/1 overload
```
5. Teste de cada PC: `ping 198.51.100.1`. Em R1: `show ip nat translations`, `show ip nat statistics`, `show ip dhcp binding`.
6. Para o item "port forwarding": `ip nat inside source static tcp 192.168.1.30 80 203.0.113.2 80`.

## Exemplo prático
> [!example] Resultado esperado
> - `ipconfig` nos PCs: IP entre `192.168.1.21` e `.254`, gateway `192.168.1.1`, DNS `198.51.100.1`.
> - `show ip dhcp binding`: três concessões com MAC e validade.
> - `ping 198.51.100.1` com sucesso nos três PCs.
> - `show ip nat translations` (várias linhas, uma por conexão):
> ```text
> Pro  Inside global       Inside local        Outside local      Outside global
> icmp 203.0.113.2:1       192.168.1.21:1      198.51.100.1:1     198.51.100.1:1
> icmp 203.0.113.2:2       192.168.1.22:1      198.51.100.1:1     198.51.100.1:2
> ```
> Os três PCs saem com **o mesmo IP público** (`203.0.113.2`), diferenciados pelos identificadores/portas: é o PAT.

## Boas práticas
- Exclua o intervalo de IPs fixos antes de criar o pool e reserve IPs por MAC para impressoras/servidores.
- Defina `ip nat inside` e `outside` nas interfaces corretas.
- Documente as faixas e os tempos de concessão.

## Erros comuns
> [!warning] Troubleshooting do laboratório
> - **PC com IP `169.254.x.x`:** DHCP sem resposta (pool, endereço excluído, cabo/VLAN, ou ausência de `ip helper-address` em outra VLAN).
> - **Ping local funciona, mas não sai:** falta rota padrão em R1, `ip nat inside/outside` trocados, ou ACL do NAT não casa com a LAN.
> - **Tabela NAT vazia:** nenhum tráfego passou pela interface `inside`; o ISP está desligado ou a interface `g0/1` de R1 está `down`.
> - **`%DHCPD-4-PING_CONFLICT`:** IP duplicado detectado: revise as exclusões.

> [!question] Desafio extra
> 1. Configure uma **reserva** DHCP por MAC (hosts com IP fixo no servidor).
> 2. Adicione um servidor interno e publique-o com NAT estático e *port forwarding*.
> 3. Capture o DORA com o Wireshark (porta UDP 67/68) e identifique as opções 1, 3, 6 e 51.
> 4. Reduza o `lease` para 2 minutos e observe a renovação (T1).

## Referências para aprofundar
- RFC 2131 (DHCP), RFC 3022 (NAT), RFC 5737 (endereços de documentação).
- Cisco: *Configuring DHCP* e *Configuring NAT*.

## Veja também
[[DHCP]] · [[NAT e PAT e enderecos privados]] · [[DHCP como servico de aplicacao]] · [[Rotas estaticas e rota padrao]] · [[_MOC - Laboratorios Praticos]]

