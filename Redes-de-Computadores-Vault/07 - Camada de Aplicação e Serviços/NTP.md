---
titulo: "NTP"
aliases:
  - "NTP"
  - "Network Time Protocol"
  - "Sincronização de tempo"
  - "chrony"
  - "stratum"
tags:
  - "redesdecomputadores"
  - "aplicacao"
tipo: "protocolo"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[UDP]]"
  - "[[DNS hierarquia e registros]]"
  - "[[SNMP]]"
  - "[[_MOC - Camada de Aplicacao e Servicos]]"
---

# NTP

## Resumo
O **NTP** (*Network Time Protocol*, NTPv4 na RFC 5905) sincroniza os relógios de dispositivos pela rede, com precisão de milissegundos na Internet e microssegundos em redes locais bem projetadas. Usa **UDP porta 123**. Relógios sincronizados são essenciais para **logs correlacionáveis**, certificados TLS, Kerberos, tokens de autenticação (TOTP), backups e transações.

## Conceitos-chave
- **Stratum:** distância até a fonte de referência. **0** = relógio de referência (GPS, atômico); **1** = servidor ligado a ele; **2** sincroniza com o 1, e assim por diante até 15 (16 = não sincronizado).
- **Offset (θ):** diferença entre o relógio local e o do servidor. **Delay (δ):** atraso de ida e volta.
- **Poll:** intervalo entre consultas (adaptativo, de 64 s a 1.024 s ou mais).
- **Slew vs step:** pequenas correções são feitas **gradualmente** (slew) para o relógio não "voltar no tempo"; grandes diferenças podem ser corrigidas de uma vez (step).
- **Pool:** `pool.ntp.br` (Brasil), `pool.ntp.org` (global).
- **NTS (RFC 8915):** autenticação e criptografia para o NTP.
- **PTP (IEEE 1588):** precisão de microssegundos ou menos, usado em telecom e finanças.

## Como funciona
O cliente envia uma requisição com seu horário (T1); o servidor registra o recebimento (T2) e o envio da resposta (T3); o cliente anota a chegada (T4).

```mermaid
sequenceDiagram
    participant C as Cliente
    participant S as Servidor NTP
    C->>S: Requisição (T1 = envio)
    Note over S: T2 = recebimento
    S-->>C: Resposta (T2, T3 = envio)
    Note over C: T4 = recebimento
```

Fórmulas: `offset = ((T2 − T1) + (T3 − T4)) / 2` e `delay = (T4 − T1) − (T3 − T2)`. O cálculo supõe que o caminho de ida e o de volta têm o mesmo atraso.

## Exemplo prático
> [!example] Cálculo resolvido
> T1 = 100,000 s; T2 = 100,150 s; T3 = 100,152 s; T4 = 100,102 s.
> - offset = ((100,150 − 100,000) + (100,152 − 100,102)) / 2 = (0,150 + 0,050) / 2 = **0,100 s**: o relógio do servidor está 100 ms à frente.
> - delay = (100,102 − 100,000) − (100,152 − 100,150) = 0,102 − 0,002 = **0,100 s** (RTT; cada sentido ≈ 50 ms).
> O cliente ajusta seu relógio em +100 ms (de forma gradual ou em passo).

```bash
chronyc sources -v            # fontes e estado (chrony)
chronyc tracking              # offset atual
timedatectl status            # "System clock synchronized: yes"
ntpdate -q pool.ntp.br        # consulta sem ajustar
```
```cisco
Router(config)# ntp server 200.160.0.8
Router(config)# ntp authenticate
Router# show ntp status
Router# show ntp associations
```

## Boas práticas
- Use **pelo menos 3 a 4 fontes** (para detectar uma fonte errada) e defina servidores NTP internos que distribuam o tempo na rede.
- Filtre o acesso (`restrict`/ACL) e use autenticação ou NTS.
- Monitore o offset e alerte quando o dispositivo perder sincronização.
- Padronize o fuso horário e registre logs em UTC.

## Erros comuns
> [!warning] Cuidado
> - **Tempo diferente entre servidores**: logs impossíveis de correlacionar e falhas de Kerberos (tolerância padrão de 5 minutos).
> - Servidor NTP exposto e sem restrição: pode ser usado em ataques de amplificação.
> - Confundir fuso horário com sincronização: o NTP trabalha em UTC.

## Referências para aprofundar
- RFC 5905 (NTPv4), RFC 8915 (NTS), RFC 8633 (boas práticas).
- NTP.br (Observatório Nacional e NIC.br).

## Veja também
[[UDP]] · [[SNMP]] · [[DNS hierarquia e registros]] · [[_MOC - Camada de Aplicacao e Servicos]]

