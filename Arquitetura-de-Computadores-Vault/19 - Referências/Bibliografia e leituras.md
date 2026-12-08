---
titulo: "Bibliografia e leituras"
aliases:
  - "Bibliografia e leituras"
tags:
  - "arquiteturadecomputadores"
  - "referencia"
tipo: "referencia"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Home - Arquitetura de Computadores]]"
  - "[[Trilha de aprendizado - Arquitetura de Computadores]]"
---

# Bibliografia e leituras

> [!info] Nota
> Edições e disponibilidade mudam; confira a edição mais recente antes de comprar. Esta lista é de **recomendações de estudo**, não de fontes copiadas neste vault.

## Livros-texto principais
| Obra | Autores | Para quê |
|---|---|---|
| *Computer Organization and Design: RISC-V Edition* (em português: *Organização e Projeto de Computadores*) | D. Patterson, J. Hennessy | Base de todo o vault: RISC-V, caminho de dados, pipeline, cache, paralelismo |
| *Computer Architecture: A Quantitative Approach* | J. Hennessy, D. Patterson | Nível avançado: ILP, memória, paralelismo, DSAs, Roofline |
| *Structured Computer Organization* (*Organização Estruturada de Computadores*) | A. Tanenbaum, T. Austin | Visão em camadas, ISA, microprogramação |
| *Computer Organization and Architecture* (*Arquitetura e Organização de Computadores*) | W. Stallings | Cobertura ampla, boa para provas |
| *Digital Design and Computer Architecture: RISC-V Edition* | S. Harris, D. Harris | Lógica digital → microarquitetura (com HDL) |
| *Computer Systems: A Programmer's Perspective* | R. Bryant, D. O'Hallaron | Visão do programador: assembly, cache, memória virtual, E/S |
| *Digital Logic and Computer Design* | M. Morris Mano | Lógica digital |

## Artigos e palestras clássicas
- G. Moore (1965), "Cramming More Components onto Integrated Circuits".
- G. Amdahl (1967), "Validity of the Single Processor Approach to Achieving Large Scale Computing Capabilities".
- R. Tomasulo (1967), "An Efficient Algorithm for Exploiting Multiple Arithmetic Units".
- J. Backus (1978), "Can Programming Be Liberated from the von Neumann Style?" (Palestra do Prêmio Turing, 1977).
- D. Patterson e D. Ditzel (1980), "The Case for the Reduced Instruction Set Computer".
- N. Jouppi et al. (2017), "In-Datacenter Performance Analysis of a Tensor Processing Unit".
- J. Hennessy e D. Patterson, "A New Golden Age for Computer Architecture" (Palestra do Prêmio Turing, 2018).
- S. Williams, A. Waterman, D. Patterson (2009), "Roofline: An Insightful Visual Performance Model".

## Especificações e manuais
- **RISC-V**: especificações do ISA não privilegiado e privilegiado (riscv.org).
- **Intel** Software Developer's Manual; **AMD** Architecture Programmer's Manual.
- **Arm** Architecture Reference Manual (A-profile).
- **IEEE 754** (ponto flutuante); **JEDEC** (DDR/LPDDR/HBM); especificações **PCIe**, **USB**, **NVMe**.

## Cursos abertos
- MIT 6.004 (Computation Structures); UC Berkeley CS61C (Great Ideas in Computer Architecture); ETH Zürich *Digital Design and Computer Architecture* (O. Mutlu); Nand2Tetris (do zero ao computador).

## Mapa leitura × vault
| Tópico | Capítulo/área típica nos livros | Pasta do vault |
|---|---|---|
| Representação de dados | Aritmética computacional | [[MOC 02 - Representação de Dados]] |
| Lógica digital | Lógica e ULA | [[MOC 03 - Lógica Digital]] |
| ISA / Assembly | Instruções: linguagem do computador | [[MOC 04 - Arquitetura do Conjunto de Instruções]] · [[MOC 05 - Linguagem de Máquina e Assembly]] |
| Processador e pipeline | O processador | [[MOC 06 - Processador]] · [[MOC 08 - Pipeline]] |
| Desempenho | Fundamentos quantitativos | [[MOC 07 - Desempenho]] |
| Memória | Hierarquia de memória | [[MOC 10 - Hierarquia de Memória]] · [[MOC 11 - Memória Cache]] · [[MOC 12 - Memória Virtual]] |
| Paralelismo | Multiprocessadores, GPUs, DSAs | [[MOC 15 - Multiprocessadores e Paralelismo]] · [[MOC 16 - Arquiteturas Modernas]] |

↩ [[MOC 19 - Referências - Arquitetura de Computadores]]
