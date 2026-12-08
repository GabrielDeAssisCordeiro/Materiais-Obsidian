---
titulo: "Sinal e magnitude e complemento de um"
aliases:
  - "Sinal-magnitude"
  - "Complemento de 1"
  - "Ones' complement"
tags:
  - "arquiteturadecomputadores"
  - "representacao-de-dados"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Complemento de dois]]"
  - "[[Aritmética binária]]"
---

# Sinal e magnitude e complemento de um

## Definição
Duas representações históricas de inteiros com sinal em $n$ bits:
- **Sinal e magnitude**: bit mais significativo = sinal (0 = +, 1 = −); demais bits = módulo.
- **Complemento de um**: negativo = inversão de todos os bits do positivo.

## Como funciona
Para $n = 4$:

| Decimal | Sinal-magnitude | Complemento de 1 |
|---|---|---|
| +3 | 0011 | 0011 |
| −3 | 1011 | 1100 |
| +0 | 0000 | 0000 |
| −0 | 1000 | 1111 |

Faixa: $-(2^{n-1}-1)$ a $+(2^{n-1}-1)$ — **dois zeros** em ambas.

> [!info] Por que foram abandonadas
> Dois zeros complicam a comparação; a soma exige tratamento do sinal (sinal-magnitude) ou do vai-um circular (*end-around carry*, complemento de 1). O [[Complemento de dois]] resolve ambos.

## Exemplo resolvido
Soma $5 + (-3)$ em 4 bits, complemento de 1:
$0101 + 1100 = 1\,0001$ → vai-um final 1 é somado de volta: $0001+1 = 0010 = +2$ ✓.

## Erros comuns
> [!warning] Cuidado
> - Esquecer o **end-around carry** em complemento de 1.
> - Contar $2^n$ valores distintos: há 2 representações do zero, então $2^n - 1$ valores.

## Dicas de prova
> [!question] Como cai
> "Quantos valores distintos em sinal-magnitude de 8 bits?" → $2^8-1 = 255$ (faixa $-127$ a $+127$).

## Resumo
Sinal-magnitude e complemento de 1: simples de entender, mas dois zeros e aritmética mais complexa.

↩ [[MOC 02 - Representação de Dados]] · Próximo: [[Complemento de dois]]
