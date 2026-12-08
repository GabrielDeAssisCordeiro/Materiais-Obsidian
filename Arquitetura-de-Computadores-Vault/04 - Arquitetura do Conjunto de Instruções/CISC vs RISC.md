---
titulo: "CISC vs RISC"
aliases:
  - "CISC"
  - "RISC"
  - "Complex Instruction Set"
  - "Reduced Instruction Set"
tags:
  - "arquiteturadecomputadores"
  - "isa"
  - "comparacao"
  - "desempenho"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Arquitetura x86]]"
  - "[[Arquitetura ARM]]"
  - "[[Arquitetura RISC-V]]"
  - "[[MOC 07 - Desempenho]]"
---

# CISC vs RISC

## Definição
- **CISC** (*Complex Instruction Set Computer*): muitas instruções, algumas complexas (operam na memória, múltiplos ciclos), tamanho variável. Ex.: x86.
- **RISC** (*Reduced Instruction Set Computer*): poucas instruções simples, tamanho fixo, load-store, muitos registradores. Ex.: RISC-V, ARM, MIPS.

## Como funciona

| Critério | CISC | RISC |
|---|---|---|
| Instruções | Muitas, complexas | Poucas, simples |
| Tamanho | Variável | Fixo (em geral) |
| Operandos em memória | Sim | Só `load`/`store` |
| Registradores | Poucos (histórico) | Muitos (32+) |
| Modos de endereçamento | Muitos | Poucos |
| Decodificação | Complexa | Simples |
| Pipeline | Mais difícil | Natural |
| Código | Mais denso | Mais instruções |

Equação de desempenho ([[MOC 07 - Desempenho]]):

$$T_{CPU} = IC \times CPI \times T_{clk}$$

RISC reduz CPI e $T_{clk}$ ao custo de maior $IC$; CISC reduz $IC$ ao custo de CPI maior.

> [!info] Hoje a fronteira é difusa
> CPUs x86 modernas **traduzem** instruções x86 em *micro-operações* (µops) simples, executadas em um núcleo de estilo RISC. Processadores ARM e RISC-V de alto desempenho adicionaram instruções mais ricas.

## Exemplo resolvido
Mesmo programa a $2$ GHz:
- CISC: $IC=1\,000$, $CPI=4$ → $1\,000\times4/(2\times10^{9}) = 2\,\mu s$.
- RISC: $IC=1\,500$, $CPI=1{,}5$ → $1\,500\times1{,}5/(2\times10^{9}) = 1{,}125\,\mu s$.

$$\text{Speedup} = \frac{2}{1{,}125} \approx 1{,}78$$

O RISC executa $50\%$ mais instruções, mas é $\approx 1{,}78\times$ mais rápido neste cenário hipotético.

## Erros comuns
> [!warning] Cuidado
> - Dizer que "RISC é sempre mais rápido": depende de IC, CPI e clock.
> - Achar que "reduzido" significa poucas instruções: é **simplicidade** das instruções.
> - Ignorar a tradução em µops no x86 moderno.

## Dicas de prova
> [!question] Como cai
> Comparar dois processadores por $IC\times CPI\times T_{clk}$ e listar 3 diferenças entre CISC e RISC.

## Resumo
CISC: densidade e modos ricos. RISC: simplicidade, pipeline e regularidade. A equação $IC\times CPI\times T$ decide o desempenho.

↩ [[MOC 04 - Arquitetura do Conjunto de Instruções]] · Próximo: [[Arquitetura x86]]
