---
titulo: "Firewalls: stateless, stateful e NGFW"
aliases:
  - "Firewall"
  - "Stateful"
  - "Stateless"
  - "NGFW"
  - "WAF"
  - "nftables"
tags:
  - "redesdecomputadores"
  - "seguranca"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[ACLs]]"
  - "[[DMZ]]"
  - "[[Principios de seguranca CIA e ameacas]]"
  - "[[_MOC - Seguranca de Redes]]"
---

# Firewalls: stateless, stateful e NGFW

## Resumo
O **firewall** controla o tráfego entre redes de **níveis de confiança diferentes**, permitindo ou bloqueando pacotes conforme regras. Evoluiu de simples filtros de pacotes (**stateless**) para firewalls com **memória de conexões** (**stateful**) e, depois, para os **NGFW** (*Next-Generation Firewall*), que identificam aplicações e usuários e integram IPS e inspeção TLS.

## Conceitos-chave
- **Stateless (filtro de pacotes):** avalia cada pacote isoladamente (IP, porta, protocolo, flags). Rápido e simples, mas exige regras explícitas para o tráfego de retorno. É o princípio das ACLs.
- **Stateful:** mantém uma **tabela de conexões** (5-tupla + estado TCP). O tráfego de retorno de uma conexão iniciada por dentro é permitido automaticamente.
- **Proxy / gateway de aplicação:** termina a conexão e inspeciona o protocolo (HTTP, FTP), reconstruindo-a para o destino.
- **NGFW:** inspeção profunda (DPI), identificação de **aplicações** independente de porta, **identidade de usuário**, IPS, filtro de URL, antimalware e inteligência de ameaças.
- **WAF (Web Application Firewall):** protege aplicações web contra ataques de camada 7 (ex.: injeção de SQL).
- **Zonas:** *inside* (alta confiança), *outside* (Internet), **DMZ**; as políticas são definidas **entre zonas**.
- **Regras:** avaliadas **em ordem**, a primeira correspondência vence; ao final, **negação implícita** (*default deny*).

## Como funciona
```mermaid
flowchart LR
  P[Pacote] --> T{Está na tabela de conexões?}
  T -- Sim: established --> OK[Permite]
  T -- Não --> R{Alguma regra permite?}
  R -- Sim --> N[Cria entrada na tabela e permite]
  R -- Não --> D[Descarta e registra]
```

| Característica | Stateless | Stateful | NGFW |
|---|---|---|---|
| Entende conexões | Não | Sim | Sim |
| Camadas | 3 e 4 | 3 e 4 | 3 a 7 |
| Identifica aplicações | Não | Não | Sim |
| Desempenho | Muito alto | Alto | Moderado (inspeção profunda) |
| Exemplos | ACL em router | iptables/nftables, pfSense | Palo Alto, Fortinet, Check Point, Cisco FTD |

**Exemplo de tabela de estados (conceitual):**

| Protocolo | Origem:porta | Destino:porta | Estado |
|---|---|---|---|
| TCP | 192.168.1.10:50001 | 203.0.113.10:443 | ESTABLISHED |
| UDP | 192.168.1.10:53211 | 8.8.8.8:53 | NEW (timeout curto) |

## Exemplo prático
```text
# nftables: servidor com política "default deny" na entrada
table inet filtro {
  chain entrada {
    type filter hook input priority 0; policy drop;
    ct state established,related accept
    ct state invalid drop
    iif "lo" accept
    ip protocol icmp icmp type { echo-request, destination-unreachable, time-exceeded } accept
    tcp dport 22 ip saddr 192.168.1.0/24 accept     # SSH só da rede de administração
    tcp dport { 80, 443 } accept
  }
}
```
```bash
sudo nft list ruleset
sudo conntrack -L | head          # tabela de conexões
sudo ufw status verbose           # alternativa simplificada no Ubuntu
```
> [!example] Por que o stateful é mais simples
> Com filtro **stateless**, para permitir que 192.168.1.10 navegue na Web, é preciso uma regra de saída (TCP destino 443) **e** uma de entrada (TCP origem 443 para portas altas), o que abre brechas. Com **stateful**, basta a regra de saída: a resposta é aceita automaticamente por pertencer a uma conexão conhecida.

## Boas práticas
- Adote **default deny** e libere só o necessário (menor privilégio), documentando cada regra e seu responsável.
- Revise regras periodicamente: remova regras obsoletas, redundantes e "any-any".
- Registre (log) negações relevantes e envie ao SIEM; sincronize o horário (NTP).
- Use alta disponibilidade (par ativo/standby) e teste o *failover*.
- Mantenha o firmware atualizado e restrinja a administração do firewall.

## Erros comuns
> [!warning] Cuidado
> - Regra "permit any any" provisória que se torna permanente.
> - Ordem errada das regras (uma regra geral antes da específica).
> - Achar que o firewall protege contra tudo: tráfego **permitido** (como HTTPS) ainda pode transportar ameaças.
> - Bloquear todo ICMP e quebrar o PMTUD.
> - Esquecer o tráfego IPv6 (regras só para IPv4).

## Referências para aprofundar
- NIST SP 800-41 r1 (*Guidelines on Firewalls and Firewall Policy*).
- Documentação de nftables, pfSense e dos fabricantes.

## Veja também
[[ACLs]] · [[DMZ]] · [[Principios de seguranca CIA e ameacas]] · [[NAT e PAT e enderecos privados]] · [[_MOC - Seguranca de Redes]]

