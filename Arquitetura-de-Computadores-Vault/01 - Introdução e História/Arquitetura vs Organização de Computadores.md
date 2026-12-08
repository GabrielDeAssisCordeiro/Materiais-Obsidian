---
titulo: "Arquitetura vs Organização de Computadores"
aliases:
  - "Arquitetura e Organização"
  - "Computer Architecture vs Organization"
tags:
  - "arquiteturadecomputadores"
  - "introducao"
  - "fundamentos"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Componentes básicos de um computador]]"
  - "[[Níveis de abstração]]"
  - "[[Gerações de computadores]]"
  - "[[01 - Fundamentos de Arquitetura e Assembly]]"
---

# Arquitetura vs Organização de Computadores

## Definição
- **Arquitetura** (de computadores): conjunto de atributos **visíveis ao programador** — o conjunto de instruções (ISA), tipos de dados, número e função dos registradores, modos de endereçamento, mecanismos de E/S.
- **Organização**: como esses atributos são **implementados** — sinais de controle, interfaces, tecnologia de memória, largura dos barramentos, pipeline, caches.

> [!tip] Regra prática
> Se mudar o item **quebra o programa binário**, é arquitetura. Se o programa roda igual (só mais rápido ou mais lento), é organização.

## Como funciona
Uma mesma arquitetura pode ter várias organizações. O marco histórico é a família **IBM System/360 (1964)**: modelos de preços e velocidades muito diferentes executavam o **mesmo** software, pois compartilhavam a ISA, mas tinham organizações distintas.

```mermaid
flowchart TB
    ISA["ISA (arquitetura)\nex.: RISC-V RV64I"] --> O1["Organização A\nmulticiclo, sem cache"]
    ISA --> O2["Organização B\npipeline de 5 estágios"]
    ISA --> O3["Organização C\nsuperescalar, fora de ordem"]
```

Na literatura moderna, o termo **microarquitetura** costuma designar a organização interna de uma implementação específica (ex.: Zen 4, Cortex-A78).

## Exemplo resolvido
**Pergunta:** a instrução `mul` (multiplicação) existe na ISA. O processador A a executa em um multiplicador dedicado de 3 ciclos; o processador B, sem hardware, usa somas repetidas para $a \times b$ com $b = 200$.

- Arquitetura: **idêntica** (ambos têm `mul`, mesma codificação, mesmo resultado).
- Organização: **diferente**.
- Custo A: 3 ciclos. Custo B (somas sucessivas, 1 ciclo cada): $200$ ciclos.
- Razão: $\dfrac{200}{3} \approx 66{,}7\times$ mais lento em B — mas o programa não precisa ser recompilado.

## Erros comuns
> [!warning] Cuidado
> - Confundir "arquitetura" (ISA) com "arquitetura de um chip específico" (microarquitetura).
> - Achar que dois processadores com a mesma frequência têm o mesmo desempenho: a organização muda o CPI.
> - Dizer que "x86 é uma organização": x86 é **arquitetura** (ISA).

## Dicas de prova
> [!question] Como cai
> Perguntas do tipo "classifique como arquitetura ou organização": *número de registradores* → arquitetura; *tamanho da cache L1* → organização; *modos de endereçamento* → arquitetura; *tecnologia de memória (DRAM/SRAM)* → organização; *sinal de controle da ULA* → organização.

## Resumo
- Arquitetura = visão do programador (ISA). Organização = implementação.
- Mesma arquitetura pode ter muitas organizações (IBM S/360, x86, ARM, RISC-V).
- Compatibilidade binária depende da arquitetura, não da organização.

## Veja também

- [[01 - Fundamentos de Arquitetura e Assembly]]

↩ [[MOC 01 - Introdução e História]] · Ver também [[Níveis de abstração]] · [[MOC 04 - Arquitetura do Conjunto de Instruções]]
