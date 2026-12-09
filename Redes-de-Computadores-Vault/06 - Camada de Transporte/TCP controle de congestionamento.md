---
titulo: "TCP: controle de congestionamento"
aliases:
  - "Slow start"
  - "Congestion avoidance"
  - "AIMD"
  - "CUBIC"
  - "BBR"
  - "Controle de congestionamento"
tags:
  - "redesdecomputadores"
  - "tcp"
tipo: "protocolo"
nivel: "avancado"
criado: "2026-11-19"
relacionados:
  - "[[TCP sequencia ACK e janela deslizante]]"
  - "[[TCP cabecalho]]"
  - "[[TCP vs UDP]]"
  - "[[_MOC - Camada de Transporte]]"
---

# TCP: controle de congestionamento

## Resumo
Se todos os hosts enviassem o máximo que pudessem, os routers entrariam em colapso por congestionamento. O TCP evita isso **inferindo congestionamento pela perda de pacotes** (ou por atraso, no BBR) e ajustando sua **janela de congestionamento (cwnd)**. As fases clássicas, definidas na RFC 5681, são **slow start**, **congestion avoidance** e **recuperação rápida**.

## Conceitos-chave
- **cwnd:** quantidade de dados que o remetente pode ter em voo; medida em MSS.
- **ssthresh:** limiar entre slow start e congestion avoidance.
- **Slow start:** cwnd começa pequena (10 MSS, RFC 6928) e **dobra a cada RTT** (aumenta 1 MSS por ACK).
- **Congestion avoidance (AIMD):** aumento **aditivo** de 1 MSS por RTT; redução **multiplicativa** (÷2) ao perder pacote.
- **Fast retransmit / fast recovery (Reno):** com 3 ACKs duplicados, `ssthresh = cwnd/2` e `cwnd = ssthresh (+3)`, sem voltar ao início.
- **Timeout:** `ssthresh = cwnd/2` e `cwnd = 1 MSS` (volta ao slow start).
- **Variantes:** Tahoe, Reno, NewReno, **CUBIC** (padrão no Linux), **BBR** (baseado em banda e RTT medidos).
- **ECN (RFC 3168):** roteadores sinalizam congestionamento sem descartar pacotes.

## Como funciona
```mermaid
flowchart TD
  A[Início: cwnd = 10 MSS] --> B[Slow start: dobra por RTT]
  B -->|cwnd chega a ssthresh| C[Congestion avoidance: +1 MSS por RTT]
  B -->|Timeout| D[ssthresh = cwnd/2, cwnd = 1 MSS]
  C -->|3 ACKs duplicados| E[ssthresh = cwnd/2, cwnd = ssthresh]
  C -->|Timeout| D
  D --> B
  E --> C
```

| RTT | cwnd (MSS), ssthresh = 64 | Fase |
|---|---|---|
| 0 | 10 | Slow start |
| 1 | 20 | Slow start |
| 2 | 40 | Slow start |
| 3 | 64 (limitado ao ssthresh) | Fim do slow start |
| 4 | 65 | Congestion avoidance |
| 5 | 66 | Congestion avoidance |

Efeito "dente de serra": a cwnd cresce linearmente até ocorrer perda, cai pela metade e volta a crescer. A vazão média de um fluxo TCP sob perda *p* é aproximada pela fórmula de Mathis: `vazão ≈ 1,22 × MSS / (RTT × √p)`.

## Exemplo prático
> [!example] Cálculos resolvidos
> **Perda por ACKs duplicados:** cwnd = 40 MSS quando chegam 3 ACKs duplicados → `ssthresh = 20`; `cwnd = 20` (Reno infla +3 temporariamente) e segue em congestion avoidance.
>
> **Perda por timeout:** cwnd = 40 → `ssthresh = 20`; `cwnd = 1`. Slow start: 1, 2, 4, 8, 16, 20 (limitada pelo ssthresh), depois +1 por RTT.
>
> **Mathis:** MSS = 1.460 B, RTT = 50 ms, perda p = 0,01% (10⁻⁴). √p = 0,01. Vazão ≈ 1,22 × (1.460 × 8) / (0,05 × 0,01) = 1,22 × 11.680 / 0,0005 ≈ **28,5 Mbps**. Com perda 100 vezes maior (1%), √p = 0,1 e a vazão cai para ≈ **2,85 Mbps**.

```bash
sysctl net.ipv4.tcp_congestion_control          # cubic (padrão no Linux)
sudo sysctl -w net.ipv4.tcp_congestion_control=bbr
```

## Boas práticas
- Em enlaces de alta latência e alta banda, teste CUBIC e BBR.
- Use filas com AQM (fq_codel, CAKE) para reduzir *bufferbloat*.
- Evite perdas por problemas físicos (CRC, duplex): eles reduzem desnecessariamente a cwnd.

## Erros comuns
> [!warning] Cuidado
> - Culpar o TCP por lentidão causada por perda física (cabo ruim, Wi-Fi com interferência).
> - Esquecer que, em Wi-Fi, a perda nem sempre significa congestionamento.
> - Achar que abrir muitas conexões paralelas é neutro: obtém fatia maior da banda e pode prejudicar outros fluxos.

## Referências para aprofundar
- RFC 5681, RFC 6928, RFC 8312 (CUBIC), RFC 3168 (ECN).
- Cardwell et al., *BBR: Congestion-Based Congestion Control*.

## Veja também
[[TCP sequencia ACK e janela deslizante]] · [[TCP cabecalho]] · [[TCP vs UDP]] · [[Desempenho de redes]] · [[_MOC - Camada de Transporte]]

