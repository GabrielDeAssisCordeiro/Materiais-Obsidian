---
titulo: "Desempenho de redes"
aliases:
  - "Largura de banda"
  - "Throughput"
  - "Latência"
  - "Jitter"
  - "Perda de pacotes"
  - "Atrasos"
tags:
  - "redesdecomputadores"
  - "fundamentos"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-19"
relacionados:
  - "[[Comutacao de circuitos e de pacotes]]"
  - "[[Meios de transmissao]]"
  - "[[Encapsulamento - visao geral]]"
  - "[[_MOC - Fundamentos]]"
---

# Desempenho de redes

## Resumo
O desempenho de uma rede é descrito por poucas métricas: **largura de banda**, **throughput**, **latência**, **jitter** e **perda de pacotes**. Entender cada uma, e como se combinam, é essencial para dimensionar e diagnosticar redes.

## Conceitos-chave
- **Largura de banda (bandwidth):** capacidade máxima de um enlace, em bits por segundo (bps, Mbps, Gbps).
- **Throughput:** taxa **efetivamente** alcançada, sempre menor ou igual à largura de banda.
- **Latência (atraso):** tempo para um pacote ir da origem ao destino. **RTT** (round-trip time) é ida e volta.
- **Jitter:** variação da latência entre pacotes. Prejudica voz e vídeo.
- **Perda de pacotes:** percentual de pacotes que não chegam, por congestionamento, erro ou descarte.
- **Goodput:** throughput da aplicação, excluindo cabeçalhos e retransmissões.
- **BDP (Bandwidth-Delay Product):** banda × RTT; volume de dados "em voo" para encher o enlace.

## Como funciona
O atraso total em cada salto é a soma de quatro componentes:

`d_total = d_proc + d_fila + d_trans + d_prop`

| Componente | Origem | Fórmula |
|---|---|---|
| Processamento | Análise de cabeçalho, verificação de erros | Microssegundos |
| Fila | Espera para sair pela interface | Variável com a carga |
| Transmissão | Colocar todos os bits no enlace | L / R (L = bits, R = bps) |
| Propagação | Viagem do sinal pelo meio | d / s (distância / velocidade) |

```mermaid
sequenceDiagram
    participant O as Origem
    participant R as Router
    participant D as Destino
    O->>R: Transmissão (L/R) + propagação
    Note over R: Processamento + fila
    R->>D: Transmissão (L/R) + propagação
```

Atenção: o throughput fim a fim é limitado pelo **gargalo** (o enlace mais lento do caminho). Em TCP, o throughput também depende da janela de congestionamento e do RTT (ver [[Encapsulamento - visao geral]] para a sobrecarga de cabeçalhos).

## Exemplo prático
> [!example] Cálculos resolvidos
> **1. Atraso de transmissão e propagação.** Pacote de 1.500 bytes, enlace de 100 Mbps, 2.000 km de fibra.
> - L = 1.500 × 8 = 12.000 bits
> - d_trans = 12.000 / 100.000.000 = 0,00012 s = **120 µs**
> - d_prop = 2.000.000 m / 2 × 10⁸ m/s = 0,01 s = **10 ms**
> - Total (sem fila e processamento) ≈ 10 ms + 0,12 ms = **10,12 ms**
>
> **2. Tempo de transferência ideal.** Arquivo de 500 MB em enlace de 100 Mbps: 500 × 8 = 4.000 Mb; 4.000 / 100 = **40 s**.
>
> **3. BDP.** Enlace de 100 Mbps com RTT de 20 ms: 100.000.000 × 0,02 = 2.000.000 bits = **250.000 bytes (250 kB)**. A janela do TCP precisa ser de pelo menos esse valor para aproveitar o enlace.
>
> **4. Perda.** 3 pacotes perdidos em 200 enviados: 3 / 200 = **1,5%**.
>
> **5. Jitter.** Atrasos de 20, 22, 25 e 21 ms. Diferenças consecutivas: 2, 3 e 4 ms. Média = (2 + 3 + 4) / 3 = **3 ms**.

## Boas práticas
- Meça com `ping` (latência, perda e jitter aproximado), `iperf3` (throughput) e `traceroute` (onde está o atraso).
- Faça medições em horários diferentes e em mais de um ponto da rede.
- Para voz sobre IP, mire em latência de ida abaixo de 150 ms, jitter abaixo de 30 ms e perda abaixo de 1%.

## Erros comuns
> [!warning] Cuidado
> - Confundir **Mbps** (megabits) com **MB/s** (megabytes): 100 Mbps equivale a no máximo 12,5 MB/s.
> - Chamar de "velocidade da internet" apenas a largura de banda, ignorando latência.
> - Esquecer o gargalo: um link de 10 Gbps não ajuda se o servidor está ligado a 100 Mbps.

## Referências para aprofundar
- Kurose & Ross, seção 1.4 (atraso, perda e vazão).
- RFC 2544 (benchmarking), RFC 7679 e 3393 (atraso e variação).

## Veja também
[[Comutacao de circuitos e de pacotes]] · [[Meios de transmissao]] · [[Encapsulamento - visao geral]] · [[_MOC - Fundamentos]]

