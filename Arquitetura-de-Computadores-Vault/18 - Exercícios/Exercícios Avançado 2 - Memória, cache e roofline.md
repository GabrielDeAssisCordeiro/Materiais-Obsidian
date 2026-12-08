---
titulo: "Exercícios Avançado 2 - Memória, cache e roofline"
aliases:
  - "Exercícios Avançado 2 - Memória"
  - "cache e roofline"
tags:
  - "arquiteturadecomputadores"
  - "cache"
  - "memoria-virtual"
  - "desempenho"
tipo: "exercicio"
nivel: "avancado"
criado: "2026-11-22"
relacionados:
  - "[[MOC 10 - Hierarquia de Memória]]"
  - "[[MOC 11 - Memória Cache]]"
  - "[[MOC 12 - Memória Virtual]]"
---

# Exercícios Avançado 2 - Memória, cache e roofline

> [!info] Como usar
> Tente resolver **sem olhar** o gabarito (clique para expandir). Compare o raciocínio, não só o resultado. 
> **Nível:** avançado · **Tema:** Memória, cache, memória virtual e Roofline · **Exercícios:** 11

> [!tip] Revise antes
> Notas: [[Cache associativa por conjunto]], [[AMAT e caches multinível]], [[Otimizações de cache]], [[TLB]], [[Falta de página e substituição de páginas]], [[Coerência de cache]], [[SRAM e DRAM]], [[Evolução da DRAM e largura de banda]], [[Desempenho paralelo e modelo Roofline]].

### Exercício 1 — Campos em dois níveis

L1: 32 KiB, 8 vias, bloco de 64 B. L2: 512 KiB, 8 vias, bloco de 64 B. Endereço de 32 bits. Dê offset, índice e tag de cada nível.

> [!success]- Gabarito e resolução
> L1: $512$ blocos, $64$ conjuntos → offset $6$, índice $6$, tag $\mathbf{20}$.
> L2: $8\,192$ blocos, $1\,024$ conjuntos → offset $6$, índice $10$, tag $\mathbf{16}$.

### Exercício 2 — AMAT com 3 níveis

L1: $1$ ciclo, $m=6\%$. L2: $12$ ciclos, $m_{local}=30\%$. L3: $40$ ciclos, $m_{local}=40\%$. DRAM: $200$ ciclos. Calcule o AMAT.

> [!success]- Gabarito e resolução
> $AMAT=1+0{,}06\,[\,12+0{,}30\,(40+0{,}40\times200)\,]=1+0{,}06\,[\,12+0{,}30\times120\,]=1+0{,}06\times48=\mathbf{3{,}88}$ ciclos.

### Exercício 3 — Tamanho do ladrilho

Multiplicação de matrizes de `double` com *tiling*. L1 de $48$ KiB. Qual o maior $B$ tal que três ladrilhos $B\times B$ cabem? Qual a intensidade aritmética se só os ladrilhos de A e B são carregados por multiplicação de ladrilhos (C fica residente)?

> [!success]- Gabarito e resolução
> $3B^2\times8\le49\,152\Rightarrow B\le\sqrt{2\,048}=\mathbf{45}$ (na prática $B=32$ ou $40$, múltiplos de uma linha de 8 `double`).
> Por ladrilho: $2B^3$ FLOPs e $2B^2\times8$ bytes → $AI=\dfrac{2B^3}{16B^2}=\dfrac{B}{8}$ FLOP/B: $B=32\Rightarrow\mathbf{4}$ FLOP/B.

### Exercício 4 — Roofline do ladrilho

$P_{pico}=384$ GFLOP/s, $BW=51{,}2$ GB/s. Qual o desempenho atingível com $B=32$ e com $B=64$? Onde cabem os ladrilhos?

> [!success]- Gabarito e resolução
> Ridge $=384/51{,}2=7{,}5$ FLOP/B.
> - $B=32$: $AI=4$ → $\min(384,\,51{,}2\times4)=\mathbf{204{,}8}$ GFLOP/s (**limitado por memória**). Ladrilhos: $3\times32^2\times8=24$ KiB (cabem na L1).
> - $B=64$: $AI=8>7{,}5$ → **384 GFLOP/s** (limitado por computação). Ladrilhos: $96$ KiB: **não cabem na L1 de 48 KiB**, só na L2 → exige ladrilhamento em dois níveis.

### Exercício 5 — Alcance da TLB

A TLB de segundo nível tem $1\,536$ entradas. Calcule o alcance com páginas de $4$ KiB e de $2$ MiB. O que acontece com um conjunto de trabalho de $1$ GiB?

