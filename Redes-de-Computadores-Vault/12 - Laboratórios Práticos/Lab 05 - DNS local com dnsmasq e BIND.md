---
titulo: "Lab 05: DNS local com dnsmasq e BIND"
aliases:
  - "Lab 05"
tags:
  - "redesdecomputadores"
  - "laboratorios"
tipo: "laboratorio"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[DNS hierarquia e registros]]"
  - "[[DNS resolucao e cache]]"
  - "[[DHCP como servico de aplicacao]]"
---

# Lab 05: DNS local com dnsmasq e BIND

## Resumo
**Objetivo:** Subir um servidor DNS local que resolve nomes do domínio `lab.local`, faz cache e encaminha o restante a um resolvedor externo; depois, repetir com uma zona autoritativa no BIND.

**Pré-requisitos:** Conhecer [[DNS hierarquia e registros]] e [[DNS resolucao e cache]]; duas VMs ou containers Linux (Ubuntu/Debian) na mesma rede: **servidor** (`192.168.56.10`) e **cliente** (`192.168.56.20`); acesso `sudo`.

**Duração estimada:** 45 a 90 minutos.

## Conceitos-chave
- **Ferramentas:** `dnsmasq` (DNS/DHCP leve), `bind9`, `dig`, `resolvectl`, Wireshark (opcional).
- **Domínio:** `lab.local`. **Registros desejados:** `servidor.lab.local → 192.168.56.10`, `web.lab.local → 192.168.56.30`, `www` como CNAME de `web`.

## Como funciona
### Topologia
```mermaid
graph LR
  C["Cliente 192.168.56.20"] -- "consulta UDP 53" --> S["Servidor DNS 192.168.56.10 (dnsmasq/BIND)"]
  S -- "encaminha o que não é local" --> U["Resolvedor externo 1.1.1.1"]
```

### Passo a passo
**Parte A: dnsmasq**
1. No servidor, instale e libere a porta 53 (o `systemd-resolved` ocupa `127.0.0.53:53`; como o dnsmasq ouvirá em um IP específico, normalmente não há conflito):
```bash
sudo apt update && sudo apt install -y dnsmasq dnsutils
ss -ulpn | grep ':53'
```
2. Crie `/etc/dnsmasq.d/lab.conf`:
```text
listen-address=192.168.56.10
bind-interfaces
domain=lab.local
local=/lab.local/
expand-hosts
address=/servidor.lab.local/192.168.56.10
address=/web.lab.local/192.168.56.30
cname=www.lab.local,web.lab.local
server=1.1.1.1
cache-size=1000
log-queries
```
3. Reinicie e teste no servidor e no cliente:
```bash
sudo systemctl restart dnsmasq && sudo systemctl status dnsmasq --no-pager
dig @192.168.56.10 web.lab.local +short
dig @192.168.56.10 www.lab.local +noall +answer
dig @192.168.56.10 exemplo.com +stats | grep -E "Query time|SERVER"
dig @192.168.56.10 exemplo.com +stats | grep "Query time"    # 2a vez: veio do cache
```
4. No cliente, aponte o DNS para o servidor (`resolvectl dns eth0 192.168.56.10`) e teste `ping web.lab.local`.

**Parte B: BIND (zona autoritativa)**
5. Instale `sudo apt install -y bind9 bind9-utils`; em `/etc/bind/named.conf.local`:
```text
zone "lab.local" { type master; file "/etc/bind/db.lab.local"; };
```
6. Crie `/etc/bind/db.lab.local`:
```text
$TTL 300
@   IN SOA ns1.lab.local. admin.lab.local. ( 2026111801 7200 3600 1209600 300 )
@   IN NS  ns1.lab.local.
@   IN MX  10 mail.lab.local.
ns1 IN A   192.168.56.10
web IN A   192.168.56.30
www IN CNAME web.lab.local.
mail IN A  192.168.56.40
```
7. Valide e recarregue:
```bash
sudo named-checkconf && sudo named-checkzone lab.local /etc/bind/db.lab.local
sudo systemctl restart bind9
dig @192.168.56.10 lab.local MX +short
dig @192.168.56.10 lab.local SOA +short
```

## Exemplo prático
> [!example] Resultado esperado
> - `dig @192.168.56.10 web.lab.local +short` → `192.168.56.30`.
> - `www.lab.local` responde com a linha `www.lab.local. CNAME web.lab.local.` seguida do A de `web`.
> - Consulta a `exemplo.com`: na **primeira vez**, `Query time` de dezenas de ms (foi ao 1.1.1.1); na **segunda**, ≈ **0 a 1 ms** (cache). No log do dnsmasq, a linha `cached` confirma.
> - Em BIND, `named-checkzone` imprime `OK` e a resposta autoritativa traz a flag `aa` (*authoritative answer*) no cabeçalho do `dig`.

## Boas práticas
- Use no mínimo dois servidores DNS em produção e valide a zona com `named-checkzone` antes de recarregar.
- Aumente o **serial** a cada mudança de zona.
- Restrinja a recursão apenas aos clientes autorizados.
- Combine com DHCP para distribuir o DNS (ver [[DHCP como servico de aplicacao]]).

## Erros comuns
> [!warning] Troubleshooting do laboratório
> - **`dnsmasq: failed to create listening socket ... Address already in use`:** outro serviço usa a porta 53. Verifique com `ss -ulpn | grep :53` e use `bind-interfaces` com um IP específico, ou desative o stub do `systemd-resolved` (`DNSStubListener=no`).
> - **Cliente não resolve:** firewall bloqueando UDP/TCP 53 (`sudo ufw allow 53`), IP do servidor errado ou `listen-address` incorreto.
> - **`SERVFAIL`:** erro de sintaxe na zona (`named-checkzone`), falta de ponto final em nomes absolutos.
> - **Resposta antiga:** cache do cliente (`resolvectl flush-caches`) ou TTL ainda não expirou.

> [!question] Desafio extra
> 1. Crie a **zona reversa** (`56.168.192.in-addr.arpa`) e teste com `dig -x 192.168.56.30`.
> 2. Configure **DHCP no dnsmasq** (`dhcp-range=192.168.56.100,192.168.56.150,12h`) para entregar IP e DNS aos clientes.
> 3. Use `dig +trace exemplo.com` e desenhe a cadeia raiz → TLD → autoritativo.
> 4. Capture o tráfego (`udp port 53`) e identifique os campos ID, flags e contagens do cabeçalho DNS.

## Referências para aprofundar
- RFC 1034/1035; manuais `dnsmasq(8)` e do BIND9 (ISC).
- Registro.br e NIC.br: tutoriais sobre DNS.

## Veja também
[[DNS hierarquia e registros]] · [[DNS resolucao e cache]] · [[DHCP como servico de aplicacao]] · [[Comandos de interface e resolucao]] · [[_MOC - Laboratorios Praticos]]

