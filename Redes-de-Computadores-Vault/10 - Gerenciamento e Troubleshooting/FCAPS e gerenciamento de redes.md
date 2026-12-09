---
titulo: "FCAPS e gerenciamento de redes"
aliases:
  - "FCAPS"
  - "Gerenciamento de redes"
  - "NMS"
  - "Disponibilidade"
  - "MTBF"
  - "MTTR"
tags:
  - "redesdecomputadores"
  - "gerenciamento"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[SNMP]]"
  - "[[Syslog]]"
  - "[[NetFlow]]"
  - "[[_MOC - Gerenciamento e Troubleshooting]]"
---

# FCAPS e gerenciamento de redes

## Resumo
**Gerenciar uma rede** é garantir que ela funcione bem, de forma segura e com custo controlado, durante todo o seu ciclo de vida. O modelo **FCAPS** (ITU-T M.3400, derivado da ISO) organiza essa tarefa em cinco áreas funcionais: **Fault** (falhas), **Configuration** (configuração), **Accounting** (contabilização), **Performance** (desempenho) e **Security** (segurança).

## Conceitos-chave
- **NMS (Network Management System):** plataforma que coleta, correlaciona e exibe dados (Zabbix, LibreNMS, PRTG, SolarWinds).
- **Protocolos de gerência:** [[SNMP]] (consulta e traps), **Syslog** (eventos), **NetFlow/IPFIX** (fluxos), **SSH/CLI**, **NETCONF/RESTCONF** e **telemetria em streaming** (gNMI).
- **Gerência *in-band* vs. *out-of-band*:** a primeira usa a própria rede de produção; a segunda usa um canal dedicado (console, VLAN/rede de gerência), que continua funcionando quando a produção falha.
- **SLA, SLO e SLI:** acordo, objetivo e indicador de nível de serviço.
- **Disponibilidade:** `MTBF / (MTBF + MTTR)`, em que **MTBF** é o tempo médio entre falhas e **MTTR** o tempo médio de reparo.
- **Baseline e capacidade:** conhecer o uso normal para planejar o crescimento.

## Como funciona
| Área FCAPS | Pergunta | Exemplos de atividades e ferramentas |
|---|---|---|
| **F**ault | O que quebrou? | Alarmes, traps SNMP, syslog, ping, correlação de eventos |
| **C**onfiguration | O que está configurado? | Inventário, backup (Oxidized/RANCID), gestão de mudanças |
| **A**ccounting | Quem usou o quê? | NetFlow, cotas, RADIUS accounting, cobrança |
| **P**erformance | Está rápido o bastante? | Utilização, latência, jitter, perda, tendências |
| **S**ecurity | Está protegido? | AAA, logs de acesso, ACLs, auditorias |

```mermaid
graph TD
  D[Dispositivos de rede] -->|SNMP, syslog, NetFlow, telemetria| N[NMS]
  N --> F[Falhas e alertas]
  N --> P[Desempenho e capacidade]
  N --> C[Configuração e inventário]
  N --> S[Segurança e auditoria]
  F --> O[Equipe de operação]
```

## Exemplo prático
> [!example] Disponibilidade e tempo de parada anual
> Um ano tem 8.760 horas.
> - **99,9%** ("três noves"): 0,1% × 8.760 = **8,76 horas** de parada por ano.
> - **99,99%**: 0,01% × 8.760 h = 0,876 h ≈ **52,6 minutos**.
> - **99,999%**: 0,001% × 8.760 h ≈ **5,26 minutos**.
>
> **Disponibilidade por MTBF/MTTR:** MTBF = 2.000 h, MTTR = 4 h → 2.000 / (2.000 + 4) = **99,80%**. Reduzir o MTTR para 1 h eleva a disponibilidade para 2.000 / 2.001 ≈ **99,95%**: **reparar mais rápido** (monitoramento, automação, sobressalentes) vale tanto quanto evitar falhas.
>
> **Disponibilidade em série e paralelo:** dois links independentes de 99% em paralelo: 1 − (0,01 × 0,01) = **99,99%**; em série (os dois necessários): 0,99 × 0,99 = **98,01%**.

## Boas práticas
- Defina **o que monitorar** a partir de serviços críticos, não apenas de equipamentos.
- Mantenha um **inventário** atualizado e ligue-o ao monitoramento.
- Use alertas **acionáveis** (com dono e procedimento) e reduza o ruído.
- Mantenha a **rede de gerência separada**, protegida e com AAA.
- Revise periodicamente SLAs, tendências de capacidade e incidentes recorrentes (gestão de problemas).

## Erros comuns
> [!warning] Cuidado
> - Monitorar só "up/down" e perder degradações (latência, perda, utilização).
> - Alertas em excesso (fadiga) que levam a ignorar eventos importantes.
> - Equipamentos fora do inventário/monitoramento.
> - Confiar só na gerência *in-band*: sem acesso quando a rede cai.

## Referências para aprofundar
- ITU-T M.3400; ITIL 4 (gestão de serviços); Kurose & Ross, cap. 5.7 (gerenciamento de redes).
- Documentação de Zabbix, LibreNMS e Prometheus.

## Veja também
[[SNMP]] · [[Syslog]] · [[NetFlow]] · [[Metodologias de troubleshooting]] · [[_MOC - Gerenciamento e Troubleshooting]]

