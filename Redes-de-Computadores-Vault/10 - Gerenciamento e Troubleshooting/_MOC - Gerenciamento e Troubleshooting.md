---
titulo: "MOC - Gerenciamento e Troubleshooting"
aliases:
  - "Gerenciamento e Troubleshooting"
tags:
  - "redesdecomputadores"
  - "gerenciamento"
tipo: "moc"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[Metodologias de troubleshooting]]"
  - "[[ping e traceroute]]"
  - "[[Comandos de interface e resolucao]]"
  - "[[nmap em uso defensivo]]"
  - "[[Home]]"
---

# MOC - Gerenciamento e Troubleshooting

## Resumo
Mapa de gerenciamento e troubleshooting: o método de diagnóstico, as ferramentas de linha de comando e de análise de pacotes, a coleta de eventos e métricas, o monitoramento, a documentação e o controle de mudanças.

## Conceitos-chave
Camadas do OSI, baseline, RTT, fluxo, severidade de log, FCAPS, SLA e plano de retorno.

## Como funciona
Ordem de estudo:

1. [[Metodologias de troubleshooting]]: Top-down, bottom-up, divide e conquista
2. [[ping e traceroute]]: Latência, perda e caminho com ICMP
3. [[Comandos de interface e resolucao]]: ip, ss, arp, dig, nslookup e equivalentes
4. [[nmap em uso defensivo]]: Inventário e auditoria de exposição, com autorização
5. [[Wireshark e tcpdump]]: Captura e filtros BPF e de exibição
6. [[Syslog]]: Logs centralizados, facilities e severidades
7. [[NetFlow]]: Fluxos, IPFIX, sFlow e top talkers
8. [[FCAPS e gerenciamento de redes]]: Cinco áreas, disponibilidade, MTBF e MTTR
9. [[Monitoramento com Zabbix Nagios e Grafana]]: Zabbix, Nagios, Prometheus e Grafana
10. [[Documentacao de rede]]: Diagramas, IPAM, inventário e backups
11. [[Gestao de mudancas]]: Processo, plano de retorno e janela

```mermaid
flowchart LR
  A[Metodologia] --> B[ping e traceroute] --> C[Comandos] --> D[nmap] --> E[Wireshark]
  E --> F[Syslog] --> G[NetFlow] --> H[FCAPS] --> I[Monitoramento] --> J[Documentação] --> K[Mudanças]
```

## Exemplo prático
> [!example] Meta
> Diagnosticar, em laboratório, três falhas injetadas (VLAN errada, rota ausente e DNS inválido) usando o método divide e conquista e comprovar a causa com `ping`, `traceroute` e uma captura.

## Boas práticas
- Pratique os comandos sempre em equipamentos próprios ou de laboratório.
- Faça o laboratório de captura de handshake TCP na pasta de laboratórios.
- Marque a semana 8 no [[Roteiro de estudos]].

## Erros comuns
> [!warning] Atenção
> Capturas e varreduras só podem ser feitas em redes sob sua responsabilidade ou autorização.

## Referências para aprofundar
- Odom, *CCNA Official Cert Guide*; Kurose & Ross, cap. 5.7. ITIL 4.

## Veja também
[[Home]] · [[_MOC - Seguranca de Redes]] · [[_MOC - Redes Modernas]]

