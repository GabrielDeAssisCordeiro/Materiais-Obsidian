---
titulo: "Lab 07: Firewall e ACLs"
aliases:
  - "Lab 07"
tags:
  - "redesdecomputadores"
  - "laboratorios"
tipo: "laboratorio"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[ACLs]]"
  - "[[Firewalls]]"
  - "[[DMZ]]"
---

# Lab 07: Firewall e ACLs

## Resumo
**Objetivo:** Implementar uma política de segurança entre três zonas (usuários, servidores e convidados) com ACLs estendidas em um router/switch L3 e, depois, reproduzir uma política *stateful* com nftables.

**Pré-requisitos:** Conhecer [[ACLs]] e [[Firewalls]]; Packet Tracer (1 router com 3 interfaces, 3 switches/PCs e 2 servidores) e, para a parte B, uma VM Linux.

**Duração estimada:** 45 a 90 minutos.

## Conceitos-chave
- **Zonas:** USUÁRIOS `192.168.10.0/24` (Gi0/0), SERVIDORES `10.0.0.0/24` (Gi0/1; web `10.0.0.10`, DNS `10.0.0.53`) e CONVIDADOS `192.168.30.0/24` (Gi0/2). Gateways: `.1` em cada rede.
- **Política:** usuários → web 443 e DNS 53 (e ping, para teste); convidados **não** acessam servidores nem usuários, mas podem usar DNS/web externos; todo o restante, bloqueado.

## Como funciona
### Topologia
```mermaid
graph TD
  U["Usuários 192.168.10.0/24"] --- R["R1: ACLs"]
  S["Servidores 10.0.0.0/24 web .10 | DNS .53"] --- R
  G["Convidados 192.168.30.0/24"] --- R
  R --- I((Internet simulada))
```

### Passo a passo
**Parte A: ACLs no router (Cisco)**
1. Configure IPs, gateways e rotas conectadas; confirme que todos se alcançam **antes** das ACLs.
2. ACL dos usuários (aplicada na entrada da interface Gi0/0):
```cisco
R1(config)# ip access-list extended USUARIOS-IN
R1(config-ext-nacl)# 10 permit udp 192.168.10.0 0.0.0.255 host 10.0.0.53 eq 53
R1(config-ext-nacl)# 20 permit tcp 192.168.10.0 0.0.0.255 host 10.0.0.10 eq 443
R1(config-ext-nacl)# 30 permit icmp 192.168.10.0 0.0.0.255 10.0.0.0 0.0.0.255 echo
R1(config-ext-nacl)# 40 deny   ip 192.168.10.0 0.0.0.255 10.0.0.0 0.0.0.255 log
R1(config-ext-nacl)# 50 permit ip 192.168.10.0 0.0.0.255 any
R1(config)# interface gigabitEthernet 0/0
R1(config-if)# ip access-group USUARIOS-IN in
```
3. ACL dos convidados (Gi0/2, entrada):
```cisco
R1(config)# ip access-list extended CONVIDADOS-IN
R1(config-ext-nacl)# 10 permit udp any eq 68 any eq 67
R1(config-ext-nacl)# 20 deny   ip 192.168.30.0 0.0.0.255 10.0.0.0 0.0.0.255 log
R1(config-ext-nacl)# 30 deny   ip 192.168.30.0 0.0.0.255 192.168.10.0 0.0.0.255 log
R1(config-ext-nacl)# 40 permit ip 192.168.30.0 0.0.0.255 any
R1(config)# interface gigabitEthernet 0/2
R1(config-if)# ip access-group CONVIDADOS-IN in
```
4. Teste conforme a matriz e confira os contadores: `show access-lists`, `show ip interface g0/0 | include access list`.

**Parte B: firewall stateful no Linux (nftables)**
5. Em uma VM que hospeda um servidor web e SSH:
```text
table inet filtro {
  chain entrada {
    type filter hook input priority 0; policy drop;
    ct state established,related accept
    ct state invalid drop
    iif "lo" accept
    ip protocol icmp icmp type echo-request limit rate 5/second accept
    ip saddr 192.168.10.0/24 tcp dport 22 accept
    tcp dport { 80, 443 } accept
    log prefix "NFT-DROP: " limit rate 3/minute
  }
}
```
6. Carregue com `sudo nft -f /etc/nftables.conf`, liste com `sudo nft list ruleset` e teste de fora (`nc -zv IP 22`).

## Exemplo prático
> [!example] Resultado esperado
> **Matriz de testes (parte A):**
>
> | Origem → Destino | Teste | Esperado |
> |---|---|---|
> | Usuário → web 10.0.0.10 | `curl https://10.0.0.10` / acesso à página (porta 443) | **Permitido** |
> | Usuário → DNS 10.0.0.53 | consulta/`nslookup` | **Permitido** |
> | Usuário → servidor (outra porta, ex. 22) | `telnet 10.0.0.10 22` | **Bloqueado** (regra 40) |
> | Usuário → Internet | `ping 198.51.100.1` | **Permitido** (regra 50) |
> | Convidado → servidores / usuários | `ping 10.0.0.10`, `ping 192.168.10.11` | **Bloqueado** |
> | Convidado → Internet | `ping 198.51.100.1` | **Permitido** |
>
> `show access-lists` mostra contadores `(n matches)` crescendo na regra de `deny` quando se tenta acessar o que é proibido. Na parte B, o `nft list ruleset` exibe os contadores e a tentativa de acessar uma porta não liberada aparece no log com o prefixo `NFT-DROP`.

## Boas práticas
- Coloque ACLs estendidas **perto da origem**, nomeadas e com números de sequência.
- Termine com `deny ... log` para registrar tentativas e analise os logs.
- Teste a política com a matriz antes e depois; salve a configuração e mantenha acesso de console.
- Use *default deny* no firewall do host.

## Erros comuns
> [!warning] Troubleshooting do laboratório
> - **Nada funciona após a ACL:** o `deny` implícito bloqueia tráfego necessário (DHCP, ICMP). Adicione as exceções (ex.: DHCP dos convidados).
> - **ACL sem efeito:** aplicada na direção errada (`in` × `out`) ou na interface errada; confira `show ip interface`.
> - **Máscara em vez de wildcard:** use `0.0.0.255`, não `255.255.255.0`.
> - **Ordem:** um `permit ip any any` antes dos `deny` anula as negações.
> - **No nftables:** esquecer `ct state established,related` e quebrar respostas; esquecer o IPv6 (use `table inet`).

> [!question] Desafio extra
> 1. Crie uma **DMZ**: coloque o servidor web em `172.16.10.0/24` e permita apenas 443 de fora e nenhum acesso da DMZ à rede de usuários (ver [[DMZ]]).
> 2. Escreva a ACL **IPv6** equivalente (`ipv6 access-list` e `ipv6 traffic-filter`).
> 3. Use a palavra-chave `established` para permitir respostas TCP na ACL e discuta sua limitação em relação a um firewall stateful.
> 4. Limite o acesso SSH ao router com `access-class` na VTY.

## Referências para aprofundar
- Cisco: *IP Access Control Lists*; documentação do nftables; NIST SP 800-41.
- Notas [[ACLs]] e [[Firewalls]].

## Veja também
[[ACLs]] · [[Firewalls]] · [[DMZ]] · [[Segmentacao e Zero Trust]] · [[_MOC - Laboratorios Praticos]]

