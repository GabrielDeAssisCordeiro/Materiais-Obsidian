---
titulo: "Monitoramento com Zabbix, Nagios e Grafana"
aliases:
  - "Zabbix"
  - "Nagios"
  - "Grafana"
  - "Prometheus"
  - "Monitoramento de redes"
  - "LibreNMS"
tags:
  - "redesdecomputadores"
  - "gerenciamento"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[FCAPS e gerenciamento de redes]]"
  - "[[SNMP]]"
  - "[[Syslog]]"
  - "[[_MOC - Gerenciamento e Troubleshooting]]"
---

# Monitoramento com Zabbix, Nagios e Grafana

## Resumo
**Monitorar** é coletar continuamente métricas e estados da infraestrutura, comparar com limites esperados e **alertar** quando algo foge do normal. As ferramentas abertas mais usadas são o **Zabbix** e o **Nagios** (monitoramento e alertas), o **Prometheus** (métricas em séries temporais) e o **Grafana** (painéis de visualização), frequentemente combinados.

## Conceitos-chave
- **Item/métrica:** valor coletado (utilização da interface, latência, temperatura, estado BGP).
- **Trigger/alerta:** condição que dispara um problema (`latência > 100 ms por 5 min`).
- **Métodos de coleta:** **SNMP** (polling e traps), **ICMP** (ping), agentes (Zabbix agent, node_exporter), **APIs** e telemetria.
- **Zabbix:** servidor + banco de dados + interface web; *templates*, descoberta automática, proxies para sites remotos, alertas por e-mail/Telegram/Slack.
- **Nagios:** baseado em **plugins** que retornam códigos de saída: **0 OK, 1 WARNING, 2 CRITICAL, 3 UNKNOWN**.
- **Prometheus:** modelo *pull*: coleta (*scrape*) endpoints `/metrics` dos *exporters* (node_exporter, snmp_exporter, blackbox_exporter); linguagem **PromQL**.
- **Grafana:** painéis e alertas sobre várias fontes (Prometheus, InfluxDB, Zabbix, Elasticsearch).
- **LibreNMS e PRTG:** alternativas voltadas à descoberta de equipamentos de rede.
- **Histerese:** exigir persistência (várias amostras) antes de alarmar, evitando oscilações (*flapping*).

## Como funciona
```mermaid
graph LR
  SW[Switches e routers] -- SNMP --> Z[Zabbix / Prometheus + snmp_exporter]
  SV[Servidores] -- agente --> Z
  WEB[Serviços web] -- blackbox: HTTP e ICMP --> Z
  Z --> G[Grafana: painéis]
  Z --> A[Alertas: e-mail, chat, plantão]
```

| Ferramenta | Foco | Coleta | Ponto forte |
|---|---|---|---|
| Zabbix | Monitoramento completo | SNMP, agente, ICMP, scripts | Templates, descoberta, alertas integrados |
| Nagios | Estado e alertas | Plugins | Ecossistema maduro, simples |
| Prometheus | Métricas e séries temporais | HTTP pull | Consultas poderosas (PromQL), nuvem e containers |
| Grafana | Visualização | Várias fontes | Painéis ricos e alertas |
| LibreNMS | Redes (SNMP) | SNMP | Auto-descoberta de dispositivos |

**Os "quatro sinais de ouro" (golden signals):** latência, tráfego, erros e saturação.

## Exemplo prático
```text
# Nagios: definição de comando e serviço
define command { command_name check_ping_rede
                 command_line  $USER1$/check_ping -H $HOSTADDRESS$ -w 100.0,20% -c 200.0,60% -p 5 }
define service { use generic-service  host_name SW-CORE  service_description PING
                 check_command check_ping_rede }
```
```text
# Prometheus: banda de entrada (bps) de uma interface, média de 5 min
rate(ifHCInOctets{ifName="Gi0/1", instance="sw-core"}[5m]) * 8

# Utilização percentual de um link de 1 Gbps
rate(ifHCInOctets{ifName="Gi0/1"}[5m]) * 8 / 1e9 * 100
```
> [!example] Alerta bem desenhado
> **Condição:** utilização do uplink de 1 Gbps ≥ **80% por 5 minutos consecutivos** (800 Mbps). A persistência de 5 min evita alertas por picos curtos; um segundo alerta de nível crítico, em ≥ 95% por 10 min, aciona o plantão. A descrição inclui o procedimento: *verificar top talkers no NetFlow*.

```text
# Zabbix: trigger de indisponibilidade (3 falhas de ping seguidas)
max(/SW-CORE/icmpping,#3)=0
```

## Boas práticas
- Comece pelo **essencial**: disponibilidade, utilização de links críticos, erros de interface, CPU/memória, temperatura e estado de protocolos (OSPF/BGP).
- Defina **limites com base em *baseline*** e use persistência para reduzir falsos alarmes.
- Cada alerta deve ter **dono, severidade e procedimento**; reveja os que nunca são acionados.
- Proteja o servidor de monitoramento (contém credenciais SNMP) e use SNMPv3.
- Mantenha painéis simples para NOC e detalhados para análise.

## Erros comuns
> [!warning] Cuidado
> - Alertar tudo: o time passa a ignorar (fadiga de alertas).
> - Não monitorar o próprio monitoramento (se o servidor cair, ninguém será avisado).
> - Usar contadores de 32 bits em links rápidos ([[SNMP]]).
> - Limites fixos sem considerar horários (backup noturno gera picos normais).

## Referências para aprofundar
- Documentação oficial de Zabbix (zabbix.com), Nagios, Prometheus e Grafana.
- Beyer et al., *Site Reliability Engineering* (Google), capítulo de monitoramento.

## Veja também
[[FCAPS e gerenciamento de redes]] · [[SNMP]] · [[Syslog]] · [[NetFlow]] · [[_MOC - Gerenciamento e Troubleshooting]]

