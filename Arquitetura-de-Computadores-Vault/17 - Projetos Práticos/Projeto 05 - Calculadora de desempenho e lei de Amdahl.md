---
titulo: "Projeto 05 - Calculadora de desempenho e lei de Amdahl"
aliases:
  - "Calculadora de desempenho"
  - "Amdahl em Python"
tags:
  - "arquiteturadecomputadores"
  - "desempenho"
tipo: "projeto"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Equação de desempenho da CPU]]"
  - "[[CPI e IPC]]"
  - "[[Lei de Amdahl]]"
---

# Projeto 05 - Calculadora de desempenho e lei de Amdahl

> [!info] Ficha do projeto
> **Nível:** intermediário · **Tempo estimado:** 1 a 2 horas · **Ferramentas:** Python 3 (opcional: matplotlib)

## Objetivo
Programar as fórmulas de desempenho do vault — $T_{CPU}=IC\times CPI/f$, CPI médio ponderado, MIPS, speedup de Amdahl e Gustafson — e usá-las para comparar processadores e decidir qual otimização vale mais.

## Pré-requisitos
- Ler [[Equação de desempenho da CPU]], [[CPI e IPC]], [[MIPS e FLOPS]] e [[Lei de Amdahl]].

## Passo a passo
1. Crie `p5_desempenho.py` com as funções `tempo_cpu`, `cpi_medio`, `mips`, `amdahl` e `gustafson`.
2. Compare as máquinas **A** ($IC=2{,}0\times10^{9}$, $CPI=1{,}5$, $3$ GHz) e **B** ($IC=2{,}4\times10^{9}$, $CPI=1{,}0$, $2{,}5$ GHz).
3. Calcule o CPI médio da mistura (ALU 50% CPI 1; load 20% CPI 3; store 10% CPI 2; desvio 20% CPI 2) e o efeito de reduzir o CPI do `load` para 2.
4. Gere a tabela de **speedup × número de núcleos** para $p=0{,}9$ e calcule a eficiência.
5. Compare duas otimizações: A (acelera 30% do tempo por $5\times$) e B (60% do tempo por $1{,}5\times$).
6. Verifique cada resultado com os exemplos das notas.

## Código completo
```python
"""Projeto 5 - Calculadora de desempenho: CPU time, CPI, MIPS e Amdahl."""

def tempo_cpu(ic, cpi, f_hz):
    return ic * cpi / f_hz

def cpi_medio(mix):
    """mix = lista de (fracao, cpi)."""
    assert abs(sum(f for f, _ in mix) - 1.0) < 1e-9, "as fracoes devem somar 1"
    return sum(f * c for f, c in mix)

def mips(f_hz, cpi):
    return f_hz / (cpi * 1e6)

def amdahl(p, s):
    return 1.0 / ((1 - p) + p / s)

def gustafson(alfa, n):
    return n - alfa * (n - 1)

if __name__ == "__main__":
    ta = tempo_cpu(2.0e9, 1.5, 3.0e9)
    tb = tempo_cpu(2.4e9, 1.0, 2.5e9)
    print(f"A: {ta:.3f} s | B: {tb:.3f} s | B e {ta/tb:.3f}x mais rapida")

    mix = [(0.50, 1), (0.20, 3), (0.10, 2), (0.20, 2)]
    cpi = cpi_medio(mix)
    print(f"CPI medio = {cpi:.2f} | IPC = {1/cpi:.3f} | MIPS a 2 GHz = {mips(2e9, cpi):.0f}")
    mix2 = [(0.50, 1), (0.20, 2), (0.10, 2), (0.20, 2)]
    print(f"Com load CPI=2: CPI = {cpi_medio(mix2):.2f} | speedup = {cpi/cpi_medio(mix2):.3f}")

    print("\nAmdahl (p = 0,9)")
    print(" N    speedup  eficiencia")
    for n in (2, 4, 8, 16, 64, 1024):
        s = amdahl(0.9, n)
        print(f"{n:5d}  {s:6.2f}   {100*s/n:5.1f}%")
    print(f"limite (N -> infinito) = {1/(1-0.9):.1f}")

    print("\nQual otimizacao vale mais?")
    print(f"A (30% do tempo, 5x):   {amdahl(0.30, 5):.3f}")
    print(f"B (60% do tempo, 1,5x): {amdahl(0.60, 1.5):.3f}")
    print(f"\nGustafson alfa=0,1 N=64: {gustafson(0.1, 64):.1f}")
```

## Resultado esperado
Saída real da execução (conferida):
```text
A: 1.000 s | B: 0.960 s | B e 1.042x mais rapida
CPI medio = 1.70 | IPC = 0.588 | MIPS a 2 GHz = 1176
Com load CPI=2: CPI = 1.50 | speedup = 1.133

Amdahl (p = 0,9)
 N    speedup  eficiencia
    2    1.82    90.9%
    4    3.08    76.9%
    8    4.71    58.8%
   16    6.40    40.0%
   64    8.77    13.7%
 1024    9.91     1.0%
limite (N -> infinito) = 10.0

Qual otimizacao vale mais?
A (30% do tempo, 5x):   1.316
B (60% do tempo, 1,5x): 1.250

Gustafson alfa=0,1 N=64: 57.7
```

**Conferência:** $T_A=1{,}0$ s, $T_B=0{,}96$ s ([[Equação de desempenho da CPU]]); CPI $=1{,}7$ e speedup $1{,}13$ ([[CPI e IPC]]); $S(8)=4{,}71$, $S(64)=8{,}77$, limite $10$ ([[Lei de Amdahl]]).

## Desafio extra
- Plote speedup × $N$ para vários $p$ ($0{,}5$; $0{,}9$; $0{,}99$) com `matplotlib`.
- Acrescente o **modelo Roofline** ([[Desempenho paralelo e modelo Roofline]]) e classifique kernels como limitados por memória ou computação.
- Inclua a **energia por tarefa** ($E=P\times T$) com $P=\alpha CV^2f$ ([[Clock, potência e energia]]).
- Leia um CSV com tempos de benchmarks de duas máquinas e calcule a **média geométrica** das razões ([[Benchmarks]]).
- Estenda `amdahl` para incluir um termo de **overhead de sincronização** que cresce com $N$ e ache o $N$ ótimo.

## Conceitos relacionados
[[Equação de desempenho da CPU]] · [[CPI e IPC]] · [[MIPS e FLOPS]] · [[Lei de Amdahl]] · [[Benchmarks]] · [[Clock, potência e energia]]

↩ [[MOC 17 - Projetos Práticos - Arquitetura de Computadores]] · Próximo: [[Projeto 06 - Simulador de cache]]
