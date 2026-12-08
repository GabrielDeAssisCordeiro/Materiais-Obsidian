---
titulo: "Projeto 01 - Conversões e aritmética binária em Python"
aliases:
  - "Conversões binárias"
  - "Aritmética binária em Python"
tags:
  - "arquiteturadecomputadores"
  - "representacao-de-dados"
tipo: "projeto"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Conversão entre bases]]"
  - "[[Complemento de dois]]"
  - "[[Ponto flutuante IEEE 754]]"
---

# Projeto 01 - Conversões e aritmética binária em Python

> [!info] Ficha do projeto
> **Nível:** iniciante · **Tempo estimado:** 1 a 2 horas · **Ferramentas:** Python 3 (sem bibliotecas externas)

## Objetivo
Implementar, do zero, as conversões entre bases, a representação em complemento de dois, a soma com *flags* (C e V) e a inspeção dos campos de um `float` IEEE 754, comparando com os exemplos resolvidos do vault.

## Pré-requisitos
- Ler [[Sistemas de numeração]], [[Conversão entre bases]], [[Complemento de dois]] e [[Extensão de sinal e overflow]].
- Python 3 instalado (`python3 --version`).

## Passo a passo
1. Crie o arquivo `p1_conversoes.py` e copie o código abaixo.
2. Implemente `dec_para_base` (divisões sucessivas) e `base_para_dec` (soma de dígito × base$^{posição}$).
3. Implemente `frac_para_bin` (multiplicações sucessivas) e observe a dízima de $0{,}1$.
4. Implemente `c2` e `de_c2` para converter inteiros de/para complemento de dois com $n$ bits.
5. Implemente `soma_flags`: some os padrões, mascare o resultado, extraia o vai-um (**C**) e detecte o overflow com sinal (**V**: operandos de mesmo sinal e resultado de sinal diferente).
6. Use `struct` para extrair sinal, expoente e fração de um `float` de 32 bits.
7. Execute `python3 p1_conversoes.py` e compare cada linha com as notas do vault.

## Código completo
```python
"""Projeto 1 - Conversoes e aritmetica binaria em Python."""
import struct

DIGITOS = "0123456789ABCDEF"

def dec_para_base(n, base):
    """Converte inteiro >= 0 para string na base dada (divisoes sucessivas)."""
    if n == 0:
        return "0"
    restos = []
    while n > 0:
        restos.append(DIGITOS[n % base])
        n //= base
    return "".join(reversed(restos))

def base_para_dec(s, base):
    """Converte string em base 'base' para inteiro (soma de digito * base^posicao)."""
    valor = 0
    for ch in s.upper():
        valor = valor * base + DIGITOS.index(ch)
    return valor

def frac_para_bin(x, casas=8):
    """Parte fracionaria (0 <= x < 1) para binario por multiplicacoes sucessivas."""
    bits = []
    for _ in range(casas):
        x *= 2
        bits.append("1" if x >= 1 else "0")
        x -= int(x)
    return "0." + "".join(bits)

def c2(n, bits):
    """Valor inteiro (com sinal) -> string de 'bits' bits em complemento de dois."""
    if not -(1 << (bits - 1)) <= n < (1 << (bits - 1)):
        raise ValueError("fora da faixa")
    return format(n & ((1 << bits) - 1), f"0{bits}b")

def de_c2(s):
    """String binaria em complemento de dois -> inteiro com sinal."""
    bits = len(s)
    v = int(s, 2)
    return v - (1 << bits) if s[0] == "1" else v

def soma_flags(a, b, bits=8):
    """Soma dois padroes de 'bits' bits e devolve (resultado, C, V)."""
    mask = (1 << bits) - 1
    total = (a & mask) + (b & mask)
    res = total & mask
    carry = total >> bits                       # vai-um final (sem sinal)
    sa, sb, sr = (a >> (bits-1)) & 1, (b >> (bits-1)) & 1, (res >> (bits-1)) & 1
    overflow = int(sa == sb and sr != sa)       # overflow com sinal
    return res, carry, overflow

def float32_hex(x):
    return "0x" + struct.pack(">f", x).hex().upper()

def float32_campos(x):
    bits = format(struct.unpack(">I", struct.pack(">f", x))[0], "032b")
    return bits[0], bits[1:9], bits[9:]

if __name__ == "__main__":
    print("156 em binario:", dec_para_base(156, 2), "| hex:", dec_para_base(156, 16))
    print("0xB6 em decimal:", base_para_dec("B6", 16))
    print("0,6875 em binario:", frac_para_bin(0.6875, 4))
    print("0,1 em binario (12 casas):", frac_para_bin(0.1, 12))
    print("-13 em 8 bits:", c2(-13, 8), "| volta:", de_c2(c2(-13, 8)))
    print("1001 1100 como int8:", de_c2("10011100"))
    r, c, v = soma_flags(109, 90, 8)
    print(f"109 + 90 = {r:08b} (sem sinal {r}; C={c}; V={v}; com sinal {de_c2(format(r,'08b'))})")
    r, c, v = soma_flags(0b00011001, int(c2(-38, 8), 2), 8)
    print(f"25 + (-38) = {r:08b} = {de_c2(format(r,'08b'))} (C={c}; V={v})")
    s, e, f = float32_campos(12.375)
    print("12,375 em float32:", float32_hex(12.375), "| sinal", s, "| exp", e, "| fracao", f)
    print("0,1 + 0,2 == 0,3 ?", 0.1 + 0.2 == 0.3, "|", repr(0.1 + 0.2))
```

