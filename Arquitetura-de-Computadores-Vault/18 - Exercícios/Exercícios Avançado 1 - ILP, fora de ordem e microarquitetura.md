---
titulo: "Exercícios Avançado 1 - ILP, fora de ordem e microarquitetura"
aliases:
  - "Exercícios Avançado 1 - ILP"
  - "fora de ordem e microarquitetura"
tags:
  - "arquiteturadecomputadores"
  - "ilp"
  - "pipeline"
tipo: "exercicio"
nivel: "avancado"
criado: "2026-11-22"
relacionados:
  - "[[MOC 09 - Paralelismo no Nível de Instrução]]"
  - "[[MOC 08 - Pipeline]]"
---

# Exercícios Avançado 1 - ILP, fora de ordem e microarquitetura

> [!info] Como usar
> Tente resolver **sem olhar** o gabarito (clique para expandir). Compare o raciocínio, não só o resultado. 
> **Nível:** avançado · **Tema:** ILP, fora de ordem e microarquitetura · **Exercícios:** 10

> [!tip] Revise antes
> Notas: [[ILP e dependências]], [[Renomeação de registradores]], [[Execução fora de ordem]], [[Execução especulativa]], [[Processadores superescalares]], [[Multithreading e SMT]], [[VLIW e EPIC]], [[Limites do ILP e regra de Pollack]], [[Desempenho do pipeline]].

### Exercício 1 — Grafo de dependências

Considere:
```
1: lw  x1, 0(x10)
2: lw  x2, 4(x10)
3: mul x3, x1, x2
4: add x4, x1, x2
5: sub x5, x3, x4
6: lw  x6, 8(x10)
7: add x7, x6, x5
8: sw  x7, 12(x10)
```
(a) Calcule o ILP com latência unitária. (b) Com latências `lw`=3, `mul`=3 e demais 1, qual o tempo mínimo (recursos ilimitados)?

> [!success]- Gabarito e resolução
> (a) Níveis (latência 1): $\{1,2,6\}\to\{3,4\}\to\{5\}\to\{7\}\to\{8\}$ = **5 níveis** → $ILP=8/5=\mathbf{1{,}6}$.
>
> (b) Caminho crítico: $\text{lw}(3)\to\text{mul}(3)\to\text{sub}(1)\to\text{add}(1)\to\text{sw}(1)=\mathbf{9}$ ciclos (os instantes de término: 1,2,6 → 3; 3 → 6; 4 → 4; 5 → 7; 7 → 8; 8 → 9).

### Exercício 2 — Renomeação de registradores

Mapa inicial $x_N\to p_N$; lista livre a partir de $p40$. Renomeie e diga quais dependências desaparecem:
```
1: add x1, x2, x3
2: sub x4, x1, x5
3: add x1, x6, x7
4: mul x8, x1, x4
5: sub x1, x8, x2
```

> [!success]- Gabarito e resolução
> | Original | Renomeada |
> |---|---|
> | 1: `add x1,x2,x3` | `add p40, p2, p3` |
> | 2: `sub x4,x1,x5` | `sub p41, p40, p5` |
> | 3: `add x1,x6,x7` | `add p42, p6, p7` |
> | 4: `mul x8,x1,x4` | `mul p43, p42, p41` |
> | 5: `sub x1,x8,x2` | `sub p44, p43, p2` |
>
> **Eliminadas** (de nome): WAW em `x1` (1→3, 3→5) e WAR em `x1` (2→3, 4→5). **Permanecem** (RAW): 1→2, 2→4, 3→4, 4→5. Ao efetivar 3 e 5 liberam-se $p40$ e $p42$ (mapeamentos antigos de `x1`).

### Exercício 3 — Em ordem × fora de ordem

`lw`: 4 ciclos; demais: 1. Despacho de 1 instrução/ciclo; execução começa no ciclo seguinte ao despacho ou quando os operandos estiverem prontos; unidades ilimitadas.
```
1: lw  x1, 0(x10)
2: add x2, x1, x3
3: lw  x4, 4(x10)
4: add x5, x4, x6
5: sub x7, x8, x9
```
Calcule o tempo total em ordem e fora de ordem.

> [!success]- Gabarito e resolução
> | Instr. | Em ordem (início–fim) | Fora de ordem (início–fim) |
> |---|---|---|
> | 1 `lw` | 2–5 | 2–5 |
> | 2 `add` | 6 | 6 |
> | 3 `lw` | 7–10 (espera a 2) | **4–7** |
> | 4 `add` | 11 | 8 |
> | 5 `sub` | 12 | **6** |
>
> Em ordem: **12 ciclos**. Fora de ordem: **8 ciclos** → speedup $12/8=\mathbf{1{,}5}$. O segundo `lw` e o `sub` **não esperam** o `add` bloqueado; os resultados são efetivados em ordem pelo ROB.

### Exercício 4 — ROB e exceção precisa

No trecho acima, a instrução 3 (`lw`) gera falta de página, mas as instruções 4 e 5 já terminaram fora de ordem. O que acontece? Como o ROB garante exceção precisa?

