---
titulo: "nmap em uso defensivo"
aliases:
  - "nmap"
  - "Varredura de portas"
  - "Inventário de rede"
  - "Auditoria"
tags:
  - "redesdecomputadores"
  - "troubleshooting"
tipo: "protocolo"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[Portas e sockets]]"
  - "[[Firewalls]]"
  - "[[Comandos de interface e resolucao]]"
  - "[[_MOC - Gerenciamento e Troubleshooting]]"
---

# nmap em uso defensivo

## Resumo
O **nmap** é uma ferramenta de código aberto para **descobrir hosts** e **mapear portas e serviços**. Do lado defensivo, é usado para fazer **inventário**, **auditar a superfície de exposição** de sistemas próprios e **validar regras de firewall**. **Use apenas em redes e sistemas que você administra ou tem autorização por escrito para testar**: varreduras não autorizadas podem configurar infração legal.

## Conceitos-chave
- **Descoberta de hosts (ping sweep):** `-sn` identifica quais IPs respondem, sem varrer portas.
- **Estados de porta:** **open** (um serviço aceita conexões), **closed** (acessível, mas sem serviço) e **filtered** (firewall impede saber).
- **Tipos de varredura:** `-sT` (conexão TCP completa, sem privilégio) e `-sS` (SYN, exige root); `-sU` para UDP (lento).
- **Detecção de versão:** `-sV` identifica o serviço e sua versão (útil para achar software desatualizado).
- **NSE (Nmap Scripting Engine):** scripts organizados em categorias; use as seguras (`default`, `safe`) em auditoria.
- **Saídas:** `-oN` (texto), `-oX` (XML), `-oG`, `-oA` (todos). **ndiff** compara varreduras.
- **Temporização:** `-T3` (padrão); evite perfis agressivos em equipamentos frágeis.

## Como funciona
```mermaid
flowchart LR
  A[Autorização e escopo] --> B[Descoberta de hosts -sn]
  B --> C[Varredura de portas -sS ou -sT]
  C --> D[Versões -sV]
  D --> E[Comparar com a linha de base: ndiff]
  E --> F[Corrigir exposições e registrar]
```

Um `-sS` envia SYN: se recebe **SYN+ACK**, a porta está **open**; se recebe **RST**, está **closed**; se não recebe resposta ou recebe ICMP de bloqueio, está **filtered** (ver [[TCP handshake e encerramento de conexao]]).

| Objetivo defensivo | Comando |
|---|---|
| Inventário de ativos | `nmap -sn 192.168.1.0/24` |
| Portas comuns de um servidor | `nmap -sV --top-ports 100 192.168.1.10` |
| Todas as portas TCP | `nmap -p- -sS 192.168.1.10` |
| Verificar regra de firewall | `nmap -Pn -p 22,80,443 203.0.113.10` |
| Auditar UDP críticos | `nmap -sU -p 53,123,161 192.168.1.1` |
| Relatório e comparação | `nmap -oA hoje ...` e `ndiff ontem.xml hoje.xml` |

## Exemplo prático
```text
$ nmap -sV --top-ports 5 192.168.1.10
PORT    STATE    SERVICE  VERSION
22/tcp  open     ssh      OpenSSH 9.2 (protocol 2.0)
80/tcp  open     http     nginx 1.24.0
443/tcp open     ssl/http nginx 1.24.0
445/tcp filtered microsoft-ds
3389/tcp closed  ms-wbt-server
```
> [!example] Interpretação defensiva
> O servidor expõe SSH, HTTP e HTTPS, o esperado. A porta 445 (SMB) aparece **filtered** (firewall protegendo, bom) e RDP está **closed**. Se a 445 estivesse **open** em um servidor web, seria uma exposição a corrigir. Salve o resultado como linha de base e rode semanalmente: o `ndiff` destaca qualquer porta nova.

```bash
sudo nmap -sS -p- --min-rate 500 -oA auditoria-$(date +%F) 192.168.1.10
ndiff auditoria-2026-11-11.xml auditoria-2026-11-18.xml
```

## Boas práticas
- Obtenha **autorização formal** e defina o escopo e a janela de varredura.
- Faça auditorias periódicas e compare com a linha de base; integre ao processo de gestão de vulnerabilidades.
- Use taxas moderadas e varra fora do horário de pico em ambientes sensíveis (impressoras e equipamentos industriais podem travar).
- Faça a varredura **de dentro e de fora** do perímetro para ver o que o firewall realmente expõe.
- Documente e trate os achados (fechar portas, atualizar, restringir).

## Erros comuns
> [!warning] Cuidado
> - Varrer redes de terceiros ou da empresa sem autorização.
> - Confiar em um único resultado: firewalls e *rate limiting* geram falsos "filtered".
> - Esquecer o UDP ao auditar (DNS, NTP, SNMP).
> - Varredura agressiva em dispositivos frágeis (OT/IoT).

## Referências para aprofundar
- nmap.org (documentação oficial, *Nmap Network Scanning*, de Gordon Lyon).
- NIST SP 800-115 (*Technical Guide to Information Security Testing*).

## Veja também
[[Portas e sockets]] · [[Firewalls]] · [[Comandos de interface e resolucao]] · [[Metodologias de troubleshooting]] · [[_MOC - Gerenciamento e Troubleshooting]]