## Resultado esperado
Saída real da execução (conferida):
```text
156 em binario: 10011100 | hex: 9C
0xB6 em decimal: 182
0,6875 em binario: 0.1011
0,1 em binario (12 casas): 0.000110011001
-13 em 8 bits: 11110011 | volta: -13
1001 1100 como int8: -100
109 + 90 = 11000111 (sem sinal 199; C=0; V=1; com sinal -57)
25 + (-38) = 11110011 = -13 (C=0; V=0)
12,375 em float32: 0x41460000 | sinal 0 | exp 10000010 | fracao 10001100000000000000000
0,1 + 0,2 == 0,3 ? False | 0.30000000000000004
```

**Conferência com o vault:** $156=10011100_2=\text{0x9C}$; $-13=11110011_2$ ([[Complemento de dois]]); $109+90$ gera **V=1** ([[Extensão de sinal e overflow]]); $12{,}375=\text{0x41460000}$ ([[Ponto flutuante IEEE 754]]); $0{,}1+0{,}2\neq0{,}3$ ([[Arredondamento e casos especiais em ponto flutuante]]).

## Desafio extra
- Escreva `ieee_para_float(hex)` que decodifica `0xC0A00000` em $-5{,}0$ **sem** usar `struct` (extraia os campos e aplique $(-1)^s\,1.f\times2^{e-127}$).
- Implemente a multiplicação por **soma e deslocamento** (`mul_bin(a, b)`) e teste contra `a*b` para todos os pares de 4 bits.
- Implemente **sinal e magnitude** e **complemento de um**, e mostre os dois zeros.
- Faça `soma_flags` aceitar `bits=4, 8, 16, 32` e teste $127+1$ (8 bits) e $2^{31}-1+1$ (32 bits).

## Conceitos relacionados
[[Sistemas de numeração]] · [[Conversão entre bases]] · [[Aritmética binária]] · [[Complemento de dois]] · [[Extensão de sinal e overflow]] · [[Ponto flutuante IEEE 754]] · [[Operações bit a bit e deslocamentos]]

↩ [[MOC 17 - Projetos Práticos - Arquitetura de Computadores]] · Próximo: [[Projeto 02 - Somador completo em portas lógicas]]
