---
titulo: "Complemento de dois"
aliases:
  - "Two's complement"
  - "C2"
tags:
  - "arquiteturadecomputadores"
  - "representacao-de-dados"
  - "calculo"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Extensão de sinal e overflow]]"
  - "[[Aritmética binária]]"
  - "[[Sinal e magnitude e complemento de um]]"
---

# Complemento de dois

## Definição
Representação padrão de inteiros com sinal. O bit mais significativo tem **peso negativo**:

$$V = -b_{n-1}\,2^{n-1} + \sum_{i=0}^{n-2} b_i\,2^{i}$$

Faixa em $n$ bits: $-2^{n-1}$ a $2^{n-1}-1$ (um único zero; faixa assimétrica).

## Como funciona
**Negar:** inverter todos os bits e somar 1 ($-x = \sim x + 1$).

| $n$ | Mínimo | Máximo |
|---|---|---|
| 8 | −128 | +127 |
| 16 | −32 768 | +32 767 |
| 32 | −2 147 483 648 | +2 147 483 647 |

Vantagem: o **mesmo somador** serve para números com e sem sinal; subtração = soma com o negado.

```mermaid
flowchart LR
    X[x] --> NOT[Inverter bits] --> ADD1[+1] --> NEG["-x"]
```

## Exemplo resolvido
**Representar −13 em 8 bits:** $13 = 0000\,1101$ → inverter: $1111\,0010$ → $+1$: $1111\,0011$.
Conferência: $-128+64+32+16+2+1 = -13$ ✓. Em hex: `0xF3`.

**Interpretar `0x9C` (8 bits):** $1001\,1100$ → $-128+16+8+4 = -100$.

**Caso especial:** $-(-128)$: $1000\,0000$ → inverte $0111\,1111$ → $+1 = 1000\,0000$ ⇒ continua $-128$ (não há $+128$).

## Erros comuns
> [!warning] Cuidado
> - Esquecer o **+1** após inverter.
> - Achar que $|{-128}|$ cabe em 8 bits com sinal: não cabe.
> - Ler `0xF3` como 243 quando o tipo é `int8_t`: é −13.

## Dicas de prova
> [!question] Como cai
> Dado um padrão de bits, interpretar com e sem sinal. Ex.: `1111 0011` → 243 (sem sinal) ou −13 (com sinal).

## Resumo
Peso negativo no MSB; negar = inverter + 1; faixa $[-2^{n-1}, 2^{n-1}-1]$; um zero; mesmo somador para tudo.

↩ [[MOC 02 - Representação de Dados]] · Próximo: [[Extensão de sinal e overflow]]
