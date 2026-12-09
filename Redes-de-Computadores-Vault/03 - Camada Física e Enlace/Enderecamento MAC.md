---
titulo: "Endereçamento MAC"
aliases:
  - "MAC"
  - "Endereço físico"
  - "OUI"
  - "EUI-48"
tags:
  - "redesdecomputadores"
  - "enlace"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-19"
relacionados:
  - "[[Quadro Ethernet]]"
  - "[[Switches e tabela MAC]]"
  - "[[ARP]]"
  - "[[_MOC - Camada Fisica e Enlace]]"
---

# Endereçamento MAC

## Resumo
O **endereço MAC** (*Media Access Control*) identifica uma interface de rede no enlace local. Tem 48 bits, escritos em hexadecimal (`00:1A:2B:3C:4D:5E`). É usado pela camada de enlace para entregar quadros dentro do mesmo domínio de broadcast; **não** é usado para rotear entre redes.

## Conceitos-chave
- **Estrutura:** 24 bits de **OUI** (identificador do fabricante, atribuído pelo IEEE) + 24 bits específicos da placa.
- **Bit I/G (Individual/Group):** o bit menos significativo do primeiro byte: 0 = unicast; 1 = multicast ou broadcast.
- **Bit U/L (Universal/Local):** o segundo bit menos significativo do primeiro byte: 0 = atribuído pelo fabricante; 1 = administrado localmente.
- **Broadcast:** `ff:ff:ff:ff:ff:ff`, todos os hosts do domínio de broadcast.
- **Multicast IPv4:** `01:00:5e` + 23 bits menos significativos do IP do grupo. **Multicast IPv6:** prefixo `33:33`.
- **Formatos:** `00:1A:2B:3C:4D:5E` (Linux), `00-1A-2B-3C-4D-5E` (Windows), `001a.2b3c.4d5e` (Cisco).

## Como funciona
Um endereço MAC é um identificador **plano**, sem hierarquia de localização: ao mudar de rede, o host mantém o MAC, mas o IP muda. Por isso, os switches precisam **aprender** onde cada MAC está (ver [[Switches e tabela MAC]]).

```mermaid
graph LR
  subgraph MAC 48 bits
    A[OUI 24 bits] --- B[Identificador da NIC 24 bits]
  end
```

Para decodificar o primeiro byte, converta para binário. `00` = 0000 0000: I/G = 0 (unicast) e U/L = 0 (universal). `02` = 0000 0010: U/L = 1 (local, comum em máquinas virtuais e MAC aleatório). `01` = 0000 0001: I/G = 1 (multicast).

## Exemplo prático
> [!example] MAC de multicast OSPF
> O grupo OSPF `224.0.0.5` usa o MAC `01:00:5e:00:00:05`. Cálculo: `01:00:5e` é o prefixo fixo; os 23 bits baixos de `224.0.0.5` são `0.0.5` = `00:00:05`. Resultado: **01:00:5e:00:00:05**.
>
> **Classificação:** `3C:22:FB:10:20:30`: primeiro byte `3C` = 0011 1100. Último bit (I/G) = 0 → unicast. Penúltimo bit (U/L) = 0 → universal.
>
> No Linux: `ip link show` ou `cat /sys/class/net/eth0/address`. No Windows: `ipconfig /all` ou `getmac`.

## Boas práticas
- Use as tabelas OUI do IEEE para identificar o fabricante em auditorias.
- Em diagnósticos, compare os MACs de origem e destino no quadro com os esperados na topologia.
- Documente MACs de equipamentos críticos para uso em port security.

## Erros comuns
> [!warning] Cuidado
> - Achar que MAC é "inalterável": pode ser modificado por software. Dispositivos modernos usam **MAC aleatório** por rede Wi-Fi para privacidade.
> - Dois dispositivos com o mesmo MAC na mesma VLAN causam instabilidade (a tabela do switch "pula" entre portas).
> - Usar MAC como identificação segura: filtragem por MAC é fraca como controle de acesso.

## Referências para aprofundar
- IEEE 802-2014, IEEE Registration Authority (OUI).
- RFC 1112 (multicast IPv4) e RFC 2464 (IPv6 sobre Ethernet).

## Veja também
[[Quadro Ethernet]] · [[Switches e tabela MAC]] · [[ARP]] · [[_MOC - Camada Fisica e Enlace]]

