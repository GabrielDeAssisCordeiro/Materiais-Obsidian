---
titulo: "Hazards estruturais"
aliases:
  - "Structural hazard"
  - "Conflito de recurso"
tags:
  - "arquiteturadecomputadores"
  - "pipeline"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Pipeline de 5 estágios RISC-V]]"
  - "[[von Neumann vs Harvard]]"
  - "[[Hazards de dados]]"
---

# Hazards estruturais

## Definição
**Hazard estrutural** ocorre quando duas instruções em estágios diferentes precisam do **mesmo recurso de hardware no mesmo ciclo**.

## Como funciona
Exemplo clássico: **memória única** para instruções e dados. Quando um `lw`/`sw` está em MEM, a busca (IF) de uma instrução posterior no mesmo ciclo disputa a memória.

| Ciclo | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| `lw` | IF | ID | EX | **MEM** | WB | | |
| i+1 | | IF | ID | EX | MEM | WB | |
| i+2 | | | IF | ID | EX | MEM | WB |
| i+3 | | | | **IF** ✗ | | | |

No ciclo 4, `lw` (MEM) e i+3 (IF) usam a memória → i+3 espera 1 ciclo (**bolha**).

**Soluções:**
1. **Duplicar o recurso:** memórias/caches de instruções e de dados separadas (Harvard modificada — [[von Neumann vs Harvard]]).
2. Banco de registradores com 2 leituras + 1 escrita simultâneas.
3. Somadores dedicados (PC+4, desvio) separados da ULA.
4. Como último recurso, **stall** (bolha).

## Exemplo resolvido
Memória única, $30\%$ das instruções são `lw/sw`; cada uma causa 1 stall:

$$CPI = 1 + 0{,}30\times1 = 1{,}30$$

A máquina com caches I/D separadas tem $CPI = 1{,}0$ (para este efeito): $1{,}30/1{,}0 = 1{,}30\times$ mais lenta sem a separação.

## Erros comuns
> [!warning] Cuidado
> - Achar que hazards estruturais ocorrem só em memória: também em ULAs únicas, unidades de divisão não pipelinadas e portas do banco de registradores.
> - Confundir com hazards de dados: aqui **não há dependência de valor**, só disputa de hardware.

## Dicas de prova
> [!question] Como cai
> "Por que o pipeline RISC usa memórias de instruções e dados separadas?" → evitar hazard estrutural em IF × MEM.

## Resumo
Conflito por recurso no mesmo ciclo; resolve-se duplicando hardware ou inserindo bolha.

↩ [[MOC 08 - Pipeline]] · Próximo: [[Hazards de dados]]
