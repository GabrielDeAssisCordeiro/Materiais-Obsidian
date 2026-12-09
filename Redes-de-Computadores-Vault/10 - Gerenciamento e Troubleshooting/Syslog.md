---
titulo: "Syslog"
aliases:
  - "Syslog"
  - "Logs"
  - "rsyslog"
  - "Severidade"
  - "SIEM"
tags:
  - "redesdecomputadores"
  - "gerenciamento"
tipo: "protocolo"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[NTP]]"
  - "[[SNMP]]"
  - "[[FCAPS e gerenciamento de redes]]"
  - "[[_MOC - Gerenciamento e Troubleshooting]]"
---

# Syslog

## Resumo
O **Syslog** (RFC 5424, que atualiza a RFC 3164) é o padrão para **enviar mensagens de log** de equipamentos e serviços a um **servidor central**. Routers, switches, firewalls e servidores registram eventos (interface caiu, login falhou, configuração alterada); a centralização permite correlacionar eventos, investigar incidentes e cumprir requisitos de auditoria.

## Conceitos-chave
- **Transporte:** UDP 514 (clássico, sem garantia), TCP 514 e **TLS na 6514** (RFC 5425, confiável e cifrado).
- **Facility (origem, 0 a 23):** kern(0), user(1), mail(2), daemon(3), auth(4), syslog(5), local0 a local7 (16 a 23).
- **Severidade (0 a 7):** 0 Emergency, 1 Alert, 2 Critical, 3 Error, 4 Warning, 5 Notice, 6 Informational, 7 Debug.
- **PRI:** `facility × 8 + severidade`, enviado entre `< >`.
- **Mensagem Cisco:** `%FACILIDADE-SEVERIDADE-MNEMÔNICO: texto`, por exemplo `%LINK-3-UPDOWN`.
- **Coletores:** rsyslog, syslog-ng, Graylog, ELK/OpenSearch, Splunk, SIEMs.
- **Timestamp e fuso:** sem NTP e UTC, a correlação entre equipamentos é inviável.

## Como funciona
```mermaid
graph LR
  R[Router] -->|syslog UDP/TCP/TLS| C["Coletor central (rsyslog)"]
  S[Switch] --> C
  F[Firewall] --> C
  C --> A[Armazenamento e busca]
  A --> SIEM[SIEM e alertas]
```

| Nível | Nome | Exemplo |
|---|---|---|
| 0 | Emergency | Sistema inutilizável |
| 1 | Alert | Ação imediata necessária |
| 2 | Critical | Falha crítica (fonte, ASIC) |
| 3 | Error | Erro (interface em err-disable) |
| 4 | Warning | Aviso (CRC alto) |
| 5 | Notice | Evento normal relevante (link up/down) |
| 6 | Informational | Informação (login ok) |
| 7 | Debug | Depuração |

Ao configurar `logging trap 4`, o equipamento envia mensagens de severidade **0 a 4** (a nível escolhido e mais graves).

## Exemplo prático
```text
<189>Nov 18 14:23:11 SW1 %LINK-3-UPDOWN: Interface GigabitEthernet0/5, changed state to down
```
> [!example] Decodificando o PRI
> `<189>`: 189 / 8 = 23 (resto 5) → **facility 23 (local7)** e **severidade 5 (Notice)**. Outra mensagem `<34>`: 34 / 8 = 4 (resto 2) → facility auth (4), severidade **Critical (2)**.

```cisco
Switch(config)# service timestamps log datetime msec localtime show-timezone
Switch(config)# logging host 10.0.0.50
Switch(config)# logging trap informational
Switch(config)# logging source-interface vlan 99
Switch(config)# logging buffered 64000 informational
Switch# show logging
```
```text
# rsyslog (/etc/rsyslog.d/10-rede.conf) no servidor central
module(load="imudp")  input(type="imudp" port="514")
module(load="imtcp")  input(type="imtcp" port="514")
if $fromhost-ip startswith '10.0.' then /var/log/rede/%HOSTNAME%.log
& stop
```

## Boas práticas
- Centralize os logs em um servidor protegido e **sincronize o horário** ([[NTP]]).
- Use TCP ou TLS quando a perda de mensagens for inaceitável; envie para pelo menos um coletor redundante.
- Defina retenção e rotação (`logrotate`) conforme a política e a legislação.
- Crie alertas para eventos críticos (flapping de interface, falhas de login, mudança de configuração).
- Evite o nível *debug* contínuo em produção (sobrecarrega o equipamento).

## Erros comuns
> [!warning] Cuidado
> - Logs só no buffer local do equipamento: somem após reinício ou queda.
> - UDP sem monitoramento: perdas silenciosas durante picos.
> - Horários diferentes entre equipamentos, tornando a linha do tempo irreconstruível.
> - Logs sem controle de acesso: podem conter dados sensíveis.

## Referências para aprofundar
- RFC 5424, RFC 3164, RFC 5425 (syslog sobre TLS).
- Documentação do rsyslog, syslog-ng e Graylog.

## Veja também
[[NTP]] · [[SNMP]] · [[FCAPS e gerenciamento de redes]] · [[Hardening de dispositivos de rede]] · [[_MOC - Gerenciamento e Troubleshooting]]

