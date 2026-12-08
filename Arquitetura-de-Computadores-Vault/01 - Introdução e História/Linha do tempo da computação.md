---
titulo: "Linha do tempo da computação"
aliases:
  - "Marcos históricos"
  - "Cronologia"
tags:
  - "arquiteturadecomputadores"
  - "introducao"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Gerações de computadores]]"
  - "[[Arquitetura de von Neumann]]"
  - "[[Lei de Moore]]"
---

# Linha do tempo da computação

## Definição
Sequência de marcos que levaram do cálculo mecânico às arquiteturas atuais.

## Como funciona
```mermaid
timeline
    title Marcos da Arquitetura de Computadores
    1642 : Pascalina (calculadora mecânica)
    1837 : Máquina Analítica de Babbage (projeto)
    1936 : Máquina de Turing
    1945 : ENIAC : Relatório de von Neumann sobre o EDVAC
    1947 : Transistor (Bell Labs)
    1948 : Manchester Baby (primeiro programa armazenado)
    1958 : Circuito integrado (Kilby)
    1964 : IBM System/360
    1971 : Intel 4004
    1978 : Intel 8086 (origem do x86)
    1981 : IBM PC
    1985 : ARM1
    2005 : Multicore em PCs
    2010 : Início do RISC-V (Berkeley)
    2020 : Apple M1 (SoC ARM em desktops)
```

| Ano | Marco | Importância |
|---|---|---|
| 1945 | EDVAC / von Neumann | Formaliza o programa armazenado em memória |
| 1947 | Transistor | Substitui válvulas |
| 1964 | IBM S/360 | Separa arquitetura de implementação |
| 1971 | Intel 4004 | Primeiro microprocessador comercial (4 bits, 2.300 transistores) |
| ~1980–85 | RISC (IBM 801, Berkeley RISC, MIPS) | Instruções simples e pipeline |
| 2005 | Multicore | Fim da corrida por clock |
| 2010+ | RISC-V | ISA aberta |

## Exemplo resolvido
**Quantos anos entre o Intel 4004 e o Apple M1?** $2020 - 1971 = 49$ anos.
Transistores: de $2\,300$ para cerca de $16\times 10^{9}$ no M1.

$$\frac{16\times 10^{9}}{2\,300} \approx 6{,}96\times 10^{6}$$

Em 49 anos com dobra a cada $T$ anos: $\log_2(6{,}96\times 10^{6}) \approx 22{,}7$ dobras $\Rightarrow T = 49/22{,}7 \approx 2{,}2$ anos — coerente com a [[Lei de Moore]].

## Erros comuns
> [!warning] Cuidado
> - O ENIAC **não** era de programa armazenado (era reprogramado por cabos e chaves); o conceito vem do EDVAC e da Manchester Baby.
> - Atribuir a invenção do "circuito integrado" a uma pessoa só: Kilby (1958) e Noyce (1959) desenvolveram versões independentes.

## Dicas de prova
> [!question] Como cai
> Datas redondas costumam cair: 1945 (von Neumann), 1947 (transistor), 1971 (4004), 1978 (8086).

## Resumo
Marcos-chave: programa armazenado (1945–48), transistor (1947), CI (1958), S/360 (1964), microprocessador (1971), RISC (anos 80), multicore (2005), RISC-V (2010).

↩ [[MOC 01 - Introdução e História]]
