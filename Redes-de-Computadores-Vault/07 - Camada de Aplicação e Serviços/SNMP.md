---
titulo: "SNMP"
aliases:
  - "SNMP"
  - "Simple Network Management Protocol"
  - "MIB"
  - "OID"
  - "Trap"
tags:
  - "redesdecomputadores"
  - "gerenciamento"
tipo: "protocolo"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[UDP]]"
  - "[[NTP]]"
  - "[[SSH e Telnet]]"
  - "[[_MOC - Camada de Aplicacao e Servicos]]"
---

# SNMP

## Resumo
O **SNMP** (*Simple Network Management Protocol*) permite monitorar e configurar dispositivos de rede (switches, routers, servidores, impressoras, no-breaks) de forma padronizada. Um **gerente** (NMS) consulta **agentes** instalados nos equipamentos, que expõem variáveis organizadas em uma **MIB**. Usa **UDP**: porta **161** (consultas) e **162** (traps).

## Conceitos-chave
- **NMS (gerente):** sistema de monitoramento (Zabbix, LibreNMS, PRTG). **Agente:** software no dispositivo.
- **MIB (Management Information Base):** hierarquia de objetos. **OID:** identificador numérico de cada objeto, por exemplo `1.3.6.1.2.1.1.5.0` = `sysName`.
- **Operações:** `GET`, `GETNEXT`, `GETBULK` (v2c/v3), `SET`, **`TRAP`** (alerta não confirmado, enviado pelo agente) e **`INFORM`** (alerta confirmado).
- **Versões:** **v1** (obsoleta), **v2c** (community string em texto claro) e **v3** (RFC 3411-3418: autenticação e criptografia).
- **Níveis do v3:** `noAuthNoPriv`, `authNoPriv`, **`authPriv`** (autentica e cifra).
- **Contadores:** `Counter32` reinicia ao chegar a 2³² − 1; use `Counter64` (ifHC*) em links rápidos.

## Como funciona
```mermaid
sequenceDiagram
    participant N as NMS
    participant A as Agente (switch)
    N->>A: GET 1.3.6.1.2.1.2.2.1.10.1 (ifInOctets) UDP 161
    A-->>N: Valor 1.250.000.000
    A-->>N: TRAP linkDown (UDP 162)
```

OIDs úteis:

| OID | Objeto | Significado |
|---|---|---|
| 1.3.6.1.2.1.1.1.0 | sysDescr | Descrição do equipamento |
| 1.3.6.1.2.1.1.3.0 | sysUpTime | Tempo ligado |
| 1.3.6.1.2.1.1.5.0 | sysName | Nome (hostname) |
| 1.3.6.1.2.1.2.2.1.10 | ifInOctets | Bytes recebidos por interface |
| 1.3.6.1.2.1.31.1.1.1.6 | ifHCInOctets | Idem, 64 bits |

## Exemplo prático
> [!example] Utilização de um enlace
> Em 60 s, o contador `ifHCInOctets` de uma interface de 100 Mbps cresceu 75.000.000 bytes.
> - Bits = 75.000.000 × 8 = 600.000.000.
> - Taxa = 600.000.000 / 60 = 10.000.000 bps = **10 Mbps**.
> - Utilização = 10 / 100 = **10%**.
>
> **Por que usar 64 bits:** um contador de 32 bits dá a volta após 4,29 GB; em 1 Gbps (125 MB/s) isso ocorre em ≈ 34 s, o que invalida a medição se a coleta for mais espaçada.

```bash
snmpwalk -v3 -l authPriv -u monitor -a SHA -A 'SenhaAuth!' -x AES -X 'SenhaPriv!' 192.168.1.1 1.3.6.1.2.1.1
snmpget  -v2c -c publico 192.168.1.1 1.3.6.1.2.1.1.5.0
```
```cisco
Switch(config)# snmp-server group MONITOR v3 priv
Switch(config)# snmp-server user monitor MONITOR v3 auth sha SenhaAuth! priv aes 128 SenhaPriv!
Switch(config)# snmp-server host 192.168.1.50 version 3 priv monitor
Switch(config)# snmp-server enable traps
```

## Boas práticas
- Use **SNMPv3 authPriv**; se precisar de v2c, troque a community padrão (`public`/`private`) e restrinja por ACL.
- Prefira **somente leitura**; evite `SET` em produção.
- Defina `sysContact` e `sysLocation`; consulte intervalos de polling (1 a 5 min) conforme a necessidade.
- Combine SNMP com syslog e NetFlow (ver pasta de gerenciamento).

## Erros comuns
> [!warning] Cuidado
> - Communities `public` e `private` em produção: exposição total de informações (ou controle do dispositivo).
> - Usar contadores de 32 bits em links rápidos.
> - Liberar a porta 161 para a Internet.
> - Esquecer a diferença: `TRAP` é do agente para o gerente; `GET` é do gerente para o agente.

## Referências para aprofundar
- RFC 3411 a 3418 (SNMPv3), RFC 1213 (MIB-II), RFC 2863 (IF-MIB).
- Net-SNMP, LibreNMS e documentação Zabbix.

## Veja também
[[UDP]] · [[NTP]] · [[SSH e Telnet]] · [[Portas e sockets]] · [[_MOC - Camada de Aplicacao e Servicos]]

