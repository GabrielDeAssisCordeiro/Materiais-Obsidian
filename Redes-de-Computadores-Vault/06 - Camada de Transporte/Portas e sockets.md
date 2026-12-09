---
titulo: "Portas e sockets"
aliases:
  - "Portas"
  - "Sockets"
  - "Multiplexação"
  - "Demultiplexação"
  - "5-tupla"
tags:
  - "redesdecomputadores"
  - "transporte"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-19"
relacionados:
  - "[[UDP]]"
  - "[[TCP cabecalho]]"
  - "[[Modelo OSI]]"
  - "[[_MOC - Camada de Transporte]]"
---

# Portas e sockets

## Resumo
O endereço IP identifica um **host**; a camada de transporte identifica o **processo** dentro dele por meio de **portas** (números de 16 bits). A combinação **IP + porta + protocolo** forma um **socket**. Graças a isso, um único computador executa navegador, cliente de e-mail e servidor web ao mesmo tempo, cada um com suas conexões separadas: é a **multiplexação** (na origem) e a **demultiplexação** (no destino).

## Conceitos-chave
- **Porta:** número de 0 a 65535, independente para TCP e UDP.
- **Faixas (IANA):** *well-known* 0 a 1023 (serviços padrão), *registradas* 1024 a 49151 e *dinâmicas/efêmeras* 49152 a 65535 (usadas pelos clientes; o Linux usa por padrão 32768 a 60999).
- **Socket:** ponto de comunicação (`IP:porta`). Uma conexão TCP é identificada pela **5-tupla**: protocolo, IP origem, porta origem, IP destino, porta destino.
- **Servidor:** escuta (`LISTEN`) em porta conhecida. **Cliente:** escolhe porta efêmera.
- **Multiplexação:** reunir dados de vários processos, marcando-os com portas. **Demultiplexação:** entregar cada segmento ao socket correto.

## Como funciona
No UDP, a entrega usa apenas **IP e porta de destino**; no TCP, usa a **4-tupla** (IPs e portas dos dois lados), então dois clientes podem falar com o mesmo servidor na porta 443 sem conflito, pois suas portas de origem diferem.

```mermaid
graph LR
  A["Cliente 1 :50001"] --> S["Servidor :443"]
  B["Cliente 1 :50002"] --> S
  C["Cliente 2 :50001"] --> S
```

Portas conhecidas:

| Porta | Protocolo | Serviço |
|---|---|---|
| 20/21 | TCP | FTP (dados/controle) |
| 22 | TCP | SSH |
| 23 | TCP | Telnet |
| 25 | TCP | SMTP |
| 53 | UDP/TCP | DNS |
| 67/68 | UDP | DHCP |
| 80 | TCP | HTTP |
| 110 | TCP | POP3 |
| 123 | UDP | NTP |
| 143 | TCP | IMAP |
| 161/162 | UDP | SNMP |
| 179 | TCP | BGP |
| 443 | TCP/UDP | HTTPS / QUIC |
| 445 | TCP | SMB |
| 3389 | TCP | RDP |

## Exemplo prático
```bash
# Linux: sockets em escuta e conexões
ss -tulpn          # TCP/UDP em escuta, com processo
ss -tan state established
# Windows
netstat -ano | findstr LISTENING
```
> [!example] Três conexões
> O navegador abre duas abas para `exemplo.com:443` e o cliente de e-mail abre `imap.exemplo.com:993`. As 5-tuplas são distintas: (TCP, 192.168.1.10, 50001, 203.0.113.10, 443), (TCP, 192.168.1.10, 50002, 203.0.113.10, 443) e (TCP, 192.168.1.10, 50003, 198.51.100.5, 993). O sistema operacional usa a 5-tupla para entregar cada segmento ao socket certo.

## Boas práticas
- Exponha apenas as portas necessárias (princípio do menor privilégio) e audite com `ss` e varreduras defensivas.
- Prefira portas padrão para serviços públicos e documente exceções.
- Em firewalls, libere por protocolo **e** porta, não apenas por IP.

## Erros comuns
> [!warning] Cuidado
> - Achar que "porta aberta" é sempre perigosa: o risco depende do serviço que responde nela.
> - Confundir porta TCP 53 com UDP 53 (o DNS usa ambas).
> - Esquecer que o NAT/PAT reescreve as portas de origem.

## Referências para aprofundar
- IANA Service Name and Transport Protocol Port Number Registry.
- RFC 6335 (gestão de portas), RFC 9293.

## Veja também
[[UDP]] · [[TCP cabecalho]] · [[Modelo OSI]] · [[_MOC - Camada de Transporte]]

