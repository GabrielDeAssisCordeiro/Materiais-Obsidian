---
titulo: "Home - Arquitetura de Computadores"
aliases: []
tags:
  - "arquiteturadecomputadores"
tipo: "moc"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Índice - Arquitetura de Computadores]]"
  - "[[Trilha de aprendizado - Arquitetura de Computadores]]"
  - "[[Glossário]]"
  - "[[Mapa Geral do Computador.canvas]]"
  - "[[Hierarquia de Memória.canvas]]"
---

# Home - Arquitetura de Computadores

> [!tip] Comece aqui
> 1. Escolha uma trilha em [[Trilha de aprendizado - Arquitetura de Computadores]].
> 2. Consulte o [[Glossário]] sempre que um termo for novo.
> 3. Visualize o panorama no canvas [[Mapa Geral do Computador.canvas]].

## Mapa do conteúdo

| Pasta | MOC | Tema |
|---|---|---|
| 00 | [[Índice - Arquitetura de Computadores]] | Home, trilhas, glossário |
| 01 | [[MOC 01 - Introdução e História]] | Gerações, Moore, von Neumann × Harvard |
| 02 | [[MOC 02 - Representação de Dados]] | Numeração, complemento de dois, IEEE 754, endianness |
| 03 | [[MOC 03 - Lógica Digital]] | Portas, álgebra booleana, flip-flops, ULA |
| 04 | [[MOC 04 - Arquitetura do Conjunto de Instruções]] | ISA, formatos, CISC × RISC, RISC-V |
| 05 | [[MOC 05 - Linguagem de Máquina e Assembly]] | Registradores, pilha, funções |
| 06 | [[MOC 06 - Processador]] | Caminho de dados, controle, microprogramação |
| 07 | [[MOC 07 - Desempenho]] | CPI, Amdahl, benchmarks, potência |
| 08 | [[MOC 08 - Pipeline]] | Estágios, hazards, forwarding |
| 09 | [[MOC 09 - Paralelismo no Nível de Instrução]] | Superescalar, fora de ordem, VLIW, SMT |
| 10 | [[MOC 10 - Hierarquia de Memória]] | RAM, SRAM, DRAM, localidade |
| 11 | [[MOC 11 - Memória Cache]] | Mapeamento, substituição, coerência |
| 12 | [[MOC 12 - Memória Virtual]] | Paginação, TLB, falta de página |
| 13 | [[MOC 13 - Entrada e Saída]] | Barramentos, interrupções, DMA, PCIe |
| 14 | [[MOC 14 - Armazenamento]] | HDD, SSD, RAID |
| 15 | [[MOC 15 - Multiprocessadores e Paralelismo]] | Multicore, Flynn, GPUs, consistência |
| 16 | [[MOC 16 - Arquiteturas Modernas]] | SoC, TPU/NPU, nuvem, quântica |
| 17 | [[MOC 17 - Projetos Práticos - Arquitetura de Computadores]] | 10+ projetos |
| 18 | [[MOC 18 - Exercícios - Arquitetura de Computadores]] | Exercícios com gabarito |
| 19 | [[MOC 19 - Referências - Arquitetura de Computadores]] | Cheatsheets, tabelas, bibliografia |
| Templates | [[MOC - Templates]] | Modelos de notas |

## Mapas visuais (Canvas)
- [[Mapa Geral do Computador.canvas]]: visão geral do computador
- [[Hierarquia de Memória.canvas]]: mapa da hierarquia de memória e da cache (pasta 10)

## Visão geral do aprendizado

```mermaid
flowchart LR
    A[Fundamentos\n01-03] --> B[ISA e Assembly\n04-05]
    B --> C[Processador e Desempenho\n06-08]
    C --> D[Paralelismo e Memória\n09-12]
    D --> E[E/S, Armazenamento e Multiprocessadores\n13-15]
    E --> F[Arquiteturas Modernas\n16]
    F --> G[Projetos e Exercícios\n17-18]
```

> [!question] Como saber se estou pronto para avançar?
> Se você consegue resolver os exercícios da pasta atual sem consultar o gabarito, siga para a próxima.