> [!success]- Gabarito e resolução
> $1\,536\times4\ \text{KiB}=\mathbf{6}$ MiB; $1\,536\times2\ \text{MiB}=\mathbf{3}$ GiB. Com $1$ GiB e páginas de $4$ KiB, o conjunto de trabalho é ~$170\times$ o alcance → muitas **faltas de TLB** (e *page walks*). Com páginas de $2$ MiB o conjunto cabe (alcance $3$ GiB).

### Exercício 6 — EAT com faltas de página

$t_{TLB}=1$ ns; $t_{mem}=100$ ns; TLB $98{,}5\%$; tabela de 4 níveis; probabilidade de falta de página $10^{-7}$ por acesso. Calcule o EAT com serviço de falta de $100\ \mu s$ (SSD) e de $8$ ms (HDD).

> [!success]- Gabarito e resolução
> Base: $0{,}985\times101+0{,}015\times(1+4\times100+100)=99{,}485+7{,}515=\mathbf{107{,}0}$ ns.
> - SSD: $+10^{-7}\times100\,000\ \text{ns}=+0{,}01$ → **107,01 ns**.
> - HDD: $+10^{-7}\times8\,000\,000=+0{,}8$ → **107,8 ns**.

### Exercício 7 — Paginação aninhada

Em virtualização, o convidado usa 4 níveis e o hospedeiro 4 níveis. Quantos acessos à memória no pior caso de uma falta de TLB? E com 5 níveis no hospedeiro?

> [!success]- Gabarito e resolução
> $(n+1)(m+1)-1$: $(4+1)(4+1)-1=\mathbf{24}$; com $m=5$: $(4+1)(5+1)-1=\mathbf{29}$ — por isso TLBs maiores e *huge pages* são essenciais em nuvem.

### Exercício 8 — Rastreio MESI

3 núcleos; bloco $X$ inicialmente inválido em todos. Sequência: C0 lê, C1 lê, C2 escreve, C0 lê, C1 escreve. Dê os estados e as transações de barramento.

> [!success]- Gabarito e resolução
> | Passo | C0 | C1 | C2 | Transação |
> |---|---|---|---|---|
> | C0 lê | E | I | I | BusRd |
> | C1 lê | S | S | I | BusRd |
> | C2 escreve | I | I | M | BusRdX (invalida) |
> | C0 lê | S | I | S | BusRd; C2 fornece o dado (M→S) com *write-back* |
> | C1 escreve | I | M | I | BusRdX (invalida) |
>
> 5 transações; 1 *write-back* (no passo 4).

### Exercício 9 — Falso compartilhamento

Oito threads incrementam, cada uma, `c[i]` de `int c[8]`. Por que o desempenho é ruim? Como corrigir? Qual o custo em memória?

> [!success]- Gabarito e resolução
> Os $8\times4=32$ B ficam em **uma** linha de 64 B: cada escrita invalida a linha nas outras caches (*ping-pong* de coerência), serializando as threads, embora as variáveis sejam independentes.
> Correção: **preencher/alinhar** cada contador a 64 B (`alignas(64)`, ou *struct* com *padding*) ou usar contadores locais e somar no fim. Custo: $8\times64=512$ B (contra $32$ B).

### Exercício 10 — Row buffer da DRAM

$CL=t_{RCD}=t_{RP}=14$ ns. Acerto no *row buffer*: $CL$. Falta (outra linha): $t_{RP}+t_{RCD}+CL$. Com $70\%$ de acertos, qual a latência média de acesso ao núcleo da DRAM?

> [!success]- Gabarito e resolução
> Acerto $=14$ ns; falta $=14+14+14=42$ ns. Média $=0{,}7\times14+0{,}3\times42=9{,}8+12{,}6=\mathbf{22{,}4}$ ns. Escalonar acessos para maximizar acertos no row buffer reduz a latência.

### Exercício 11 — Canais de memória

Quanto de banda tem um sistema com 2 canais DDR5-5600 de 64 bits? Se a carga exige $100$ GB/s, quantos canais DDR5-4800 são necessários?

> [!success]- Gabarito e resolução
> $5\,600\times10^{6}\times8\ \text{B}\times2=\mathbf{89{,}6}$ GB/s. DDR5-4800: $38{,}4$ GB/s por canal → $\lceil100/38{,}4\rceil=\mathbf{3}$ canais ($115{,}2$ GB/s).

---

> [!question] Autoavaliação
> Quantos acertou sem consultar? **11/11**: avance de nível. **70–90%**: revise as notas indicadas. **< 70%**: releia as notas e refaça.

↩ [[MOC 18 - Exercícios - Arquitetura de Computadores]] · Próximo: [[Exercícios Avançado 3 - Paralelismo, consistência e sincronização]]
