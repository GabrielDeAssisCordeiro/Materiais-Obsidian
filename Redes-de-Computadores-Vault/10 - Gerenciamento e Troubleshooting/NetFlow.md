---
titulo: "NetFlow"
aliases:
  - "NetFlow"
  - "IPFIX"
  - "sFlow"
  - "Fluxos de rede"
  - "Top talkers"
tags:
  - "redesdecomputadores"
  - "gerenciamento"
tipo: "protocolo"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[FCAPS e gerenciamento de redes]]"
  - "[[Desempenho de redes]]"
  - "[[SNMP]]"
  - "[[_MOC - Gerenciamento e Troubleshooting]]"
---

# NetFlow

## Resumo
O **NetFlow** (criado pela Cisco) e seu padrão IETF sucessor, o **IPFIX** (RFC 7011), resumem o tráfego em **fluxos**: conjuntos de pacotes com as mesmas características (origem, destino, portas, protocolo) em um intervalo de tempo. Em vez de guardar cada pacote, o roteador exporta **registros de fluxo** com contagens de bytes e pacotes. Responde a perguntas como "**quem** está usando a banda, **para onde** e **com qual aplicação**", sem capturar o conteúdo.

## Conceitos-chave
- **Fluxo:** definido por uma chave, tipicamente **IP de origem, IP de destino, porta de origem, porta de destino, protocolo, ToS e interface de entrada**.
- **Exporter:** equipamento que cria e envia os registros (router, switch, firewall).
- **Collector e analyzer:** recebem, armazenam e exibem (nfdump, ntopng, Elastiflow, PRTG, Kentik).
- **Versões:** v5 (formato fixo, IPv4), **v9** (baseada em modelos/templates, suporta IPv6) e **IPFIX** (UDP 4739, extensível).
- **sFlow:** alternativa baseada em **amostragem** de pacotes e de contadores.
- **Amostragem (sampling):** analisa 1 a cada *N* pacotes para reduzir carga; os totais são multiplicados por *N*.
- **Timeouts:** *active* (fluxos longos são exportados periodicamente) e *inactive* (fluxo encerrado).
- **Diferença para SNMP:** o SNMP mostra **quanto** passou em uma interface; o NetFlow mostra **de quem para quem**.

## Como funciona
```mermaid
graph LR
  R["Router (exporter)"] -- "registros de fluxo UDP 2055 ou 4739" --> C[Coletor]
  C --> DB[(Armazenamento)]
  DB --> G[Painéis: top talkers, aplicações, alertas]
```

| Campo do registro | Exemplo |
|---|---|
| Origem | 192.168.10.25:51512 |
| Destino | 203.0.113.10:443 |
| Protocolo | TCP (6) |
| Pacotes / Bytes | 52.400 / 1.000.000.000 |
| Início / Fim | 14:00:00 / 14:01:40 |
| Interface | Gi0/0 |

Usos: **planejamento de capacidade**, **identificação de aplicações** que consomem banda, **detecção de anomalias** (varreduras, ataques de volume, exfiltração), **forense** e cobrança por uso.

## Exemplo prático
> [!example] Cálculos com fluxos
> **Taxa média de um fluxo:** 1 GB (1.000.000.000 bytes) em 100 s → 8 × 10⁹ bits / 100 s = **80 Mbps**.
> **Amostragem 1:100:** se o coletor registra 5.000 pacotes amostrados de um fluxo, o total estimado é 5.000 × 100 = **500.000 pacotes**.
> **Volume de dados exportados:** registros v5 têm 48 bytes. Com 1.000 fluxos por segundo: 48 × 1.000 = 48 KB/s ≈ **4,1 GB por dia** (48.000 × 86.400 s).

```cisco
! NetFlow flexível (Cisco IOS-XE)
flow exporter COLETOR
 destination 10.0.0.60
 transport udp 2055
 export-protocol netflow-v9
flow record REG-IPV4
 match ipv4 source address
 match ipv4 destination address
 match transport source-port
 match transport destination-port
 match ipv4 protocol
 collect counter bytes
 collect counter packets
flow monitor MON-IPV4
 exporter COLETOR
 record REG-IPV4
interface gigabitEthernet 0/0
 ip flow monitor MON-IPV4 input
```
```bash
nfdump -R /var/cache/nfdump -s srcip/bytes -n 10     # top 10 origens por volume
```

## Boas práticas
- Exporte na **borda** e nos pontos de agregação; em links muito rápidos, use amostragem.
- Envie para mais de um coletor e proteja o coletor (contém o mapa do tráfego da empresa).
- Retenha os dados conforme a política e o espaço disponível (agregue com o tempo).
- Combine com SNMP (capacidade), syslog (eventos) e capturas pontuais (conteúdo).

## Erros comuns
> [!warning] Cuidado
> - Esperar ver o **conteúdo** das comunicações: o NetFlow mostra metadados.
> - Esquecer de multiplicar pela taxa de amostragem.
> - Habilitar em todas as interfaces (sobrecarga na CPU/ASIC): escolha o ponto e a direção (*input*/*output*).
> - Fluxos assimétricos: contar só um sentido subestima o tráfego.

## Referências para aprofundar
- RFC 3954 (NetFlow v9), RFC 7011 (IPFIX), RFC 3176 (sFlow).
- Documentação de nfdump, ntopng e Cisco Flexible NetFlow.

## Veja também
[[FCAPS e gerenciamento de redes]] · [[Desempenho de redes]] · [[SNMP]] · [[Syslog]] · [[_MOC - Gerenciamento e Troubleshooting]]

