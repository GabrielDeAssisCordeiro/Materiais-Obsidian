---
titulo: "Exercícios Intermediário 5 - E-S e armazenamento"
aliases:
  - "Exercícios Intermediário 5 - E-S e armazenamento"
tags:
  - "arquiteturadecomputadores"
  - "entrada-saida"
  - "armazenamento"
tipo: "exercicio"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[MOC 13 - Entrada e Saída]]"
  - "[[MOC 14 - Armazenamento]]"
---

# Exercícios Intermediário 5 - E-S e armazenamento

> [!info] Como usar
> Tente resolver **sem olhar** o gabarito (clique para expandir). Compare o raciocínio, não só o resultado. 
> **Nível:** intermediário · **Tema:** Entrada/saída e armazenamento · **Exercícios:** 12

> [!tip] Revise antes
> Notas: [[Entrada e saída programada e polling]], [[Interrupções de entrada e saída]], [[DMA]], [[PCIe]], [[USB]], [[Desempenho de entrada e saída]], [[HDD]], [[SSD]], [[RAID]], [[Confiabilidade e disponibilidade]].

### Exercício 1 — Custo do polling

CPU de $1$ GHz; cada *poll* custa $200$ ciclos; um dispositivo é consultado $50\,000$ vezes por segundo. Que fração da CPU é gasta?

> [!success]- Gabarito e resolução
> $50\,000\times200=10^{7}$ ciclos/s $\Rightarrow10^{7}/10^{9}=\mathbf{1\%}$ da CPU.

### Exercício 2 — Tempo de DMA

Transferir $128$ KiB com DMA em um barramento de $8$ B por ciclo a $200$ MHz. Qual o tempo? Compare com E/S programada gastando $20$ ciclos por palavra de 8 B em uma CPU de $1$ GHz.

> [!success]- Gabarito e resolução
> Banda $=8\times200\times10^{6}=1{,}6$ GB/s; $t=131\,072/1{,}6\times10^{9}=\mathbf{81{,}92\ \mu s}$ (CPU livre).
> Programada: $131\,072/8=16\,384$ palavras $\times20=327\,680$ ciclos $=\mathbf{327{,}7\ \mu s}$ de CPU **ocupada** ($4\times$ o tempo do DMA).

### Exercício 3 — Banda do PCIe

Calcule a vazão por sentido de: (a) PCIe Gen 3 x4; (b) PCIe Gen 4 x4; (c) PCIe Gen 5 x16.

> [!success]- Gabarito e resolução
> Por faixa: Gen 3 $\approx0{,}985$ GB/s; Gen 4 $\approx1{,}969$; Gen 5 $\approx3{,}94$ (128b/130b).
> (a) $4\times0{,}985\approx\mathbf{3{,}94}$ GB/s · (b) $4\times1{,}969\approx\mathbf{7{,}88}$ GB/s · (c) $16\times3{,}94\approx\mathbf{63}$ GB/s.

### Exercício 4 — Cópia por USB

Copiar $8$ GB por USB 3.2 Gen 1 ($5$ Gb/s com 8b/10b) e por USB 2.0 ($480$ Mb/s). Tempos teóricos?

> [!success]- Gabarito e resolução
> USB 3.2 Gen 1: $5\times0{,}8=4$ Gb/s $=500$ MB/s → $8\,000/500=\mathbf{16\ s}$.
> USB 2.0: $480$ Mb/s $=60$ MB/s → $8\,000/60\approx\mathbf{133\ s}$.

### Exercício 5 — HDD

Disco de $5\,400$ RPM, seek médio $9$ ms, taxa sequencial $120$ MB/s, controlador $0{,}2$ ms. Calcule a latência rotacional média, o tempo de um acesso aleatório de $4$ KiB, IOPS e vazão efetiva.

