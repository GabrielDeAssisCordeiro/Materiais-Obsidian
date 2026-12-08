---
titulo: "Ponto flutuante IEEE 754"
aliases:
  - "IEEE 754"
  - "float"
  - "double"
  - "Ponto flutuante"
tags:
  - "arquiteturadecomputadores"
  - "representacao-de-dados"
  - "calculo"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Arredondamento e casos especiais em ponto flutuante]]"
  - "[[Conversão entre bases]]"
  - "[[Complemento de dois]]"
---

# Ponto flutuante IEEE 754

## Definição
Padrão IEEE 754 para números reais em notação científica binária: **sinal, expoente com viés (bias) e fração (mantissa)**.

$$V = (-1)^{s}\times (1.f)_2 \times 2^{\,e-\text{bias}} \qquad (\text{números normalizados})$$

## Como funciona

| Formato | Total | Sinal | Expoente | Fração | Viés | Precisão decimal |
|---|---|---|---|---|---|---|
| Meia (half) | 16 | 1 | 5 | 10 | 15 | ~3 dígitos |
| Simples (float) | 32 | 1 | 8 | 23 | 127 | ~7 dígitos |
| Dupla (double) | 64 | 1 | 11 | 52 | 1023 | ~15–16 dígitos |

```mermaid
flowchart LR
    S["s (1 bit)"] --- E["expoente e (8 bits)"] --- F["fração f (23 bits)"]
```

O "1" inicial é **implícito** (não é armazenado), ganhando um bit de precisão: 24 bits em float, 53 em double.

Valores extremos (float): maior $\approx 3{,}4028\times10^{38}$; menor normal $2^{-126}\approx1{,}18\times10^{-38}$; $\varepsilon_{máq}=2^{-23}\approx1{,}19\times10^{-7}$.

> [!tip] Viés
> O expoente é armazenado como inteiro sem sinal $e = E + \text{bias}$, o que permite comparar floats (positivos) como se fossem inteiros.

## Exemplo resolvido
**1) Codificar 12,375 em float.**
1. $12 = 1100_2$; $0{,}375 = 0{,}011_2$ → $1100{,}011_2$.
2. Normalizar: $1{,}100011_2\times 2^{3}$.
3. $e = 3+127 = 130 = 1000\,0010_2$.
4. Fração: $100\,011$ completada com zeros: `10001100000000000000000`.
5. Resultado: `0 | 10000010 | 10001100000000000000000` → `0100 0001 0100 0110 0000 …` = **`0x41460000`**.

**2) Decodificar `0xC0A00000`.**
`1 | 10000001 | 01000000000000000000000`: $s=1$; $e=129 \Rightarrow E=2$; $1{,}01_2 = 1{,}25$.
$V = -1{,}25\times 2^{2} = -5{,}0$ ✓.

**3) Soma:** $3 + 0{,}625$. $3 = 1{,}1_2\times2^1$; $0{,}625 = 1{,}01_2\times 2^{-1}$.
Alinhar ao maior expoente: $1{,}01\times2^{-1} = 0{,}0101\times 2^{1}$.
Somar: $1{,}1000 + 0{,}0101 = 1{,}1101_2\times2^1 = 1{,}8125\times 2 = 3{,}625$ ✓ (normalizado; sem arredondamento neste caso).

## Erros comuns
> [!warning] Cuidado
> - Esquecer o **1 implícito** ao decodificar.
> - Esquecer o viés (usar $e$ em vez de $e-127$).
> - Esperar igualdade exata de floats (ver [[Arredondamento e casos especiais em ponto flutuante]]).
> - Somar sem alinhar os expoentes.

## Dicas de prova
> [!question] Como cai
> Converter um decimal para IEEE 754 e dar o resultado em hexadecimal; ou o inverso. Passo a passo: sinal → binário → normalizar → expoente+viés → fração.

## Resumo
$V=(-1)^s\,1.f\times2^{e-bias}$; float = 1+8+23 (viés 127); double = 1+11+52 (viés 1023). Soma exige alinhar expoentes, somar, normalizar e arredondar.

↩ [[MOC 02 - Representação de Dados]] · Próximo: [[Arredondamento e casos especiais em ponto flutuante]]
