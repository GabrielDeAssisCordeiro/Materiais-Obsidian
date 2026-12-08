---
titulo: "Exercícios Iniciante 4 - Fundamentos, desempenho e memória"
aliases:
  - "Exercícios Iniciante 4 - Fundamentos"
  - "desempenho e memória"
tags:
  - "arquiteturadecomputadores"
  - "desempenho"
tipo: "exercicio"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[MOC 01 - Introdução e História]]"
  - "[[MOC 07 - Desempenho]]"
  - "[[MOC 10 - Hierarquia de Memória]]"
---

# Exercícios Iniciante 4 - Fundamentos, desempenho e memória

> [!info] Como usar
> Tente resolver **sem olhar** o gabarito (clique para expandir). Compare o raciocínio, não só o resultado. 
> **Nível:** iniciante · **Tema:** Fundamentos, desempenho e memória · **Exercícios:** 11

> [!tip] Revise antes
> Notas: [[Lei de Moore]], [[von Neumann vs Harvard]], [[Equação de desempenho da CPU]], [[CPI e IPC]], [[Lei de Amdahl]], [[Clock, potência e energia]], [[Princípio da localidade]], [[AMAT e caches multinível]], [[Hierarquia de memória]].

### Exercício 1 — Lei de Moore

O Intel 4004 (1971) tinha 2 300 transistores. Com dobra a cada 2 anos, quantos se esperaria em 1991?

> [!success]- Gabarito e resolução
> $N=2\,300\times2^{20/2}=2\,300\times1\,024=\mathbf{2\,355\,200}$ transistores.

### Exercício 2 — von Neumann × Harvard

Um programa de 1 000 instruções, $30\%$ acessam dados. Com 1 acesso por ciclo, compare os ciclos de acesso com memória única e com memórias separadas.

> [!success]- Gabarito e resolução
> - Única: $1\,000+300=\mathbf{1\,300}$.
> - Separadas (paralelas): $\max(1\,000,300)=\mathbf{1\,000}$.
> - Ganho: $1\,300/1\,000=1{,}3\times$.

### Exercício 3 — Speedup

A executa um programa em 12 s e B em 18 s. Quanto A é mais rápido que B? E B mais lento que A?

> [!success]- Gabarito e resolução
> $18/12=\mathbf{1{,}5\times}$ (A é 50% mais rápido). B é $(18-12)/18=\mathbf{33\%}$ mais lento.

### Exercício 4 — Equação de desempenho

$IC=5	imes10^{9}$, $CPI=2$, $f=2{,}5$ GHz. Qual o tempo de CPU?

> [!success]- Gabarito e resolução
> $T=\dfrac{5\times10^{9}\times2}{2{,}5\times10^{9}}=\mathbf{4\ s}$.

### Exercício 5 — CPI médio

Mistura: $40\%$ CPI 1; $30\%$ CPI 2; $30\%$ CPI 4. Calcule o CPI e o IPC.

> [!success]- Gabarito e resolução
> $CPI=0{,}4\cdot1+0{,}3\cdot2+0{,}3\cdot4=0{,}4+0{,}6+1{,}2=\mathbf{2{,}2}$; $IPC=1/2{,}2\approx\mathbf{0{,}45}$.

### Exercício 6 — Amdahl

Uma melhoria acelera $60\%$ do tempo por $3\times$. Qual o speedup global? E o limite para $s\to\infty$?

> [!success]- Gabarito e resolução
> $S=\dfrac{1}{0{,}4+0{,}6/3}=\dfrac{1}{0{,}6}=\mathbf{1{,}67}$. Limite: $1/0{,}4=\mathbf{2{,}5}$.

### Exercício 7 — Potência

Um chip dissipa 50 W a 3 GHz e 1,1 V. Qual a potência a 2,4 GHz e 0,95 V ($P\propto V^2f$)?

> [!success]- Gabarito e resolução
> $P'=50\cdot\left(\dfrac{0{,}95}{1{,}1}\right)^2\cdot\dfrac{2{,}4}{3}=50\cdot0{,}746\cdot0{,}8\approx\mathbf{29{,}8\ W}$ ($\approx-40\%$).

### Exercício 8 — Localidade

Classifique: (a) variável `i` de um laço usada em toda iteração; (b) percorrer um vetor sequencialmente; (c) instruções de um laço; (d) ler `a[i]` e depois `a[i+1]`.

> [!success]- Gabarito e resolução
> (a) **temporal**; (b) **espacial**; (c) **ambas** (as mesmas instruções repetem e são sequenciais); (d) **espacial**.

### Exercício 9 — AMAT

$t_{acerto}=2$ ciclos, taxa de faltas $4\%$, penalidade $50$ ciclos. Qual o AMAT?

> [!success]- Gabarito e resolução
> $AMAT=2+0{,}04\times50=\mathbf{4}$ ciclos.

### Exercício 10 — Campos do endereço

Cache de mapeamento direto de 8 KiB, bloco de 32 B, endereço de 32 bits. Quantos bits de offset, índice e tag?

> [!success]- Gabarito e resolução
> Linhas: $8\,192/32=256$. Offset $=\log_2 32=\mathbf5$; índice $=\log_2256=\mathbf8$; tag $=32-5-8=\mathbf{19}$.

### Exercício 11 — Hierarquia

Ordene por latência crescente: DRAM, registradores, SSD, L2, HDD, L1, L3. Quantos ciclos a 3 GHz equivalem a 80 ns de DRAM?

> [!success]- Gabarito e resolução
> Registradores < L1 < L2 < L3 < DRAM < SSD < HDD. $80\ \text{ns}\times3\ \text{GHz}=\mathbf{240}$ ciclos.

---

> [!question] Autoavaliação
> Quantos acertou sem consultar? **11/11**: avance de nível. **70–90%**: revise as notas indicadas. **< 70%**: releia as notas e refaça.

↩ [[MOC 18 - Exercícios - Arquitetura de Computadores]] · Próximo: [[Exercícios Intermediário 1 - Dados e lógica]]