> [!success]- Gabarito e resolução
> As instruções 4 e 5 já têm resultado no **ROB**, mas **não foram efetivadas** (o *commit* é em ordem). Ao chegar à cabeça do ROB, a instrução 3 sinaliza a exceção: o hardware **descarta (flush)** 4 e 5, restaura o mapa de renomeação, grava `mepc` $=$ PC da instrução 3 e salta para o tratador. Como nenhum efeito de 4 e 5 chegou aos registradores arquiteturais (e *stores* só escrevem no commit), o estado é **como se 1 e 2 tivessem terminado e 3 nem começado**. Após o SO trazer a página, a execução reinicia em 3.

### Exercício 5 — IPC de um superescalar

Núcleo de 4 vias: $CPI_{ideal}=0{,}25$. $18\%$ de desvios com $96\%$ de acerto e penalidade de $14$ ciclos; faltas de cache somam $0{,}08$ de CPI. Calcule CPI e IPC.

> [!success]- Gabarito e resolução
> Desvios: $0{,}18\times0{,}04\times14=0{,}1008$.
> $CPI=0{,}25+0{,}1008+0{,}08=\mathbf{0{,}4308}$ → $IPC=1/0{,}4308\approx\mathbf{2{,}32}$ (58% do pico de 4).

### Exercício 6 — SMT

Um núcleo de 6 vias executa uma thread com $IPC=1{,}8$. Com SMT de 2 threads o IPC agregado é $2{,}5$. Calcule o ganho de vazão e o efeito sobre cada thread.

> [!success]- Gabarito e resolução
> Ganho $=2{,}5/1{,}8=\mathbf{1{,}39}$ ($+39\%$). Cada thread: $2{,}5/2=1{,}25$ → $1{,}25/1{,}8=0{,}69$: **31% mais lenta** individualmente. SMT aumenta a **vazão**, não a latência.

### Exercício 7 — Janela especulativa

A janela tem 192 instruções e há 1 desvio a cada 6: quantos desvios em voo? Qual a probabilidade de que **todos** estejam corretos com acurácia de $97\%$ e de $99{,}5\%$?

> [!success]- Gabarito e resolução
> $192/6=\mathbf{32}$ desvios. $0{,}97^{32}\approx\mathbf{0{,}377}$ ($38\%$); $0{,}995^{32}\approx\mathbf{0{,}852}$ ($85\%$). Pequenas melhorias de acurácia aumentam muito o aproveitamento da janela.

### Exercício 8 — VLIW

Um VLIW de 4 slots agenda 14 operações úteis em 5 pacotes. Calcule a ocupação dos slots, o IPC (operações/ciclo) e o tamanho do código comparado a 14 instruções escalares de 4 B (pacote de 16 B).

> [!success]- Gabarito e resolução
> Slots $=5\times4=20$; ocupação $=14/20=\mathbf{70\%}$ (6 NOPs). $IPC=14/5=\mathbf{2{,}8}$. Código: $5\times16=80$ B contra $14\times4=56$ B → **+43%**.

### Exercício 9 — Regra de Pollack

Com área $8A$: (a) 1 núcleo grande de área $8A$; (b) 8 núcleos pequenos de área $A$. Desempenho $\propto\sqrt{\text{área}}$. Para $p=0{,}9$ e $p=0{,}5$ (Amdahl), qual vence (relativo a 1 núcleo pequeno)?

> [!success]- Gabarito e resolução
> Grande: $\sqrt8\approx\mathbf{2{,}83}$. Pequenos: $S(8)=1/((1-p)+p/8)$.
> - $p=0{,}9$: $4{,}71>2{,}83$ → **8 pequenos vencem**.
> - $p=0{,}5$: $1{,}78<2{,}83$ → **o núcleo grande vence**.
> O ponto de equilíbrio depende da fração paralela: motiva CPUs **heterogêneas**.

### Exercício 10 — Pipeline mais profundo

A: clock $200$ ps, penalidade de desvio $8$. B: clock $120$ ps, penalidade $18$. $20\%$ desvios; outros stalls $0{,}1$ nos dois. Compare o tempo por instrução com acurácia de $95\%$ e de $85\%$.

> [!success]- Gabarito e resolução
> - $95\%$: $CPI_A=1+0{,}1+0{,}2\cdot0{,}05\cdot8=1{,}18\Rightarrow236$ ps; $CPI_B=1+0{,}1+0{,}2\cdot0{,}05\cdot18=1{,}28\Rightarrow153{,}6$ ps → B é $\mathbf{1{,}54\times}$ mais rápido.
> - $85\%$: $CPI_A=1{,}34\Rightarrow268$ ps; $CPI_B=1{,}64\Rightarrow196{,}8$ ps → B ainda vence ($\mathbf{1{,}36\times}$), mas o ganho **encolhe**.
> Quanto pior o preditor, menor o benefício de pipelines profundos (e B gasta mais energia).

---

> [!question] Autoavaliação
> Quantos acertou sem consultar? **10/10**: avance de nível. **70–90%**: revise as notas indicadas. **< 70%**: releia as notas e refaça.

↩ [[MOC 18 - Exercícios - Arquitetura de Computadores]] · Próximo: [[Exercícios Avançado 2 - Memória, cache e roofline]]
