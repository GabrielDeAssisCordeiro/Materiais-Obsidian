---
titulo: "Fragmentação e MTU"
aliases:
  - "MTU"
  - "MSS"
  - "Fragmentação IP"
  - "PMTUD"
  - "Path MTU Discovery"
tags:
  - "redesdecomputadores"
  - "ip"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[IPv4 cabecalho]]"
  - "[[ICMP]]"
  - "[[Quadro Ethernet]]"
  - "[[_MOC - Camada de Rede e Enderecamento]]"
---

# Fragmentação e MTU

## Resumo
Cada tecnologia de enlace impõe um **MTU** (*Maximum Transmission Unit*): o maior payload que cabe em um quadro (1.500 bytes em Ethernet). Quando um datagrama IPv4 maior que o MTU precisa atravessar o enlace, o router pode **fragmentá-lo**; o destino **remonta** os pedaços. Como a fragmentação é custosa e frágil, o recomendado é evitá-la com **PMTUD** e ajuste do **MSS** do TCP.

## Conceitos-chave
- **MTU:** tamanho máximo do pacote IP (cabeçalho incluso) em um enlace. Ethernet = 1.500; PPPoE = 1.492; jumbo ≈ 9.000.
- **MSS (Maximum Segment Size):** maior quantidade de dados TCP por segmento (MTU − 20 IP − 20 TCP = 1.460 em Ethernet).
- **Campos IPv4 de fragmentação:** Identification (igual em todos os fragmentos), flag **MF** (mais fragmentos), flag **DF** (não fragmentar) e **Fragment Offset** (em unidades de 8 bytes).
- **PMTUD (RFC 1191):** a origem envia com DF=1; se algum router não puder encaminhar, responde com ICMP "Fragmentation Needed" informando o MTU.
- **IPv6:** routers **nunca** fragmentam; a origem usa PMTUD e o ICMPv6 *Packet Too Big*.

## Como funciona
Ao fragmentar, cada fragmento recebe um cabeçalho IP próprio; os dados de cada um (exceto o último) devem ser **múltiplos de 8 bytes**. Apenas o destino final remonta. Perder um fragmento significa perder o datagrama inteiro.

```mermaid
flowchart LR
  O["Datagrama 4.000 B (20 + 3.980)"] --> R[Router MTU 1500]
  R --> F1["Frag 1: 1.500 B, offset 0, MF=1"]
  R --> F2["Frag 2: 1.500 B, offset 185, MF=1"]
  R --> F3["Frag 3: 1.040 B, offset 370, MF=0"]
```

| Fragmento | Dados | Tamanho total | Offset | MF |
|---|---|---|---|---|
| 1 | 1.480 B | 1.500 | 0 | 1 |
| 2 | 1.480 B | 1.500 | 185 | 1 |
| 3 | 1.020 B | 1.040 | 370 | 0 |

## Exemplo prático
> [!example] Cálculo resolvido
> Datagrama de 4.000 bytes (20 de cabeçalho + 3.980 de dados) em enlace de MTU 1.500.
> 1. Dados por fragmento: 1.500 − 20 = 1.480 (divisível por 8: 1.480 / 8 = 185 ✓).
> 2. Fragmento 1: 1.480 B; fragmento 2: 1.480 B; restam 3.980 − 2.960 = **1.020 B** no fragmento 3.
> 3. Offsets: 0, 1.480 / 8 = **185**, 2.960 / 8 = **370**.
> 4. Tamanhos totais: 1.500, 1.500 e 1.020 + 20 = **1.040**.
> 5. Conferência: 1.480 + 1.480 + 1.020 = 3.980 ✓.

```bash
# Descobrir o MTU do caminho (DF ligado)
ping -M do -s 1472 8.8.8.8      # Linux: 1472 + 28 = 1500
ping -f -l 1472 8.8.8.8         # Windows
```
Se `1472` funcionar e `1473` falhar, o MTU do caminho é 1.500. Com VPN ou túnel PPPoE, valores menores são comuns.

## Boas práticas
- Faça **MSS clamping** em túneis e VPNs (`tcp adjust-mss`).
- Padronize o MTU de ponta a ponta; com jumbo frames, em toda a rede de armazenamento.
- Permita ICMP "Fragmentation Needed" e "Packet Too Big" nos firewalls.

## Erros comuns
> [!warning] Cuidado
> - **PMTUD black hole:** ICMP bloqueado, conexões estabelecem mas "travam" ao transferir dados grandes.
> - Esquecer o overhead de VPN/VXLAN/GRE ao calcular o MTU efetivo.
> - Fragmentação em excesso gera ataques e sobrecarga de remontagem.

## Referências para aprofundar
- RFC 791, RFC 1191, RFC 8201 (PMTUD para IPv6), RFC 4821.
- RFC 8900 (fragmentação IP considerada frágil).

## Veja também
[[IPv4 cabecalho]] · [[ICMP]] · [[Quadro Ethernet]] · [[IPv6 formato e tipos de endereco]] · [[_MOC - Camada de Rede e Enderecamento]]

