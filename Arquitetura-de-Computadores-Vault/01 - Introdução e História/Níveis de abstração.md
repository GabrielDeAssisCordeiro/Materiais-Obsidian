---
titulo: "Níveis de abstração"
aliases:
  - "Camadas de um computador"
  - "Máquina multinível"
tags:
  - "arquiteturadecomputadores"
  - "introducao"
  - "fundamentos"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Arquitetura vs Organização de Computadores]]"
  - "[[Componentes básicos de um computador]]"
  - "[[MOC 04 - Arquitetura do Conjunto de Instruções]]"
---

# Níveis de abstração

## Definição
Um computador é visto como uma **pilha de camadas**; cada nível esconde os detalhes do inferior e oferece uma interface ao superior. A ISA é a fronteira entre hardware e software.

## Como funciona
```mermaid
flowchart TB
    N7["Aplicações (navegador, jogo)"] --> N6["Linguagem de alto nível (C, Python)"]
    N6 --> N5["Compilador / interpretador"]
    N5 --> N4["Sistema operacional"]
    N4 --> N3["ISA — Arquitetura do conjunto de instruções"]
    N3 --> N2["Microarquitetura (pipeline, caches, unidade de controle)"]
    N2 --> N1["Lógica digital (portas, flip-flops)"]
    N1 --> N0["Dispositivos (transistores) e física"]
```

| Nível | Quem usa | Exemplo |
|---|---|---|
| Aplicação | Usuário | Editor de texto |
| Alto nível | Programador | `a = b + c;` |
| ISA | Compilador / SO | `add x5, x6, x7` |
| Microarquitetura | Projetista de CPU | Pipeline de 5 estágios |
| Lógica digital | Projetista de circuitos | Somador completo |
| Dispositivos | Fabricante | Transistor CMOS |

> [!info] Abstração = isolamento
> Trocar a microarquitetura **sem alterar a ISA** mantém o software funcionando.

## Exemplo resolvido
Traduzindo `a = b + c;` pelos níveis (RISC-V, `a`,`b`,`c` em `x5`,`x6`,`x7`):

1. Alto nível: `a = b + c;`
2. Assembly: `add x5, x6, x7`
3. Linguagem de máquina (formato R): `funct7=0000000 | rs2=00111 | rs1=00110 | funct3=000 | rd=00101 | opcode=0110011`
4. Hexadecimal: `0x007302B3`
5. Microarquitetura: busca, decodifica, lê `x6` e `x7`, ULA soma, escreve `x5`.
6. Lógica: somadores completos encadeados e multiplexadores.

## Erros comuns
> [!warning] Cuidado
> - Pular níveis: a ISA **não** é o hardware; é o contrato que o hardware cumpre.
> - Esquecer que o compilador também é um nível que influencia o desempenho.

## Dicas de prova
> [!question] Como cai
> "Em qual nível está a interface hardware/software?" → ISA.

## Resumo
Cada camada usa a de baixo e esconde seus detalhes. ISA separa software de hardware; microarquitetura e lógica implementam a ISA.

↩ [[MOC 01 - Introdução e História]] · Fechamento da pasta: volte ao [[Home - Arquitetura de Computadores]]
