---
titulo: "Padrões Ethernet"
aliases:
  - "Ethernet"
  - "IEEE 802.3"
  - "10BASE-T"
  - "Gigabit Ethernet"
tags:
  - "redesdecomputadores"
  - "enlace"
tipo: "protocolo"
nivel: "iniciante"
criado: "2026-11-19"
relacionados:
  - "[[Quadro Ethernet]]"
  - "[[Cabeamento UTP fibra e coaxial]]"
  - "[[CSMA-CD]]"
  - "[[_MOC - Camada Fisica e Enlace]]"
---

# Padrões Ethernet

## Resumo
**Ethernet**, padronizada pelo IEEE 802.3, é a tecnologia de LAN cabeada dominante. Ao longo de quatro décadas passou de 10 Mbps em cabo coaxial para 400 Gbps em fibra, mantendo o **mesmo formato de quadro**, o que garante compatibilidade entre gerações.

## Conceitos-chave
- **Nomenclatura:** `<velocidade>BASE-<meio>`; ex.: 1000BASE-T = 1000 Mbps, banda base, par trançado.
- **Half-duplex vs. full-duplex:** em half-duplex usa-se [[CSMA-CD]]; em full-duplex, com switches, não há colisões.
- **Autonegociação:** as duas pontas acordam velocidade e duplex (IEEE 802.3u/ab).
- **Domínio de colisão:** região onde dois quadros podem colidir; um por porta em switches.
- **Camadas:** a Ethernet cobre a **subcamada MAC** e a camada física; a subcamada LLC (802.2) é raramente usada.

## Como funciona
| Padrão | Emenda | Velocidade | Meio e alcance |
|---|---|---|---|
| 10BASE5 / 10BASE2 | 802.3 | 10 Mbps | Coaxial (500 m / 185 m) |
| 10BASE-T | 802.3i | 10 Mbps | UTP Cat3, 100 m |
| 100BASE-TX | 802.3u | 100 Mbps | UTP Cat5, 100 m |
| 1000BASE-T | 802.3ab | 1 Gbps | UTP Cat5e, 100 m |
| 1000BASE-SX / LX | 802.3z | 1 Gbps | Fibra MM 550 m / SM 5 km |
| 2.5G e 5GBASE-T | 802.3bz | 2,5 e 5 Gbps | UTP Cat5e / Cat6 |
| 10GBASE-T | 802.3an | 10 Gbps | UTP Cat6a, 100 m |
| 10GBASE-SR / LR | 802.3ae | 10 Gbps | Fibra MM 300 m / SM 10 km |
| 25G, 40G, 100G | 802.3by, ba | 25 a 100 Gbps | Fibra, DAC |
| 400GBASE | 802.3bs | 400 Gbps | Fibra |

```mermaid
timeline
    title Evolução da Ethernet
    1980 : 10 Mbps em coaxial
    1990 : 10BASE-T em par trançado
    1995 : Fast Ethernet 100 Mbps
    1999 : Gigabit Ethernet
    2002 : 10 Gigabit Ethernet
    2010 : 40G e 100G
    2017 : 200G e 400G
```

Em **Fast Ethernet**, se uma ponta está fixa em 100/full e a outra em autonegociação, a negociação falha e a ponta automática assume **half-duplex**, causando *duplex mismatch*: o link sobe, mas surgem colisões tardias e CRC errors. Em Gigabit sobre cobre, a autonegociação é obrigatória.

## Exemplo prático
```cisco
Switch# show interfaces gigabitEthernet 0/1 status
Port      Name   Status     Vlan  Duplex  Speed  Type
Gi0/1            connected  10    a-full  a-1000 10/100/1000BaseTX

Switch# show interfaces gigabitEthernet 0/1 | include errors
     0 input errors, 0 CRC, 0 frame, 0 overrun, 0 ignored
```
O prefixo `a-` indica valor **autonegociado**. Valores como contagem alta de CRC e *late collisions* apontam para duplex mismatch ou cabo ruim.

## Boas práticas
- Deixe a autonegociação ativada em ambas as pontas, a menos que haja motivo documentado.
- Monitore contadores de erro (CRC, runts, giants, late collisions).
- Use fibra ou DAC para uplinks de 10 Gbps ou mais dentro do datacenter.

## Erros comuns
> [!warning] Cuidado
> - Fixar velocidade em apenas uma ponta.
> - Achar que 1 Gbps "real" é 1.000 Mbps de dados: há overhead (~95% de eficiência com TCP).
> - Misturar transceptores e fibras incompatíveis (SR com monomodo).

## Referências para aprofundar
- IEEE 802.3 e Ethernet Alliance.
- Spurgeon, *Ethernet: The Definitive Guide*.

## Veja também
[[Quadro Ethernet]] · [[CSMA-CD]] · [[Cabeamento UTP fibra e coaxial]] · [[Switches e tabela MAC]] · [[_MOC - Camada Fisica e Enlace]]

