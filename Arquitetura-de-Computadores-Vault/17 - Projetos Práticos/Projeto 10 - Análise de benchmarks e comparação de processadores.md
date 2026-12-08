---
titulo: "Projeto 10 - Análise de benchmarks e comparação de processadores"
aliases:
  - "Análise de benchmarks"
  - "Comparar processadores"
tags:
  - "arquiteturadecomputadores"
  - "desempenho"
tipo: "projeto"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Benchmarks]]"
  - "[[Equação de desempenho da CPU]]"
  - "[[Clock, potência e energia]]"
---

# Projeto 10 - Análise de benchmarks e comparação de processadores

> [!info] Ficha do projeto
> **Nível:** intermediário · **Tempo estimado:** 2 a 3 horas · **Ferramentas:** Python 3; `perf` (Linux) ou ferramenta equivalente para dados reais

## Objetivo
Comparar processadores com **média geométrica de razões**, **energia por tarefa** e **desempenho por watt**, entender por que a **média aritmética de razões engana** e relacionar contadores de hardware (**IPC/CPI**, frequência) ao desempenho.

## Pré-requisitos
- Ler [[Benchmarks]], [[Equação de desempenho da CPU]], [[CPI e IPC]], [[MIPS e FLOPS]] e [[Clock, potência e energia]].

## Passo a passo
1. Defina uma **suíte** de programas e os tempos da **máquina de referência**.
2. Para cada processador, calcule as **razões de desempenho** $r_i=T_{ref,i}/T_i$ e a **média geométrica** $GM=(\prod r_i)^{1/n}$.
3. Calcule a **energia** da suíte $E=\sum T_i\times P$ e o **desempenho por watt** $GM/P$.
4. Compare os **rankings** (desempenho × perf/W × energia).
5. Demonstre a **pegadinha**: a média aritmética de razões muda com a referência escolhida; a geométrica não.
6. Com **contadores de hardware** (instruções, ciclos, tempo), obtenha **IPC**, **CPI**, **frequência efetiva** e **GIPS**.
7. **Com dados reais:** meça seus programas com `perf stat -e instructions,cycles ./programa` (Linux) ou ferramentas do seu SO, repetindo cada medição várias vezes e anotando a configuração (CPU, frequência, compilador e flags).

## Código completo
```python
"""Projeto 10 - Analise de benchmarks e comparacao de processadores.
ATENCAO: os dados abaixo sao SINTETICOS (para praticar). Substitua por medicoes reais (perf stat, time, SPEC, Geekbench)."""
from math import prod

PROGRAMAS = ["compressao", "compilacao", "xadrez", "fisica", "algebra", "banco_dados"]
REFERENCIA = [100, 200, 150, 300, 250, 120]          # tempos (s) da maquina de referencia
CPUS = {                                              # tempos (s) e potencia media (W)
    "A (alto desempenho)": ([20, 45, 28, 40, 30, 22], 95),
    "B (eficiente)":       ([28, 55, 40, 70, 80, 25], 30),
    "C (embarcado)":       ([150, 310, 220, 500, 600, 190], 5),
}

def media_geometrica(xs):
    return prod(xs) ** (1 / len(xs))

def media_aritmetica(xs):
    return sum(xs) / len(xs)

if __name__ == "__main__":
    print(f"{'processador':22s} " + " ".join(f"{p[:6]:>7s}" for p in PROGRAMAS) + "   GM    AM(t)  energia(kJ)  perf/W")
    resumo = {}
    for nome, (tempos, watts) in CPUS.items():
        razoes = [r / t for r, t in zip(REFERENCIA, tempos)]      # speedup sobre a referencia
        gm = media_geometrica(razoes)
        energia = sum(t * watts for t in tempos) / 1000           # kJ para rodar a suite
        resumo[nome] = (gm, media_aritmetica(tempos), energia, gm / watts)
        print(f"{nome:22s} " + " ".join(f"{x:7.2f}" for x in razoes) +
              f"  {gm:5.2f}  {media_aritmetica(tempos):6.1f}  {energia:9.1f}  {gm/watts:6.3f}")
    print("\nRanking por media geometrica (maior = melhor):", " > ".join(sorted(resumo, key=lambda n: -resumo[n][0])))
    print("Ranking por perf/W:                          ", " > ".join(sorted(resumo, key=lambda n: -resumo[n][3])))
    print("Ranking por energia (menor = melhor):        ", " > ".join(sorted(resumo, key=lambda n: resumo[n][2])))

    print("\nPegadinha: media aritmetica de razoes depende da referencia")
    x, y = [1, 1000], [10, 100]                                   # tempos de X e Y em dois programas
    r_yx = [b / a for a, b in zip(x, y)]                          # Y normalizado por X
    r_xy = [a / b for a, b in zip(x, y)]                          # X normalizado por Y
    print(f"  tempo(Y)/tempo(X) = {r_yx} -> AM = {media_aritmetica(r_yx):.2f} | GM = {media_geometrica(r_yx):.2f}")
    print(f"  tempo(X)/tempo(Y) = {r_xy} -> AM = {media_aritmetica(r_xy):.2f} | GM = {media_geometrica(r_xy):.2f}")
    print("  (AM sugere que cada uma e 5x pior que a outra; GM diz que empatam)")

    print("\nContadores de hardware (valores ilustrativos, como em 'perf stat')")
    contadores = {"A (alto desempenho)": (2.7e11, 9.0e10, 30.0), "B (eficiente)": (2.7e11, 1.2e11, 48.0)}
    for nome, (instr, ciclos, t) in contadores.items():
        print(f"  {nome:22s} IPC = {instr/ciclos:4.2f} | CPI = {ciclos/instr:4.2f} | f = {ciclos/t/1e9:4.2f} GHz | {instr/t/1e9:5.2f} GIPS")
```

