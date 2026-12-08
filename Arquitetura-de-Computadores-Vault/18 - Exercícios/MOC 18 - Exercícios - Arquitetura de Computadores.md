---
titulo: "MOC 18 - Exercícios - Arquitetura de Computadores"
aliases:
  - "MOC 18"
  - "18 - MOC Exercícios"
tags:
  - "arquiteturadecomputadores"
  - "exercicios"
tipo: "moc"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Home - Arquitetura de Computadores]]"
  - "[[MOC 17 - Projetos Práticos - Arquitetura de Computadores]]"
  - "[[MOC 19 - Referências - Arquitetura de Computadores]]"
---

# MOC 18 - Exercícios - Arquitetura de Computadores

> [!info] Objetivo
> **142 exercícios** em 13 notas, por nível (iniciante, intermediário, avançado), todos com **gabarito e resolução passo a passo** em caixas recolhíveis. Os valores numéricos (conversões, CPI, cache, pipeline, TLB, RAID…) foram **conferidos por código**.

## 🟢 Iniciante (45 exercícios)
Conceitos e cálculos diretos.

| Nota | Tema | Exercícios |
|---|---|---|
| [[Exercícios Iniciante 1 - Representação de dados]] | Representação de dados | 11 |
| [[Exercícios Iniciante 2 - Lógica digital]] | Lógica digital | 11 |
| [[Exercícios Iniciante 3 - ISA e assembly RISC-V]] | ISA e assembly RISC-V | 12 |
| [[Exercícios Iniciante 4 - Fundamentos, desempenho e memória]] | Fundamentos, desempenho e memória | 11 |

## 🟡 Intermediário (56 exercícios)
Cálculos combinados, rastreios e projetos de circuitos/código.

| Nota | Tema | Exercícios |
|---|---|---|
| [[Exercícios Intermediário 1 - Dados e lógica]] | Dados e lógica | 11 |
| [[Exercícios Intermediário 2 - Assembly, processador e desempenho]] | Assembly, processador e desempenho | 11 |
| [[Exercícios Intermediário 3 - Pipeline]] | Pipeline | 9 |
| [[Exercícios Intermediário 4 - Cache e memória virtual]] | Cache e memória virtual | 13 |
| [[Exercícios Intermediário 5 - E-S e armazenamento]] | Entrada/saída e armazenamento | 12 |

## 🔴 Avançado (41 exercícios)
Microarquitetura, hierarquia de memória completa, paralelismo e análise de sistemas.

| Nota | Tema | Exercícios |
|---|---|---|
| [[Exercícios Avançado 1 - ILP, fora de ordem e microarquitetura]] | ILP, fora de ordem e microarquitetura | 10 |
| [[Exercícios Avançado 2 - Memória, cache e roofline]] | Memória, cache, memória virtual e Roofline | 11 |
| [[Exercícios Avançado 3 - Paralelismo, consistência e sincronização]] | Paralelismo, consistência e sincronização | 10 |
| [[Exercícios Avançado 4 - Sistemas modernos e análise]] | Sistemas modernos, nuvem, IA e análise | 10 |

## Mapa: da teoria ao exercício

| Quero treinar… | Teoria | Exercícios |
|---|---|---|
| Conversões, complemento de dois, IEEE 754 | [[MOC 02 - Representação de Dados]] | Iniciante 1, Intermediário 1 |
| Portas, Karnaugh, somadores, FSM | [[MOC 03 - Lógica Digital]] | Iniciante 2, Intermediário 1 |
| ISA e assembly RISC-V | [[MOC 04 - Arquitetura do Conjunto de Instruções]] · [[MOC 05 - Linguagem de Máquina e Assembly]] | Iniciante 3, Intermediário 2 |
| Processador e desempenho | [[MOC 06 - Processador]] · [[MOC 07 - Desempenho]] | Iniciante 4, Intermediário 2 |
| Pipeline | [[MOC 08 - Pipeline]] | Intermediário 3 |
| ILP, fora de ordem, SMT | [[MOC 09 - Paralelismo no Nível de Instrução]] | Avançado 1 |
| Cache e memória virtual | [[MOC 11 - Memória Cache]] · [[MOC 12 - Memória Virtual]] | Intermediário 4, Avançado 2 |
| E/S e armazenamento | [[MOC 13 - Entrada e Saída]] · [[MOC 14 - Armazenamento]] | Intermediário 5 |
| Paralelismo e GPUs | [[MOC 15 - Multiprocessadores e Paralelismo]] | Avançado 3 |
| Sistemas modernos, IA, nuvem | [[MOC 16 - Arquiteturas Modernas]] | Avançado 4 |

## Como estudar com estes exercícios
> [!tip] Método recomendado
> 1. **Resolva no papel** antes de abrir o gabarito.
> 2. Compare o **raciocínio** (fórmulas, unidades, casos-limite), não só o número final.
> 3. Refaça os que errou **no dia seguinte** e **uma semana depois**.
> 4. Verifique no código: os [[MOC 17 - Projetos Práticos - Arquitetura de Computadores|projetos]] (cache, TLB, pipeline, emulador) reproduzem vários exercícios.
> 5. Use a **autoavaliação** ao final de cada nota para decidir se avança de nível.

> [!warning] Armadilhas frequentes (todas as notas)
> - Misturar **bit/byte** e **GB/GiB**; esquecer **GHz → Hz**.
> - Esquecer o **+1** do complemento de dois e o **bit de validade** no armazenamento da cache.
> - Calcular a média simples em vez da **ponderada** (CPI) ou da **geométrica** (benchmarks).
> - Usar a taxa de faltas **local** onde se pede a **global**.
> - Contar $5n$ em vez de $n+4$ ciclos no pipeline.

## Plano de 4 semanas (sugestão)
| Semana | Foco |
|---|---|
| 1 | Iniciante 1–4 |
| 2 | Intermediário 1–3 |
| 3 | Intermediário 4–5 e projetos 01–08 |
| 4 | Avançado 1–4 e revisão dos erros |

Cheatsheets e tabelas para consulta durante a resolução: [[MOC 19 - Referências - Arquitetura de Computadores]]

↩ [[Home - Arquitetura de Computadores]] · ⬅ [[MOC 17 - Projetos Práticos - Arquitetura de Computadores]] · ➡ [[MOC 19 - Referências - Arquitetura de Computadores]]