> [!success]- Gabarito e resolução
> Rotação média $=\dfrac{60}{2\times5\,400}=5{,}56$ ms. Transferência $=4\,096/120\ \text{MB/s}=0{,}03$ ms.
> $T=9+5{,}56+0{,}03+0{,}2\approx\mathbf{14{,}8}$ ms → $\approx\mathbf{68}$ IOPS; vazão $=4\,096/14{,}8\ \text{ms}\approx\mathbf{0{,}28}$ MB/s ($\approx430\times$ menor que a sequencial).

### Exercício 6 — Capacidade de RAID

8 discos de 2 TB. Capacidade útil em RAID 0, 5, 6 e 10?

> [!success]- Gabarito e resolução
> RAID 0: $16$ TB · RAID 5: $(8-1)\times2=\mathbf{14}$ TB · RAID 6: $(8-2)\times2=\mathbf{12}$ TB · RAID 10: $8\times2/2=\mathbf{8}$ TB.

### Exercício 7 — Paridade XOR

Blocos $D_1=1100$, $D_2=1010$, $D_3=0111$. Calcule a paridade $P$ e recupere $D_3$ se ele falhar.

> [!success]- Gabarito e resolução
> $P=1100\oplus1010\oplus0111=0110\oplus0111=\mathbf{0001}$.
> $D_3=D_1\oplus D_2\oplus P=0110\oplus0001=\mathbf{0111}$ ✓.

### Exercício 8 — Durabilidade do SSD

SSD de $2$ TB, $600$ ciclos P/E, $WA=1{,}5$. Calcule o TBW e a vida útil gravando $200$ GB/dia.

> [!success]- Gabarito e resolução
> $TBW=\dfrac{2\times600}{1{,}5}=\mathbf{800}$ TB. $800\ \text{TB}/0{,}2\ \text{TB/dia}=4\,000$ dias $\approx\mathbf{11}$ anos.

### Exercício 9 — Disponibilidade

MTTF $=500\,000$ h; MTTR $=12$ h. Qual a disponibilidade e o tempo de indisponibilidade por ano?

> [!success]- Gabarito e resolução
> $A=\dfrac{500\,000}{500\,012}=\mathbf{0{,}999976}$. Indisponível $=\dfrac{12}{500\,012}\times525\,600\ \text{min}\approx\mathbf{12{,}6}$ min/ano.

### Exercício 10 — IOPS e vazão

SSD NVMe com latência de $80\ \mu s$ por operação e $16$ operações simultâneas. IOPS e vazão com blocos de $4$ KiB?

> [!success]- Gabarito e resolução
> $IOPS=QD/\text{latência}=16/80\ \mu s=\mathbf{200\,000}$; vazão $=200\,000\times4\,096\approx\mathbf{819}$ MB/s.

### Exercício 11 — Amdahl em E/S

Um programa leva $60$ s de CPU e $40$ s de E/S. A CPU fica $6\times$ mais rápida. Qual o novo tempo e o speedup? Qual o limite?

> [!success]- Gabarito e resolução
> Novo: $60/6+40=\mathbf{50}$ s → speedup $100/50=\mathbf{2{,}0}$. Limite (CPU infinitamente rápida): $100/40=\mathbf{2{,}5}$ — a E/S domina.

### Exercício 12 — Interrupções de rede

Rede de $1$ Gb/s, pacotes de $1\,500$ B, $2\ \mu s$ por interrupção. Qual a fração da CPU gasta com uma interrupção por pacote? E com coalescência de $16$ pacotes?

> [!success]- Gabarito e resolução
> Pacotes/s $=10^{9}/(1\,500\times8)\approx83\,333$. Sem coalescência: $83\,333\times2\ \mu s=0{,}167$ → **16,7%** da CPU. Com 16 por interrupção: $0{,}167/16\approx\mathbf{1{,}04\%}$.

---

> [!question] Autoavaliação
> Quantos acertou sem consultar? **12/12**: avance de nível. **70–90%**: revise as notas indicadas. **< 70%**: releia as notas e refaça.

↩ [[MOC 18 - Exercícios - Arquitetura de Computadores]] · Próximo: Próximo: [[Exercícios Avançado 1 - ILP, fora de ordem e microarquitetura]]
