---
titulo: "Conversão entre bases"
aliases:
  - "Conversão decimal binário"
  - "Divisões sucessivas"
tags:
  - "arquiteturadecomputadores"
  - "representacao-de-dados"
  - "calculo"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Sistemas de numeração]]"
  - "[[Aritmética binária]]"
  - "[[Ponto flutuante IEEE 754]]"
---

# Conversão entre bases

## Definição
Procedimentos para transformar a representação de um número de uma base para outra.

## Como funciona
1. **Base $b$ → decimal**: some dígito × $b^{posição}$.
2. **Decimal → base $b$ (parte inteira)**: divisões sucessivas por $b$; os restos, lidos de baixo para cima, formam o número.
3. **Decimal → base $b$ (parte fracionária)**: multiplicações sucessivas por $b$; as partes inteiras, lidas de cima para baixo.
4. **Binário ↔ hexadecimal/octal**: agrupar de 4 (ou 3) bits a partir da vírgula.

```mermaid
flowchart LR
    DEC[Decimal] -->|divisões por 2| BIN[Binário]
    BIN -->|soma de potências| DEC
    BIN <-->|grupos de 4 bits| HEX[Hexadecimal]
    BIN <-->|grupos de 3 bits| OCT[Octal]
```

## Exemplo resolvido
**156 → binário**

| Divisão | Quociente | Resto |
|---|---|---|
| 156 ÷ 2 | 78 | 0 |
| 78 ÷ 2 | 39 | 0 |
| 39 ÷ 2 | 19 | 1 |
| 19 ÷ 2 | 9 | 1 |
| 9 ÷ 2 | 4 | 1 |
| 4 ÷ 2 | 2 | 0 |
| 2 ÷ 2 | 1 | 0 |
| 1 ÷ 2 | 0 | 1 |

Restos de baixo para cima: $10011100_2$. Conferência: $128+16+8+4 = 156$ ✓. Em hex: $1001\,1100 = \text{0x9C}$.

**0,6875 → binário**
$0{,}6875\times2=1{,}375\ (1)$; $0{,}375\times2=0{,}75\ (0)$; $0{,}75\times2=1{,}5\ (1)$; $0{,}5\times2=1{,}0\ (1)$ → $0{,}1011_2$ (= $0{,}5+0{,}125+0{,}0625 = 0{,}6875$ ✓).

**0,1 → binário**: $0{,}0\overline{0011}$ — dízima periódica; por isso `0.1` não é exato em float ([[Arredondamento e casos especiais em ponto flutuante]]).

## Erros comuns
> [!warning] Cuidado
> - Ler os restos na ordem errada (o primeiro resto é o bit menos significativo).
> - Agrupar bits da esquerda na parte fracionária: ali o agrupamento é a partir da vírgula, para a direita.

## Dicas de prova
> [!question] Como cai
> Converter hex ↔ binário direto, sem passar pelo decimal: `0x3F5` = `0011 1111 0101`.

## Resumo
Inteiros: dividir. Frações: multiplicar. Hex/octal: agrupar bits.

↩ [[MOC 02 - Representação de Dados]] · Próximo: [[Aritmética binária]]
