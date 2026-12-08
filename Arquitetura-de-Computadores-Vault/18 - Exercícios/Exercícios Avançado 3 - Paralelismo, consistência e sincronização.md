---
titulo: "Exercícios Avançado 3 - Paralelismo, consistência e sincronização"
aliases:
  - "Exercícios Avançado 3 - Paralelismo"
  - "consistência e sincronização"
tags:
  - "arquiteturadecomputadores"
  - "paralelismo"
tipo: "exercicio"
nivel: "avancado"
criado: "2026-11-22"
relacionados:
  - "[[MOC 15 - Multiprocessadores e Paralelismo]]"
---

# Exercícios Avançado 3 - Paralelismo, consistência e sincronização

> [!info] Como usar
> Tente resolver **sem olhar** o gabarito (clique para expandir). Compare o raciocínio, não só o resultado. 
> **Nível:** avançado · **Tema:** Paralelismo, consistência e sincronização · **Exercícios:** 10

> [!tip] Revise antes
> Notas: [[Taxonomia de Flynn]], [[Lei de Amdahl]], [[Desempenho paralelo e modelo Roofline]], [[Consistência de memória]], [[Sincronização e operações atômicas]], [[Multicore, SMP e NUMA]], [[GPUs]], [[Memória compartilhada e troca de mensagens]].

### Exercício 1 — Classificação de Flynn

Classifique: (a) `vaddps` em AVX2; (b) 64 processos MPI executando o mesmo programa; (c) uma thread escalar sem SIMD; (d) um warp de GPU; (e) dois núcleos executando programas distintos.

> [!success]- Gabarito e resolução
> (a) **SIMD** · (b) **MIMD** (modelo SPMD) · (c) **SISD** · (d) **SIMD/SIMT** · (e) **MIMD**.

### Exercício 2 — Amdahl e Gustafson

$p=0{,}95$. Calcule o speedup de Amdahl para $N=32$ e $N=128$, o limite e o speedup escalado de Gustafson com $\alpha=0{,}05$ e $N=128$.

> [!success]- Gabarito e resolução
> $S(32)=1/(0{,}05+0{,}95/32)=\mathbf{12{,}55}$; $S(128)=1/(0{,}05+0{,}95/128)=\mathbf{17{,}41}$; limite $=1/0{,}05=\mathbf{20}$.
> Gustafson: $128-0{,}05\times127=\mathbf{121{,}65}$ — crescendo o problema, a parte serial pesa menos.

### Exercício 3 — Karp–Flatt

Um programa atinge $S=12$ com $p=16$ processadores. Calcule a fração serial experimental e preveja $S$ para $p=64$ supondo que $e$ permaneça constante.

> [!success]- Gabarito e resolução
> $e=\dfrac{1/12-1/16}{1-1/16}=\dfrac{0{,}0208}{0{,}9375}\approx\mathbf{0{,}0222}$ ($2{,}2\%$).
> $S(64)=\dfrac{1}{e+(1-e)/64}=\dfrac{1}{0{,}0222+0{,}0153}\approx\mathbf{26{,}7}$.

### Exercício 4 — Litmus: store buffering

Inicialmente $x=y=0$. T0: `x=1; r0=y`. T1: `y=1; r1=x`. Quais pares $(r0,r1)$ são possíveis em consistência sequencial, em TSO e em RISC-V (RVWMO)? Como proibir $(0,0)$?

> [!success]- Gabarito e resolução
> - **SC:** $(0,1),(1,0),(1,1)$ — $(0,0)$ **impossível**.
> - **TSO** e **RVWMO:** também $(0,0)$ (cada *store* pode ficar no buffer enquanto o *load* seguinte executa).
> - Para proibir $(0,0)$: `fence rw,rw` (ou `fence w,r`) entre o *store* e o *load* em **cada** thread (em x86: `mfence` ou instrução `lock`).

### Exercício 5 — Litmus: message passing

T0: `dado=42; flag=1`. T1: `while(flag==0); r=dado`. Em quais modelos $r=0$ é possível? Onde colocar *fences* em RISC-V?

> [!success]- Gabarito e resolução
> SC e TSO: $r=42$ sempre (TSO preserva a ordem de *stores* e a de *loads*). Em modelos **fracos** (RVWMO, ARM): $r=0$ é possível.
> RISC-V: `fence w,w` entre `dado=42` e `flag=1` em T0; `fence r,r` entre o laço e a leitura de `dado` em T1 (ou `amoswap.rl`/`lw` com `.aq` / C11 *release–acquire*).

### Exercício 6 — Fetch-and-add com LR/SC

Escreva um incremento atômico de `(a0)` com `lr/sc`. Quando o `sc` falha?

> [!success]- Gabarito e resolução
> ```
> retry:
>     lr.w  t0, (a0)
>     addi  t0, t0, 1
>     sc.w  t1, t0, (a0)    # t1 = 0 se sucesso
>     bnez  t1, retry
> ```
> O `sc` falha se **outro núcleo escreveu** (ou invalidou) o endereço entre o `lr` e o `sc`, em interrupção/troca de contexto, ou espuriamente — por isso o laço.

### Exercício 7 — NUMA

4 nós, latência local $80$ ns, remota $150$ ns. (a) Com páginas distribuídas uniformemente ao acaso, qual a latência média? (b) Com afinidade de $90\%$ de acessos locais?

> [!success]- Gabarito e resolução
> (a) $0{,}25\times80+0{,}75\times150=\mathbf{132{,}5}$ ns. (b) $0{,}9\times80+0{,}1\times150=\mathbf{87}$ ns → $34\%$ menos.

### Exercício 8 — Roofline de GPU

GPU com $34{,}8$ TFLOPS e $900$ GB/s. Qual o *ridge*? Um kernel com $2$ FLOP/B atinge quanto, e que fração do pico?

> [!success]- Gabarito e resolução
> Ridge $=34{,}8\times10^{12}/900\times10^{9}\approx\mathbf{38{,}7}$ FLOP/B. Kernel: $900\times2=\mathbf{1{,}8}$ TFLOPS $=5{,}2\%$ do pico — fortemente limitado por memória.

### Exercício 9 — Divergência de warp

Warp de 32 threads: 12 seguem o ramo A (10 instruções) e 20 seguem o B (6 instruções). Qual a eficiência das ALUs?

> [!success]- Gabarito e resolução
> Os dois ramos são serializados: $10+6=16$ passos para todo o warp. Trabalho útil $=12\times10+20\times6=240$; capacidade $=32\times16=512$ → eficiência $=\mathbf{46{,}9\%}$.

### Exercício 10 — Broadcast em MPI

$\alpha=2\ \mu s$, $\beta=12{,}5$ GB/s, mensagem de $1$ MiB, $64$ processos. Compare broadcast linear (raiz envia a 63) e em árvore binária.

> [!success]- Gabarito e resolução
> Por mensagem: $2\ \mu s+1\,048\,576/12{,}5\times10^{9}=2+83{,}9=85{,}9\ \mu s$.
> - Linear: $63\times85{,}9\approx\mathbf{5{,}41}$ ms.
> - Árvore: $\log_264=6$ rodadas $\times85{,}9\approx\mathbf{0{,}515}$ ms → $\approx10{,}5\times$ mais rápido.

---

> [!question] Autoavaliação
> Quantos acertou sem consultar? **10/10**: avance de nível. **70–90%**: revise as notas indicadas. **< 70%**: releia as notas e refaça.

↩ [[MOC 18 - Exercícios - Arquitetura de Computadores]] · Próximo: [[Exercícios Avançado 4 - Sistemas modernos e análise]]
