---
titulo: "IDS e IPS"
aliases:
  - "IDS"
  - "IPS"
  - "Snort"
  - "Suricata"
  - "Zeek"
  - "Detecção de intrusão"
tags:
  - "redesdecomputadores"
  - "seguranca"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[Firewalls]]"
  - "[[Segmentacao e Zero Trust]]"
  - "[[Principios de seguranca CIA e ameacas]]"
  - "[[_MOC - Seguranca de Redes]]"
---

# IDS e IPS

## Resumo
**IDS** (*Intrusion Detection System*) **detecta** atividades suspeitas e gera alertas; **IPS** (*Intrusion Prevention System*) vai além e **bloqueia** o tráfego malicioso, por estar **em linha** (*inline*) no caminho dos pacotes. Eles complementam o firewall: o firewall decide por endereços e portas; o IDS/IPS inspeciona o **conteúdo e o comportamento** do tráfego permitido.

## Conceitos-chave
- **NIDS/NIPS (rede)** e **HIDS/HIPS (host)**: o primeiro analisa tráfego de rede; o segundo observa logs, arquivos e processos do equipamento.
- **Detecção por assinatura:** compara o tráfego com padrões conhecidos de ataques. Precisa de atualização contínua; não detecta o desconhecido.
- **Detecção por anomalia/comportamento:** aprende o perfil normal e alerta sobre desvios; detecta o novo, mas gera mais falsos positivos.
- **Falso positivo (FP):** alerta sem ameaça real. **Falso negativo (FN):** ameaça não detectada.
- **Posicionamento:** IDS por **SPAN/TAP** (cópia do tráfego, passivo) e IPS em **linha** (risco de afetar a disponibilidade).
- **Ferramentas abertas:** **Snort**, **Suricata** (multithread) e **Zeek** (registros ricos de comportamento).
- **Integração:** alertas seguem para um **SIEM** para correlação e resposta.

## Como funciona
```mermaid
graph LR
  I((Internet)) --> FW[Firewall]
  FW --> IPS["IPS em linha (bloqueia)"]
  IPS --> SW[Switch core]
  SW -. espelhamento SPAN/TAP .-> IDS["IDS (alerta)"]
  IDS --> SIEM[SIEM]
  IPS --> SIEM
```

| Aspecto | IDS | IPS |
|---|---|---|
| Posição | Fora do caminho (SPAN/TAP) | Em linha |
| Ação | Alerta | Alerta e bloqueia |
| Impacto na disponibilidade | Nenhum | Pode causar falha/latência |
| Risco de FP | Só incomoda a equipe | Bloqueia tráfego legítimo |
| Uso típico | Visibilidade e forense | Proteção ativa de perímetro |

## Exemplo prático
Regra defensiva de detecção (sintaxe Suricata) para alertar sobre muitas tentativas de conexão SSH vindas de um mesmo IP:

```text
alert tcp any any -> $HOME_NET 22 (msg:"Muitas tentativas de conexao SSH"; flags:S; \
  threshold: type both, track by_src, count 10, seconds 60; \
  classtype:attempted-recon; sid:1000001; rev:1;)
```
```bash
sudo suricata -c /etc/suricata/suricata.yaml -i eth1     # modo IDS em interface espelhada
sudo tail -f /var/log/suricata/fast.log
```
> [!example] O problema da taxa-base
> Suponha que **1%** do tráfego seja malicioso, o sensor detecte **99%** dos ataques (sensibilidade) e erre **1%** do tráfego normal (taxa de FP).
> - Alertas verdadeiros: 0,01 × 0,99 = 0,0099.
> - Alertas falsos: 0,99 × 0,01 = 0,0099.
> - Probabilidade de um alerta ser real = 0,0099 / (0,0099 + 0,0099) = **50%**.
> Mesmo com um sensor "99% preciso", metade dos alertas é falsa. Por isso a **calibragem (tuning)** é indispensável.

## Boas práticas
- Comece em modo **IDS** (só alerta), faça *tuning* e só depois habilite o bloqueio.
- Mantenha as assinaturas atualizadas e ajuste-as ao seu ambiente (desabilite regras irrelevantes).
- Posicione sensores em pontos estratégicos (perímetro, DMZ, núcleo, entre segmentos críticos).
- Integre ao SIEM com playbooks de resposta e revise os falsos positivos regularmente.
- Para tráfego TLS, considere inspeção em pontos autorizados (respeitando privacidade e legislação).

## Erros comuns
> [!warning] Cuidado
> - Colocar o IPS em linha sem *failover* (*fail-open*/*bypass*): se falhar, derruba a rede.
> - Ignorar os alertas por excesso de ruído ("fadiga de alertas").
> - Achar que o IDS enxerga dentro do tráfego cifrado sem inspeção TLS.
> - Espelhar uma porta saturada e perder pacotes (o sensor fica cego).

## Referências para aprofundar
- NIST SP 800-94 (*Guide to IDPS*); documentação de Suricata, Snort e Zeek.
- MITRE ATT&CK (modelo de táticas e técnicas para mapear detecções).

## Veja também
[[Firewalls]] · [[Segmentacao e Zero Trust]] · [[Principios de seguranca CIA e ameacas]] · [[SNMP]] · [[_MOC - Seguranca de Redes]]

