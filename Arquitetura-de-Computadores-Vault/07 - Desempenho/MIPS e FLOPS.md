---
titulo: "MIPS e FLOPS"
aliases:
  - "MIPS"
  - "FLOPS"
  - "GFLOPS"
  - "TFLOPS"
  - "Desempenho de pico"
tags:
  - "arquiteturadecomputadores"
  - "desempenho"
  - "calculo"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Equação de desempenho da CPU]]"
  - "[[Benchmarks]]"
  - "[[MOC 15 - Multiprocessadores e Paralelismo]]"
---

# MIPS e FLOPS

## Definição
- **MIPS** (milhões de instruções por segundo): $\text{MIPS} = \dfrac{IC}{T\times10^{6}} = \dfrac{f}{CPI\times10^{6}}$.
- **FLOPS**: operações de ponto flutuante por segundo (GFLOPS $=10^9$, TFLOPS $=10^{12}$).

## Como funciona
**FLOPS de pico:**

$$\text{FLOPS}_{pico} = n_{núcleos}\times f \times \frac{\text{FLOPs}}{\text{ciclo/núcleo}}$$

Um núcleo com 2 unidades FMA de 256 bits (4 `double` cada; FMA = 2 FLOPs): $2\times4\times2 = 16$ FLOPs/ciclo em dupla precisão.

> [!warning] Por que MIPS engana
> - Instruções de ISAs diferentes fazem trabalhos diferentes.
> - Varia com o programa (mesma máquina, MIPS diferente).
> - Pode **subir** enquanto o desempenho real **cai**.

## Exemplo resolvido
**MIPS:** $f = 2$ GHz, $CPI = 1{,}7$ → $\text{MIPS} = \dfrac{2000}{1{,}7} \approx 1\,176$.

**Armadilha:** programa em $A$: $100$ M instruções em $1$ s → $100$ MIPS. Em $B$ (ISA mais simples): $200$ M instruções em $1{,}5$ s → $133$ MIPS. $B$ "tem mais MIPS", mas é $1{,}5\times$ **mais lento**.

**FLOPS de pico:** 8 núcleos, $3$ GHz, 16 FLOPs/ciclo:
$$8\times3\times10^{9}\times16 = 384\text{ GFLOPS}$$
O desempenho real depende de memória e vetorização (ver [[Gargalo de von Neumann]]).

## Erros comuns
> [!warning] Cuidado
> - Comparar máquinas de ISAs diferentes por MIPS.
> - Tomar FLOPS de pico como desempenho sustentado.
> - Confundir FLOPS (operações) com FLOPs (plural de FLOP, quantidade).

## Dicas de prova
> [!question] Como cai
> Calcular MIPS a partir de $f$ e CPI, e explicar uma limitação do MIPS.

## Resumo
$\text{MIPS}=f/(CPI\cdot10^6)$; $\text{FLOPS}_{pico}=$ núcleos × $f$ × FLOPs/ciclo; ambos exigem cautela.

↩ [[MOC 07 - Desempenho]] · Próximo: [[Lei de Amdahl]]
