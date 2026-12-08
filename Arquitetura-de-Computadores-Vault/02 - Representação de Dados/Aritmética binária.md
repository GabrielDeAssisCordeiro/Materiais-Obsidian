---
titulo: "Aritmética binária"
aliases:
  - "Soma binária"
  - "Subtração binária"
  - "Multiplicação binária"
tags:
  - "arquiteturadecomputadores"
  - "representacao-de-dados"
  - "calculo"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Complemento de dois]]"
  - "[[Extensão de sinal e overflow]]"
  - "[[Meio somador e somador completo]]"
---

# Aritmética binária

## Definição
Operações aritméticas em base 2, que o hardware implementa com somadores ([[Meio somador e somador completo]]).

## Como funciona
Soma bit a bit: $0+0=0$; $0+1=1$; $1+1=10$ (soma 0, *vai-um* 1); $1+1+1=11$.

Subtração: $A-B = A + (-B)$, usando [[Complemento de dois]].

Multiplicação: soma de produtos parciais deslocados (cada bit do multiplicador gera $0$ ou o multiplicando deslocado).

## Exemplo resolvido
**Soma:** $0110\,1101_2 (109) + 0101\,1010_2 (90)$

```
 vai-um: 1 1 1 1 0 0 0 0
         0 1 1 0 1 1 0 1   (109)
       + 0 1 0 1 1 0 1 0   (90)
       -----------------
         1 1 0 0 0 1 1 1   (199)
```
Sem sinal: $199$ ✓. Com sinal (8 bits): resultado $=-57$ ⇒ **overflow** (ver [[Extensão de sinal e overflow]]).

**Subtração:** $25 - 38$ em 8 bits
$+25 = 0001\,1001$; $+38 = 0010\,0110$; $-38 = 1101\,1010$.
$0001\,1001 + 1101\,1010 = 1111\,0011$ → $-13$ ✓ ($-128+64+32+16+2+1=-13$).

**Multiplicação:** $101_2 \times 011_2$ ($5\times3$)
$101\times1 = 101$; $101\times1 = 1010$ (deslocado 1); $101\times 0 = 0$ → $101+1010 = 1111_2 = 15$ ✓.

## Erros comuns
> [!warning] Cuidado
> - Produto de dois números de $n$ bits precisa de até **$2n$ bits**.
> - Interpretar o vai-um final como erro: em sem sinal significa estouro; em com sinal, olhe a regra de overflow.

## Dicas de prova
> [!question] Como cai
> Fazer a soma e dizer se houve overflow como sem sinal **e** como com sinal.

## Resumo
Soma com vai-um; subtração = soma do complemento de dois; multiplicação = deslocamentos e somas.

↩ [[MOC 02 - Representação de Dados]] · Próximo: [[Sinal e magnitude e complemento de um]]
