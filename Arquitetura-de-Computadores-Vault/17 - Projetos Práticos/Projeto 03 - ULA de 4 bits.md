---
titulo: "Projeto 03 - ULA de 4 bits"
aliases:
  - "ULA de 4 bits"
  - "ALU simulada"
tags:
  - "arquiteturadecomputadores"
  - "logica-digital"
  - "processador"
tipo: "projeto"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Unidade Lógica e Aritmética - ULA]]"
  - "[[Extensão de sinal e overflow]]"
  - "[[Projeto 02 - Somador completo em portas lógicas]]"
---

# Projeto 03 - ULA de 4 bits

> [!info] Ficha do projeto
> **Nível:** intermediário · **Tempo estimado:** 2 a 3 horas · **Ferramentas:** Python 3

## Objetivo
Simular uma **ULA de 4 bits** com as operações AND, OR, ADD, SUB e SLT, selecionadas por um código de controle de 3 bits, e gerar as *flags* **Z, N, C, V**.

## Pré-requisitos
- Projeto 02 (somador completo).
- Ler [[Unidade Lógica e Aritmética - ULA]] e [[Extensão de sinal e overflow]].

## Passo a passo
1. Reaproveite o somador completo do Projeto 02 e crie `soma_bits`, que também devolve o **vai-um que entra no MSB** ($c_{in,MSB}$) e o vai-um final.
2. Defina a tabela de controle: `AND=000`, `OR=001`, `ADD=010`, `SUB=110`, `SLT=111` (a mesma da nota da ULA).
3. Para `SUB` e `SLT`, calcule $A+\overline B+1$.
4. Calcule as flags: **Z** (resultado zero), **N** (MSB), **C** (vai-um final), **V** $=c_{in,MSB}\oplus c_{out}$.
5. Para `SLT` (com sinal), o resultado é $N\oplus V$ da subtração.
6. Rode os casos do vault: $6,3$ (todas as operações), $7+1$ (overflow) e $5-5$ ($Z=1$).

## Código completo
```python
"""Projeto 3 - ULA de 4 bits com flags Z, N, C, V."""
LARGURA = 4
MASCARA = (1 << LARGURA) - 1

def somador_completo(a, b, cin):
    s = a ^ b ^ cin
    cout = (a & b) | (cin & (a ^ b))
    return s, cout

def soma_bits(a, b, cin):
    """Soma 4 bits com somadores completos. Retorna (resultado, c_para_msb, c_saida)."""
    res, c, c_msb = 0, cin, 0
    for i in range(LARGURA):
        if i == LARGURA - 1:
            c_msb = c                      # vai-um que ENTRA no bit mais significativo
        s, c = somador_completo((a >> i) & 1, (b >> i) & 1, c)
        res |= s << i
    return res, c_msb, c

CONTROLE = {"AND": 0b000, "OR": 0b001, "ADD": 0b010, "SUB": 0b110, "SLT": 0b111}

def ula(a, b, op):
    """Executa a operacao 'op' sobre a e b (4 bits). Retorna (resultado, flags)."""
    a &= MASCARA; b &= MASCARA
    c_msb = cout = 0
    ctrl = CONTROLE[op]
    if ctrl == 0b000:   res = a & b
    elif ctrl == 0b001: res = a | b
    elif ctrl == 0b010: res, c_msb, cout = soma_bits(a, b, 0)
    else:               # SUB e SLT: a + ~b + 1
        res, c_msb, cout = soma_bits(a, (~b) & MASCARA, 1)
    n = (res >> (LARGURA - 1)) & 1
    v = c_msb ^ cout
    if ctrl == 0b111:                      # SLT com sinal: N xor V da subtracao
        res = n ^ v
        n = 0
    flags = {"Z": int(res == 0), "N": n, "C": cout, "V": v}
    return res, flags

if __name__ == "__main__":
    A, B = 0b0110, 0b0011                  # 6 e 3
    for op in ("ADD", "SUB", "AND", "OR", "SLT"):
        r, f = ula(A, B, op)
        print(f"{op:3s}  6,3 -> {r:04b} ({r})  flags {f}")
    r, f = ula(0b0111, 0b0001, "ADD")
    print(f"ADD  7,1 -> {r:04b}  flags {f}   (overflow com sinal)")
    r, f = ula(0b0101, 0b0101, "SUB")
    print(f"SUB  5,5 -> {r:04b}  flags {f}   (Z=1: iguais)")
    r, f = ula(0b1111, 0b0001, "SLT")
    print(f"SLT -1,1 -> {r}   (com sinal: -1 < 1)")
```

## Resultado esperado
Saída real da execução (conferida):
```text
ADD  6,3 -> 1001 (9)  flags {'Z': 0, 'N': 1, 'C': 0, 'V': 1}
SUB  6,3 -> 0011 (3)  flags {'Z': 0, 'N': 0, 'C': 1, 'V': 0}
AND  6,3 -> 0010 (2)  flags {'Z': 0, 'N': 0, 'C': 0, 'V': 0}
OR   6,3 -> 0111 (7)  flags {'Z': 0, 'N': 0, 'C': 0, 'V': 0}
SLT  6,3 -> 0000 (0)  flags {'Z': 1, 'N': 0, 'C': 1, 'V': 0}
ADD  7,1 -> 1000  flags {'Z': 0, 'N': 1, 'C': 0, 'V': 1}   (overflow com sinal)
SUB  5,5 -> 0000  flags {'Z': 1, 'N': 0, 'C': 1, 'V': 0}   (Z=1: iguais)
SLT -1,1 -> 1   (com sinal: -1 < 1)
```

**Como ler:** em `ADD 6,3` o resultado `1001` é $9$ sem sinal, mas **$-7$ com sinal** → $N=1$ e $V=1$ (overflow, pois $6+3>7$). Em `SUB`, $C=1$ significa **sem empréstimo**. Nas linhas de `SLT` ignore $C$ e $V$ (internos à subtração).

## Desafio extra
- Acrescente `XOR`, `SLL`, `SRL` e `SRA` (deslocamentos de 1 bit).
- Parametrize a largura (8 e 32 bits) e faça um **teste exaustivo** de 4 bits contra a aritmética do Python (módulo 16 e com sinal).
- Adicione `SLTU` (comparação **sem sinal**, usando $\overline C$ da subtração).
- Ligue a ULA a um **banco de registradores** de 4 registradores para executar uma sequência de operações (preparação para o mini emulador).

## Conceitos relacionados
[[Unidade Lógica e Aritmética - ULA]] · [[Meio somador e somador completo]] · [[Extensão de sinal e overflow]] · [[Multiplexadores e decodificadores]] · [[Unidade de controle e sinais de controle]]

↩ [[MOC 17 - Projetos Práticos - Arquitetura de Computadores]] · Próximo: [[Projeto 04 - Programas em assembly RISC-V]]
