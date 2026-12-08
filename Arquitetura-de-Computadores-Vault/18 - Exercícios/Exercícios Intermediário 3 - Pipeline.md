---
titulo: "Exercícios Intermediário 3 - Pipeline"
aliases:
  - "Exercícios Intermediário 3 - Pipeline"
tags:
  - "arquiteturadecomputadores"
  - "pipeline"
tipo: "exercicio"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[MOC 08 - Pipeline]]"
---

# Exercícios Intermediário 3 - Pipeline

> [!info] Como usar
> Tente resolver **sem olhar** o gabarito (clique para expandir). Compare o raciocínio, não só o resultado. 
> **Nível:** intermediário · **Tema:** Pipeline · **Exercícios:** 9

> [!tip] Revise antes
> Notas: [[Conceito de pipeline]], [[Pipeline de 5 estágios RISC-V]], [[Hazards de dados]], [[Forwarding]], [[Hazards de controle]], [[Predição de desvios]], [[Desempenho do pipeline]], [[Renomeação de registradores]]. Verifique com o [[Projeto 08 - Simulador de pipeline e hazards]].

### Exercício 1 — Ciclos e CPI

Quantos ciclos leva um pipeline de 5 estágios para executar 40 instruções sem hazards? Qual o CPI?

> [!success]- Gabarito e resolução
> $k+n-1=5+40-1=\mathbf{44}$ ciclos; $CPI=44/40=\mathbf{1{,}1}$.

### Exercício 2 — Estágios desbalanceados

Estágios: IF 200, ID 150, EX 250, MEM 200, WB 100 ps. Calcule o clock do pipeline, o speedup ideal sobre o monociclo e a latência de uma instrução.

> [!success]- Gabarito e resolução
> Monociclo: $200+150+250+200+100=900$ ps. Pipeline: clock $=\max=250$ ps.
> $S_{ideal}=900/250=\mathbf{3{,}6}$ (não 5). Latência $=5\times250=\mathbf{1\,250}$ ps (maior que 900 ps; a vazão é que melhora).

### Exercício 3 — Stalls com e sem forwarding

Para `lw x1,0(x2)` · `add x2,x1,x3` · `sub x4,x2,x1`, monte o diagrama sem forwarding e com forwarding. Quantos ciclos em cada caso?

> [!success]- Gabarito e resolução
> **Sem forwarding** (leitura em ID só após o WB da produtora):
>
> | | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
> |---|---|---|---|---|---|---|---|---|---|---|---|
> | `lw` | IF | ID | EX | MEM | WB | | | | | | |
> | `add` | | IF | ID | ID* | ID* | EX | MEM | WB | | | |
> | `sub` | | | IF | IF* | IF* | ID | ID* | ID* | EX | MEM | WB |
>
> → **11 ciclos** (4 bolhas). `add` espera `x1` (WB no ciclo 5); `sub` espera `x2` (WB do `add` no ciclo 8).
>
> **Com forwarding:**
>
> | | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
> |---|---|---|---|---|---|---|---|---|
> | `lw` | IF | ID | EX | MEM | WB | | | |
> | `add` | | IF | ID | ID* | EX | MEM | WB | |
> | `sub` | | | IF | IF* | ID | EX | MEM | WB |
>
> → **8 ciclos**: só **1 bolha** (load-use: `x1` sai da MEM no ciclo 4; `add` executa no 5, com forwarding de MEM/WB). `sub` recebe `x2` de EX/MEM e `x1` do banco.

### Exercício 4 — Caminhos de forwarding

Em `add x1,x2,x3` · `sub x4,x1,x5` · `or x6,x1,x7` · `and x8,x1,x9`, de onde cada instrução recebe `x1`?

> [!success]- Gabarito e resolução
> - `sub` (EX no ciclo 4): de **EX/MEM** (resultado do `add`).
> - `or` (EX no ciclo 5): de **MEM/WB**.
> - `and` (ID no ciclo 5): lê **do banco** (escrita na 1ª metade do ciclo, leitura na 2ª) — sem forwarding.

### Exercício 5 — CPI com load-use

$25\%$ das instruções são `lw`; $40\%$ delas são seguidas de uma instrução que usa o dado (1 stall). Qual o CPI?

> [!success]- Gabarito e resolução
> Stalls/instrução $=0{,}25\times0{,}40\times1=0{,}10$ → $CPI=\mathbf{1{,}10}$.

### Exercício 6 — Penalidade de desvio

$15\%$ das instruções são desvios, $70\%$ tomados, penalidade de $2$ ciclos. Calcule o CPI para: (a) stall sempre; (b) prever não-tomado; (c) preditor de $92\%$ de acerto.

> [!success]- Gabarito e resolução
> (a) $1+0{,}15\times2=\mathbf{1{,}30}$.
> (b) $1+0{,}15\times0{,}70\times2=\mathbf{1{,}21}$.
> (c) $1+0{,}15\times0{,}08\times2=\mathbf{1{,}024}$.

### Exercício 7 — Preditor de 2 bits

Preditor de 2 bits começando em *fracamente não-tomado* (01). Sequência real: T T N T T T N T. Quantos acertos?

> [!success]- Gabarito e resolução
> | Real | T | T | N | T | T | T | N | T |
> |---|---|---|---|---|---|---|---|---|
> | Estado antes | 01 | 10 | 11 | 10 | 11 | 11 | 11 | 10 |
> | Previsão | N | T | T | T | T | T | T | T |
> | Resultado | erro | acerto | erro | acerto | acerto | acerto | erro | acerto |
>
> (prevê tomado nos estados 10 e 11). **5 acertos em 8** ($62{,}5\%$).

### Exercício 8 — Escalonamento

Reordene para eliminar stalls (com forwarding) e dê os ciclos antes/depois:
```
lw  t1, 0(s0)
add t2, t1, t1
lw  t3, 4(s0)
add t4, t3, t3
sw  t2, 8(s0)
sw  t4, 12(s0)
```

> [!success]- Gabarito e resolução
> Cada `add` logo após seu `lw` gera **1 bolha** (load-use): 2 stalls → $6+4+2=\mathbf{12}$ ciclos.
>
> Reordenado:
> ```
> lw  t1, 0(s0)
> lw  t3, 4(s0)
> add t2, t1, t1
> add t4, t3, t3
> sw  t2, 8(s0)
> sw  t4, 12(s0)
> ```
> Sem stalls: $6+4=\mathbf{10}$ ciclos ($1{,}2\times$ mais rápido).

### Exercício 9 — Classificar dependências

Classifique as dependências: (1) `add x1,x2,x3` (2) `sub x4,x1,x5` (3) `and x1,x6,x7`. Quais causam hazards no pipeline de 5 estágios em ordem?

> [!success]- Gabarito e resolução
> - (1)→(2): **RAW** em `x1`.
> - (1)→(3): **WAW** em `x1`.
> - (2)→(3): **WAR** em `x1` (a 2ª lê `x1`, a 3ª escreve).
>
> No pipeline em ordem, **só o RAW** causa hazard (leituras em ID, escritas em WB, na ordem do programa). WAR e WAW surgem na execução **fora de ordem** e são removidos por **renomeação**.

---

> [!question] Autoavaliação
> Quantos acertou sem consultar? **9/9**: avance de nível. **70–90%**: revise as notas indicadas. **< 70%**: releia as notas e refaça.

↩ [[MOC 18 - Exercícios - Arquitetura de Computadores]] · Próximo: [[Exercícios Intermediário 4 - Cache e memória virtual]]
