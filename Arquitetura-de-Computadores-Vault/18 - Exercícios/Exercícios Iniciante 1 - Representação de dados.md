---
titulo: "Exercícios Iniciante 1 - Representação de dados"
aliases:
  - "Exercícios Iniciante 1 - Representação de dados"
tags:
  - "arquiteturadecomputadores"
  - "representacao-de-dados"
tipo: "exercicio"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[MOC 02 - Representação de Dados]]"
---

# Exercícios Iniciante 1 - Representação de dados

> [!info] Como usar
> Tente resolver **sem olhar** o gabarito (clique para expandir). Compare o raciocínio, não só o resultado. 
> **Nível:** iniciante · **Tema:** Representação de dados · **Exercícios:** 11

> [!tip] Revise antes
> Notas: [[Sistemas de numeração]], [[Conversão entre bases]], [[Complemento de dois]], [[Ponto flutuante IEEE 754]], [[ASCII e Unicode]], [[Endianness]], [[Unidades de informação]].

### Exercício 1 — Conversão decimal → binário e hexadecimal

Converta **217** (decimal) para binário de 8 bits e para hexadecimal.

> [!success]- Gabarito e resolução
> Divisões sucessivas por 2: $217\to108\ (r1)$; $108\to54\ (r0)$; $54\to27\ (r0)$; $27\to13\ (r1)$; $13\to6\ (r1)$; $6\to3\ (r0)$; $3\to1\ (r1)$; $1\to0\ (r1)$.
>
> Restos de baixo para cima: **11011001**. Conferência: $128+64+16+8+1=217$ ✓.
>
> Hexadecimal: `1101 1001` → **0xD9**.

### Exercício 2 — Hexadecimal → binário e decimal

Converta **0x3F5** para binário e para decimal.

> [!success]- Gabarito e resolução
> Dígito a dígito: $3=0011$, $F=1111$, $5=0101$ → **0011 1111 0101**.
>
> Decimal: $3\cdot256+15\cdot16+5 = 768+240+5 = \mathbf{1013}$.

### Exercício 3 — Sem sinal × complemento de dois

O padrão `10110101` (8 bits) vale quanto como número **sem sinal** e como **complemento de dois**?

> [!success]- Gabarito e resolução
> - Sem sinal: $128+32+16+4+1=\mathbf{181}$.
> - Complemento de dois: $-128+32+16+4+1=\mathbf{-75}$ (ou $181-256=-75$).

### Exercício 4 — Representar um negativo

Represente **−45** em 8 bits (complemento de dois), em binário e hexadecimal.

> [!success]- Gabarito e resolução
> $45=00101101$ → inverter: $11010010$ → somar 1: **11010011** = **0xD3**.
>
> Conferência: $-128+64+16+2+1=-45$ ✓.

### Exercício 5 — Faixa de valores

Qual a faixa de valores de um inteiro de **12 bits**: (a) sem sinal; (b) com sinal (complemento de dois)?

> [!success]- Gabarito e resolução
> (a) $0$ a $2^{12}-1=\mathbf{4095}$.
> (b) $-2^{11}=\mathbf{-2048}$ a $2^{11}-1=\mathbf{+2047}$.

### Exercício 6 — Soma e overflow

Some `01101011` e `00111010` (8 bits). Há overflow sem sinal? E com sinal?

> [!success]- Gabarito e resolução
> $107+58=165=10100101_2$.
> - **Sem sinal:** $165<256$ → sem overflow ($C=0$).
> - **Com sinal:** dois positivos resultando em padrão com MSB $=1$ ($-91$) → **overflow** ($V=1$); a faixa é até $+127$.

### Exercício 7 — Fração em binário

Converta **0,8125** para binário.

> [!success]- Gabarito e resolução
> Multiplicações sucessivas: $0{,}8125\times2=1{,}625\ (1)$; $0{,}625\times2=1{,}25\ (1)$; $0{,}25\times2=0{,}5\ (0)$; $0{,}5\times2=1{,}0\ (1)$.
>
> Resultado: **0,1101₂**. Conferência: $0{,}5+0{,}25+0{,}0625=0{,}8125$ ✓.

### Exercício 8 — IEEE 754

Codifique **6,5** em ponto flutuante de 32 bits (resposta em hexadecimal).

> [!success]- Gabarito e resolução
> $6{,}5=110{,}1_2=1{,}101_2\times2^{2}$.
> - sinal $=0$;
> - expoente $=2+127=129=10000001_2$;
> - fração $=101\,0000\ldots$ (23 bits).
>
> Bits: `0 10000001 10100000000000000000000` → `0100 0000 1101 0000 0000 …` = **0x40D00000**.

### Exercício 9 — UTF-8

Quantos bytes ocupa a palavra `olá` em UTF-8? E em ASCII?

> [!success]- Gabarito e resolução
> UTF-8: `o` (1) + `l` (1) + `á` (U+00E1, 2 bytes: `C3 A1`) = **4 bytes**.
> ASCII: não é possível — `á` está fora dos 128 símbolos de 7 bits.

### Exercício 10 — Endianness

A palavra `0xCAFEBABE` é gravada a partir do endereço `0x1000`. Dê o conteúdo de cada endereço em little-endian e em big-endian.

> [!success]- Gabarito e resolução
> | Endereço | `0x1000` | `0x1001` | `0x1002` | `0x1003` |
> |---|---|---|---|---|
> | Little-endian | BE | BA | FE | CA |
> | Big-endian | CA | FE | BA | BE |

### Exercício 11 — Unidades

Um disco de **500 GB** (decimais) aparece no sistema com quantos GiB?

> [!success]- Gabarito e resolução
> $$\frac{500\times10^{9}}{2^{30}} = \frac{500\times10^{9}}{1\,073\,741\,824}\approx\mathbf{465{,}66\ GiB}.$$

---

> [!question] Autoavaliação
> Quantos acertou sem consultar? **11/11**: avance de nível. **70–90%**: revise as notas indicadas. **< 70%**: releia as notas e refaça.

↩ [[MOC 18 - Exercícios - Arquitetura de Computadores]] · Próximo: [[Exercícios Iniciante 2 - Lógica digital]]
