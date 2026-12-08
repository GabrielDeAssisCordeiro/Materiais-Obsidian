---
titulo: "Cheat Sheet - Representação de dados e lógica"
aliases:
  - "Cheatsheet - Representação de dados e lógica"
tags:
  - "arquiteturadecomputadores"
  - "referencia"
  - "cheat-sheet"
  - "representacao-de-dados"
  - "logica-digital"
tipo: "cheatsheet"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[MOC 02 - Representação de Dados]]"
  - "[[MOC 03 - Lógica Digital]]"
---

# Cheat Sheet - Representação de dados e lógica

> [!tip] Uso
> Resumo de consulta rápida. Detalhes e exemplos resolvidos: [[MOC 02 - Representação de Dados]] e [[MOC 03 - Lógica Digital]].

## Inteiros

| Item | Fórmula / regra |
|---|---|
| Valor posicional | $N=\sum d_i\,b^{i}$ |
| Sem sinal, $n$ bits | $0\ \text{a}\ 2^{n}-1$ |
| Complemento de dois | $-2^{n-1}\ \text{a}\ 2^{n-1}-1$; $V=-b_{n-1}2^{n-1}+\sum_{i<n-1}b_i2^i$ |
| Negar | $-x=\sim x+1$ |
| Extensão de sinal | copiar o MSB (com sinal) ou zeros (sem sinal) |
| Overflow com sinal (soma) | $c_{in,MSB}\oplus c_{out}$; ou operandos de mesmo sinal e resultado de sinal oposto |
| Overflow sem sinal | vai-um final $C=1$ |
| Flags | Z (zero), N (MSB), C (vai-um), V (overflow com sinal) |
| Endereços | $n$ bits → $2^{n}$ posições |

## Ponto flutuante (IEEE 754)

$$V=(-1)^s\,(1.f)_2\times2^{\,e-bias}\quad(\text{normais})$$

| Formato | Bits (s/e/f) | Viés | $\varepsilon$ | Maior valor finito |
|---|---|---|---|---|
| FP16 | 1/5/10 | 15 | $2^{-10}$ | 65 504 |
| **BF16** | 1/8/7 | 127 | $2^{-7}$ | $\approx3{,}39\times10^{38}$ |
| FP32 | 1/8/23 | 127 | $2^{-23}\approx1{,}19\times10^{-7}$ | $\approx3{,}40\times10^{38}$ |
| FP64 | 1/11/52 | 1023 | $2^{-52}\approx2{,}22\times10^{-16}$ | $\approx1{,}80\times10^{308}$ |

Especiais: $e=0,f=0$ → $\pm0$; $e=0,f\ne0$ → subnormal ($0.f\times2^{1-bias}$); $e=\max,f=0$ → $\pm\infty$; $e=\max,f\ne0$ → NaN. Arredondamento: ao mais próximo, empate ao par. A soma **não** é associativa; nunca compare floats com `==`.

Exemplos úteis: `12,375` = `0x41460000`; `6,5` = `0x40D00000`; `-5,0` = `0xC0A00000`; `0,1` ≈ `0x3DCCCCCD`.

## Texto e bytes

| Codificação | Regra |
|---|---|
| ASCII | 7 bits; `'0'`=0x30, `'A'`=0x41, `'a'`=0x61; maiúscula↔minúscula: bit 5 (0x20) |
| UTF-8 | 1–4 bytes: `0xxxxxxx`; `110xxxxx 10xxxxxx`; `1110xxxx 10xxxxxx 10xxxxxx`; `11110xxx 10xxxxxx…` |
| Endianness | little: byte menos significativo no menor endereço (x86, RISC-V); big: o inverso (rede) |

## Operações bit a bit

`x & m` (máscara), `x | m` (liga), `x ^ m` (inverte), `x << k` ($\times2^k$), `x >> k` (lógico) / aritmético (preserva sinal). Extrair campo: `(x >> p) & ((1<<n)-1)`. `x & (x-1)` zera o bit 1 mais baixo.

## Lógica

| Lei | Forma |
|---|---|
| De Morgan | $\overline{AB}=\overline A+\overline B$; $\overline{A+B}=\overline A\,\overline B$ |
| Absorção | $A+AB=A$; $A(A+B)=A$ |
| Consenso útil | $A+\overline AB=A+B$ |
| XOR | $A\oplus B=\overline AB+A\overline B$ |
| Universais | NAND, NOR |

Somador completo: $S=A\oplus B\oplus C_{in}$; $C_{out}=AB+C_{in}(A\oplus B)$. CLA: $G_i=A_iB_i$, $P_i=A_i\oplus B_i$, $C_{i+1}=G_i+P_iC_i$. Subtração: $A+\overline B+1$.

Flip-flops: D: $Q^+=D$; T: $Q^+=T\oplus Q$; JK: $Q^+=J\overline Q+\overline KQ$. Temporização: $T_{clk}\ge t_{cq}+t_{lógica}+t_{setup}(+t_{skew})$. $N$ estados → $\lceil\log_2N\rceil$ FFs. Contador módulo $M$ → $\lceil\log_2M\rceil$ FFs; $f_{Q_k}=f/2^{k+1}$.

Hamming SEC: $2^r\ge m+r+1$; +1 bit de paridade global para DED (ex.: 64 dados → 8 bits).

**Karnaugh:** ordem de Gray; grupos de $2^k$; elimina $k$ variáveis; bordas se conectam; *don't care* só se ajudar.

## Notas de origem
[[Complemento de dois]] · [[Extensão de sinal e overflow]] · [[Ponto flutuante IEEE 754]] · [[ASCII e Unicode]] · [[Endianness]] · [[Álgebra booleana]] · [[Mapas de Karnaugh]] · [[Latches e flip-flops]]

↩ [[MOC 19 - Referências - Arquitetura de Computadores]]