## Resultado esperado
Saída real da execução (conferida):
```text
processador             compre  compil  xadrez  fisica  algebr  banco_   GM    AM(t)  energia(kJ)  perf/W
A (alto desempenho)       5.00    4.44    5.36    7.50    8.33    5.45   5.86    30.8       17.6   0.062
B (eficiente)             3.57    3.64    3.75    4.29    3.12    4.80   3.82    49.7        8.9   0.127
C (embarcado)             0.67    0.65    0.68    0.60    0.42    0.63   0.60   328.3        9.8   0.120

Ranking por media geometrica (maior = melhor): A (alto desempenho) > B (eficiente) > C (embarcado)
Ranking por perf/W:                           B (eficiente) > C (embarcado) > A (alto desempenho)
Ranking por energia (menor = melhor):         B (eficiente) > C (embarcado) > A (alto desempenho)

Pegadinha: media aritmetica de razoes depende da referencia
  tempo(Y)/tempo(X) = [10.0, 0.1] -> AM = 5.05 | GM = 1.00
  tempo(X)/tempo(Y) = [0.1, 10.0] -> AM = 5.05 | GM = 1.00
  (AM sugere que cada uma e 5x pior que a outra; GM diz que empatam)

Contadores de hardware (valores ilustrativos, como em 'perf stat')
  A (alto desempenho)    IPC = 3.00 | CPI = 0.33 | f = 3.00 GHz |  9.00 GIPS
  B (eficiente)          IPC = 2.25 | CPI = 0.44 | f = 2.50 GHz |  5.62 GIPS
```

> [!warning] Dados sintéticos
> Os números acima são **inventados para praticar**; não representam processadores reais. Substitua por medições próprias.

**Como interpretar:** o processador **A** é o mais rápido (maior GM, $5{,}86$), mas **B** é o mais **eficiente** (menor energia da suíte e maior desempenho/W): **o "melhor" depende da métrica**. **C** perde em desempenho, mas ganha de A em energia e perf/W. Na pegadinha, as médias aritméticas ($5{,}05$) dizem que cada máquina é "5× pior" que a outra, enquanto a geométrica ($1{,}00$) mostra o empate coerente ([[Benchmarks]]). Os contadores ilustram [[Equação de desempenho da CPU]]: A tem IPC maior **e** clock maior.

## Desafio extra
- Meça **3 programas seus** (por exemplo, ordenação, multiplicação de matrizes, compressão) em **duas máquinas** e repita a análise com dados reais.
- Acrescente a **dispersão** (desvio-padrão e *outliers*) das repetições e intervalos de confiança.
- Inclua o **modelo Roofline** ([[Desempenho paralelo e modelo Roofline]]) e classifique cada programa como limitado por memória ou computação.
- Compare **compiladores/flags** (`-O0`, `-O2`, `-O3`) como se fossem "processadores" na tabela.
- Estime **custo total de propriedade** (energia + preço) por tarefa.

## Conceitos relacionados
[[Benchmarks]] · [[Equação de desempenho da CPU]] · [[CPI e IPC]] · [[MIPS e FLOPS]] · [[Clock, potência e energia]] · [[Desempenho paralelo e modelo Roofline]]

↩ [[MOC 17 - Projetos Práticos - Arquitetura de Computadores]] · Próximo (extra): [[Projeto 11 - Simulador de preditores de desvios]]
