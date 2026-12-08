---
titulo: "Registradores e contadores"
aliases:
  - "Registrador"
  - "Contador"
  - "Registrador de deslocamento"
  - "Banco de registradores"
tags:
  - "arquiteturadecomputadores"
  - "logica-digital"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Latches e flip-flops]]"
  - "[[Máquinas de estados finitos]]"
  - "[[Multiplexadores e decodificadores]]"
---

# Registradores e contadores

## Definição
- **Registrador**: grupo de $n$ flip-flops D com clock comum que guarda uma palavra de $n$ bits.
- **Contador**: registrador que incrementa (ou decrementa) seu valor a cada pulso de clock.
- **Registrador de deslocamento**: move os bits uma posição por pulso.

## Como funciona
**Registrador com habilitação de escrita (load):** um MUX 2:1 antes de cada flip-flop escolhe entre $D$ (novo valor, se `load=1`) e $Q$ (manter).

**Banco de registradores** (ex.: RISC-V 32 × 32 bits): 2 portas de leitura (MUX 32:1 por bit) e 1 de escrita (decodificador 5:32 + `RegWrite`). Em RISC-V, `x0` é fixo em 0.

```mermaid
flowchart LR
    WD[Dado a escrever] --> R["Registradores x0..x31"]
    WA[Endereço de escrita] --> DEC[Decodificador 5:32] --> R
    RA1[rs1] --> M1[MUX 32:1] --> RD1[Dado 1]
    RA2[rs2] --> M2[MUX 32:1] --> RD2[Dado 2]
    R --> M1
    R --> M2
```

**Contador binário assíncrono (ripple):** flip-flops T com $T=1$; a saída de cada estágio é o clock do seguinte. A frequência de $Q_k$ é $f/2^{k+1}$.

**Contador síncrono:** todos recebem o mesmo clock; $T_k = Q_0Q_1\cdots Q_{k-1}$.

**Deslocamento:** $Q_i^+ = Q_{i-1}$ (entrada serial entra no bit 0). Desloca à esquerda = $\times2$.

## Exemplo resolvido
Contador síncrono de 3 bits, estado inicial $000$:

| Pulso | $Q_2Q_1Q_0$ | Decimal |
|---|---|---|
| 0 | 000 | 0 |
| 1 | 001 | 1 |
| 2 | 010 | 2 |
| 3 | 011 | 3 |
| … | … | … |
| 7 | 111 | 7 |
| 8 | 000 | 0 |

Contador módulo 8 ($2^3$). Divisor de frequência: com clock de $100$ MHz num contador de 4 bits, $Q_3$ oscila a $100/2^{4} = 6{,}25$ MHz.

**Módulo 10:** contador de 4 bits que reinicia ao detectar $1010$ (decimal 10) → conta de 0 a 9.

Deslocamento: `1011` com entrada serial 0 → `0110` (desloca à esquerda, perde o MSB).

## Erros comuns
> [!warning] Cuidado
> - Esquecer o *enable*: sem ele, o registrador reescreve a cada clock.
> - Em contadores assíncronos, o atraso acumula (estados transitórios incorretos).
> - Confundir contagem módulo $2^n$ com módulo arbitrário.

## Dicas de prova
> [!question] Como cai
> "Quantos flip-flops para contar até 1000?" → $\lceil\log_2 1000\rceil = 10$.

## Resumo
Registrador = $n$ FFs + enable; contador = registrador + incremento; banco de registradores = decodificador de escrita + MUXes de leitura.

↩ [[MOC 03 - Lógica Digital]] · Próximo: [[Máquinas de estados finitos]]
