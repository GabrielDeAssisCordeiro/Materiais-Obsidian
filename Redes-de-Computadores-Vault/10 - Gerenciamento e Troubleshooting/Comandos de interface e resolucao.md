---
titulo: "Comandos de interface e resolução (ip, ss, arp, nslookup, dig)"
aliases:
  - "ip addr"
  - "ipconfig"
  - "netstat"
  - "ss"
  - "arp"
  - "nslookup"
  - "dig"
tags:
  - "redesdecomputadores"
  - "troubleshooting"
tipo: "protocolo"
nivel: "iniciante"
criado: "2026-11-19"
relacionados:
  - "[[Metodologias de troubleshooting]]"
  - "[[ARP]]"
  - "[[DNS resolucao e cache]]"
  - "[[_MOC - Gerenciamento e Troubleshooting]]"
---

# Comandos de interface e resolução (ip, ss, arp, nslookup, dig)

## Resumo
Além de `ping` e `traceroute`, o diagnóstico depende de comandos que mostram **a configuração de rede local**, **as conexões ativas**, **a tabela ARP** e **a resolução de nomes**. Esta nota reúne os equivalentes em Linux e Windows e ensina a interpretá-los.

## Conceitos-chave
- **Configuração IP:** endereço, máscara, gateway e DNS (`ip addr`, `ip route`, `ipconfig /all`).
- **Conexões e portas:** `ss` (Linux; sucessor do `netstat`) e `netstat -ano` (Windows).
- **Tabela ARP/vizinhos:** `ip neigh` / `arp -a`.
- **Resolução de nomes:** `dig` e `nslookup` consultam o DNS diretamente.
- **Tabela de rotas:** `ip route` / `route print` / `netstat -rn`.
- **APIPA (`169.254.x.x`):** o cliente não obteve DHCP.

## Como funciona
| Objetivo | Linux | Windows |
|---|---|---|
| Interfaces e IPs | `ip -br addr` | `ipconfig /all` |
| Rotas | `ip route` | `route print` |
| Gateway padrão | `ip route show default` | `ipconfig` / `route print 0.0.0.0` |
| Vizinhos / ARP | `ip neigh` | `arp -a` |
| Portas em escuta | `ss -tulpn` | `netstat -ano \| findstr LISTENING` |
| Conexões TCP | `ss -tan` | `netstat -ano` |
| DNS | `dig host` / `resolvectl` | `nslookup host` |
| Renovar DHCP | `dhclient -r && dhclient` | `ipconfig /release` e `/renew` |
| Limpar cache DNS | `resolvectl flush-caches` | `ipconfig /flushdns` |

```mermaid
flowchart LR
  A[Sem rede] --> B[ip addr: tem IP válido?]
  B -- Não --> C[DHCP ou configuração manual]
  B -- Sim --> D[ip route: tem gateway?]
  D --> E[ip neigh: ARP do gateway resolvido?]
  E --> F[dig: resolve nomes?]
```

## Exemplo prático
```text
$ ip -br addr
lo      UNKNOWN  127.0.0.1/8
eth0    UP       192.168.1.10/24 fe80::a00:27ff:fe4e:66a1/64

$ ip route
default via 192.168.1.1 dev eth0
192.168.1.0/24 dev eth0 proto kernel scope link src 192.168.1.10

$ ip neigh
192.168.1.1 dev eth0 lladdr 00:1a:2b:3c:4d:5e REACHABLE

$ ss -tan state established
Recv-Q Send-Q Local Address:Port    Peer Address:Port
0      0      192.168.1.10:50001    203.0.113.10:443

$ dig www.exemplo.com A +noall +answer +stats
www.exemplo.com. 300 IN A 203.0.113.10
;; Query time: 18 msec
;; SERVER: 192.168.1.1#53
```
> [!example] Interpretação
> A saída acima mostra IP válido, rota padrão via 192.168.1.1, ARP do gateway **REACHABLE**, uma conexão HTTPS estabelecida e DNS respondendo em 18 ms. Se `ip neigh` mostrasse `FAILED` ou `INCOMPLETE` para o gateway, o problema estaria em camada 1/2. Se o IP fosse `169.254.x.x`, o DHCP falhou.

```bash
dig +short www.exemplo.com @8.8.8.8           # comparar com outro servidor DNS
dig www.exemplo.com MX +short
nslookup -type=any exemplo.com 1.1.1.1
curl -I https://www.exemplo.com                # camada 7: resposta HTTP
```

## Boas práticas
- Verifique primeiro IP, máscara, gateway e DNS: a maioria dos problemas de acesso está aqui.
- Compare a resolução do servidor interno com a de um externo para isolar falhas de DNS.
- Use `ss -s` para resumo de conexões e `ss -tan state time-wait | wc -l` para investigar acúmulos.
- Guarde as saídas (`> arquivo.txt`) para anexar ao chamado.

## Erros comuns
> [!warning] Cuidado
> - Confiar no `ping` por nome para testar DNS e conectividade ao mesmo tempo.
> - Esquecer o cache DNS ao testar mudanças.
> - Ler `netstat` do Windows sem usar `-b`/`tasklist` para identificar o processo (PID).
> - Esquecer que `ipconfig /all` mostra também o servidor DHCP e o tempo de concessão.

## Referências para aprofundar
- Manuais `ip(8)`, `ss(8)`, `dig(1)`; documentação Microsoft de `ipconfig` e `netstat`.
- RFC 1035 (DNS), RFC 826 (ARP).

## Veja também
[[ping e traceroute]] · [[Metodologias de troubleshooting]] · [[ARP]] · [[DNS resolucao e cache]] · [[DHCP]] · [[_MOC - Gerenciamento e Troubleshooting]]

