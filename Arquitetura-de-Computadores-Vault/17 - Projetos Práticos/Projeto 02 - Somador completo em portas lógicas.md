---
titulo: "Projeto 02 - Somador completo em portas lógicas"
aliases:
  - "Somador completo"
  - "Full adder em Python"
tags:
  - "arquiteturadecomputadores"
  - "logica-digital"
tipo: "projeto"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Meio somador e somador completo]]"
  - "[[Somador de n bits e carry-lookahead]]"
  - "[[Portas lógicas]]"
---

# Projeto 02 - Somador completo em portas lógicas

> [!info] Ficha do projeto
> **Nível:** iniciante · **Tempo estimado:** 1 a 2 horas · **Ferramentas:** Python 3 (ou um simulador de circuitos, como Logisim)

## Objetivo
Construir um **meio somador**, um **somador completo** e um **somador ripple-carry de $n$ bits** usando apenas funções que representam portas lógicas, e verificá-los exaustivamente.

## Pré-requisitos
- Ler [[Portas lógicas]], [[Álgebra booleana]], [[Meio somador e somador completo]] e [[Somador de n bits e carry-lookahead]].
- Projeto 01 concluído (útil, não obrigatório).

## Passo a passo
1. Defina as portas `NOT`, `AND`, `OR`, `XOR`, `NAND` como funções sobre 0/1.
2. Meio somador: $S=A\oplus B$, $C_{out}=A\cdot B$.
3. Somador completo: ligue **dois** meios somadores e uma porta `OR` para os vai-uns.
4. Imprima a tabela-verdade (8 linhas) e confira com a nota do somador completo.
5. Encadeie $n$ somadores completos (`somador_n_bits`), com o vai-um de cada um alimentando o seguinte.
6. Faça um **teste exaustivo** do somador de 4 bits (16 × 16 × 2 = 512 combinações) contra a soma do Python.
7. Mostre que `AND` e `OR` podem ser construídos só com `NAND`.

## Código completo
```python
"""Projeto 2 - Somador completo construido com portas logicas."""

# Portas (entradas e saidas sao 0 ou 1)
def NOT(a):     return 1 - a
def AND(a, b):  return a & b
def OR(a, b):   return a | b
def XOR(a, b):  return a ^ b
def NAND(a, b): return NOT(AND(a, b))

def meio_somador(a, b):
    """Retorna (soma, vai_um)."""
    return XOR(a, b), AND(a, b)

def somador_completo(a, b, cin):
    """2 meios somadores + OR. Retorna (soma, cout)."""
    s1, c1 = meio_somador(a, b)
    s, c2 = meio_somador(s1, cin)
    return s, OR(c1, c2)

def somador_n_bits(a_bits, b_bits, cin=0):
    """Ripple-carry. a_bits e b_bits: listas LSB primeiro. Retorna (soma_bits, cout)."""
    soma, c = [], cin
    for a, b in zip(a_bits, b_bits):
        s, c = somador_completo(a, b, c)
        soma.append(s)
    return soma, c

def para_bits(n, largura):    # inteiro -> lista LSB primeiro
    return [(n >> i) & 1 for i in range(largura)]

def de_bits(bits):            # lista LSB primeiro -> inteiro
    return sum(b << i for i, b in enumerate(bits))

if __name__ == "__main__":
    print("A B Cin | S Cout")
    for a in (0, 1):
        for b in (0, 1):
            for cin in (0, 1):
                s, cout = somador_completo(a, b, cin)
                print(f"{a} {b}  {cin}  | {s}  {cout}")
    # Teste exaustivo do somador de 4 bits contra a soma do Python
    erros = 0
    for a in range(16):
        for b in range(16):
            for cin in (0, 1):
                soma, cout = somador_n_bits(para_bits(a, 4), para_bits(b, 4), cin)
                if de_bits(soma) + (cout << 4) != a + b + cin:
                    erros += 1
    print("Testes do somador de 4 bits: 512 combinacoes, erros =", erros)
    soma, cout = somador_n_bits(para_bits(7, 4), para_bits(5, 4))
    print("7 + 5 =", de_bits(soma), "(bits", "".join(map(str, reversed(soma))) + ", cout =", str(cout) + ")")
    # NOT, AND e OR so com NAND
    nand_not = lambda a: NAND(a, a)
    nand_and = lambda a, b: nand_not(NAND(a, b))
    nand_or = lambda a, b: NAND(nand_not(a), nand_not(b))
    ok = all(nand_or(a, b) == OR(a, b) and nand_and(a, b) == AND(a, b)
             for a in (0, 1) for b in (0, 1))
    print("AND e OR construidos so com NAND conferem:", ok)
```

## Resultado esperado
Saída real da execução (conferida):
```text
A B Cin | S Cout
0 0  0  | 0  0
0 0  1  | 1  0
0 1  0  | 1  0
0 1  1  | 0  1
1 0  0  | 1  0
1 0  1  | 0  1
1 1  0  | 0  1
1 1  1  | 1  1
Testes do somador de 4 bits: 512 combinacoes, erros = 0
7 + 5 = 12 (bits 1100, cout = 0)
AND e OR construidos so com NAND conferem: True
```

## Desafio extra
- Transforme o somador em **somador/subtrator**: um sinal `sub` aplica XOR em $B$ e entra no $C_{in}$ ($A-B=A+\overline B+1$).
- Detecte **overflow** com $V=c_{in,MSB}\oplus c_{out}$.
- Implemente o **carry-lookahead** de 4 bits com $G_i$ e $P_i$ e confira $C_4$ com o ripple.
- Construa **todo** o somador usando somente `NAND` e conte o número de portas.
- (Hardware) Reproduza o circuito no Logisim/Digital e compare.

## Conceitos relacionados
[[Portas lógicas]] · [[Álgebra booleana]] · [[Meio somador e somador completo]] · [[Somador de n bits e carry-lookahead]] · [[Aritmética binária]]

↩ [[MOC 17 - Projetos Práticos - Arquitetura de Computadores]] · Próximo: [[Projeto 03 - ULA de 4 bits]]
