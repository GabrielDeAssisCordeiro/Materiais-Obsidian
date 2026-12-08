---
titulo: "Benchmarks"
aliases:
  - "SPEC"
  - "Geekbench"
  - "LINPACK"
  - "MLPerf"
  - "CoreMark"
  - "Média geométrica"
tags:
  - "arquiteturadecomputadores"
  - "desempenho"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[MIPS e FLOPS]]"
  - "[[Equação de desempenho da CPU]]"
  - "[[MOC 16 - Arquiteturas Modernas]]"
---

# Benchmarks

## Definição
**Benchmark** é um programa (ou conjunto) padronizado usado para medir e comparar desempenho em condições controladas, representando cargas de trabalho reais.

## Como funciona
Tipos (do menos ao mais realista): **kernels** (trecho pequeno), **sintéticos** (Dhrystone, Whetstone), **aplicações reais** e **suítes**.

| Benchmark | Foco |
|---|---|
| **SPEC CPU** (SPECint / SPECfp) | CPU, compilador e memória (inteiro e ponto flutuante) |
| **LINPACK / HPL** | Álgebra linear densa; ranking TOP500 |
| **CoreMark** | Microcontroladores |
| **Geekbench, Cinebench, PassMark** | Comparações de consumo |
| **MLPerf** | Treino e inferência de IA |
| **TPC** | Bancos de dados e transações |

**Resumo de resultados:** razões de desempenho em relação a uma máquina de referência, combinadas por **média geométrica**:

$$GM = \left(\prod_{i=1}^{n} r_i\right)^{1/n}$$

A média geométrica é consistente: a razão entre as médias geométricas de duas máquinas **não depende da referência** escolhida.

```mermaid
flowchart LR
    R["Máquina de referência"] --> RATIO["razões r_i = T_ref / T_i"] --> GM["média geométrica"] --> SCORE["Pontuação"]
```

## Exemplo resolvido
Razões de uma máquina em 3 programas: $4$, $9$, $16$.
- Média aritmética: $(4+9+16)/3 = 9{,}67$.
- Média geométrica: $(4\cdot9\cdot16)^{1/3} = 576^{1/3} \approx 8{,}32$.

Tempo: se a referência leva $100$ s e a máquina leva $25$ s, $r = 100/25 = 4$.

**Cuidados na medição:** mesma versão de compilador e flags; repetir execuções; controlar temperatura/*throttling*; reportar configuração (memória, SO, frequência).

## Erros comuns
> [!warning] Cuidado
> - Escolher só os benchmarks em que a máquina vai bem (*cherry-picking*).
> - Otimizar o compilador para o benchmark (Dhrystone é o caso clássico).
> - Usar média aritmética de razões.
> - Comparar resultados de versões diferentes da suíte.

## Dicas de prova
> [!question] Como cai
> "Por que usar a média geométrica?" → resultados normalizados; independente da máquina de referência.

## Resumo
Benchmarks padronizam comparações; use suítes realistas, razões e média geométrica, e reporte a configuração.

↩ [[MOC 07 - Desempenho]] · Próximo: [[Clock, potência e energia]]
