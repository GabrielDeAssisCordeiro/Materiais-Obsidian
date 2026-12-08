---
titulo: "Exercícios Iniciante 2 - Lógica digital"
aliases:
  - "Exercícios Iniciante 2 - Lógica digital"
tags:
  - "arquiteturadecomputadores"
  - "logica-digital"
tipo: "exercicio"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[MOC 03 - Lógica Digital]]"
---

# Exercícios Iniciante 2 - Lógica digital

> [!info] Como usar
> Tente resolver **sem olhar** o gabarito (clique para expandir). Compare o raciocínio, não só o resultado. 
> **Nível:** iniciante · **Tema:** Lógica digital · **Exercícios:** 11

> [!tip] Revise antes
> Notas: [[Portas lógicas]], [[Álgebra booleana]], [[Mapas de Karnaugh]], [[Multiplexadores e decodificadores]], [[Meio somador e somador completo]], [[Latches e flip-flops]], [[Máquinas de estados finitos]].

### Exercício 1 — Tabela-verdade

Monte a tabela-verdade de $F = A\cdot\overline B + \overline A\cdot B$. Que porta é essa?

> [!success]- Gabarito e resolução
> | A | B | F |
> |---|---|---|
> | 0 | 0 | 0 |
> | 0 | 1 | 1 |
> | 1 | 0 | 1 |
> | 1 | 1 | 0 |
>
> É a **XOR** ($A\oplus B$).

### Exercício 2 — Simplificação algébrica

Simplifique $F = A + \overline A\,B$.

> [!success]- Gabarito e resolução
> Distributiva: $A+\overline A B = (A+\overline A)(A+B) = 1\cdot(A+B) = \mathbf{A+B}$.
>
> Verificação: $F=0$ apenas quando $A=B=0$ ✓ (é um OR).

### Exercício 3 — De Morgan

Escreva o complemento de $A + B\cdot C$ sem barras sobre expressões compostas.

> [!success]- Gabarito e resolução
> $\overline{A+BC} = \overline A\cdot\overline{BC} = \mathbf{\overline A\cdot(\overline B+\overline C)}$.

### Exercício 4 — Mapa de Karnaugh

Simplifique $F(A,B,C)=\sum m(0,1,4,5,7)$.

> [!success]- Gabarito e resolução
> | $A\backslash BC$ | 00 | 01 | 11 | 10 |
> |---|---|---|---|---|
> | 0 | **1** | **1** | 0 | 0 |
> | 1 | **1** | **1** | **1** | 0 |
>
> - Grupo de 4 ($m0,m1,m4,m5$): $B=0$ fixo → $\overline B$.
> - Grupo de 2 ($m5,m7$): $A=1,C=1$ → $AC$.
>
> $$F=\overline B + AC$$
>
> Verificação: $m7$ ($A=B=C=1$): $AC=1$ ✓; $m2$ ($010$): $\overline B=0$, $AC=0$ → 0 ✓.

### Exercício 5 — MUX 2:1

Projete um multiplexador 2:1 com portas básicas. Quantas portas?

> [!success]- Gabarito e resolução
> $Y=\overline S\cdot I_0 + S\cdot I_1$: **1 NOT, 2 AND, 1 OR** (4 portas).
>
> Teste: $S=0\Rightarrow Y=I_0$; $S=1\Rightarrow Y=I_1$ ✓.

### Exercício 6 — Somador completo

Calcule $S$ e $C_{out}$ para $(A,B,C_{in})$ = (1,1,1), (1,0,1) e (0,1,0).

> [!success]- Gabarito e resolução
> $S=A\oplus B\oplus C_{in}$; $C_{out}=AB+C_{in}(A\oplus B)$.
> - $(1,1,1)$: $S=1$; $C_{out}=1+1\cdot0=1$ → **S=1, Cout=1** ($1+1+1=3=11_2$).
> - $(1,0,1)$: $S=0$; $C_{out}=0+1\cdot1=1$ → **S=0, Cout=1**.
> - $(0,1,0)$: **S=1, Cout=0**.

### Exercício 7 — Contador

Quantos flip-flops são necessários para um contador que conta de 0 a 99 (módulo 100)?

> [!success]- Gabarito e resolução
> $\lceil\log_2100\rceil=\mathbf{7}$ flip-flops ($2^6=64<100\le128=2^7$). O contador é reiniciado ao detectar $100$ (ou ao chegar a $99$ e contar).

### Exercício 8 — Soma de 4 bits

Some `1011` e `0110` com um somador de 4 bits em cascata. Dê a soma e o vai-um final.

> [!success]- Gabarito e resolução
> | Bit | A | B | Cin | S | Cout |
> |---|---|---|---|---|---|
> | 0 | 1 | 0 | 0 | 1 | 0 |
> | 1 | 1 | 1 | 0 | 0 | 1 |
> | 2 | 0 | 1 | 1 | 0 | 1 |
> | 3 | 1 | 0 | 1 | 0 | 1 |
>
> Soma $=\mathbf{0001}$, vai-um final $=\mathbf{1}$ ($11+6=17=16+1$).

### Exercício 9 — Decodificador

Em um decodificador 3:8, que saída é ativada para a entrada `101`?

> [!success]- Gabarito e resolução
> $101_2=5$ → apenas **$Y_5=1$**; as demais saídas valem 0 (*one-hot*).

### Exercício 10 — Frequência máxima

$t_{cq}=0{,}15$ ns, lógica combinacional $0{,}9$ ns, $t_{setup}=0{,}1$ ns. Qual a frequência máxima do clock?

> [!success]- Gabarito e resolução
> $T\ge0{,}15+0{,}9+0{,}1=1{,}15$ ns → $f_{max}=1/1{,}15\ \text{ns}\approx\mathbf{870\ MHz}$.

### Exercício 11 — Estados e flip-flops

Uma máquina de estados tem 6 estados. Quantos flip-flops para codificá-los?

> [!success]- Gabarito e resolução
> $\lceil\log_2 6\rceil=\mathbf{3}$ flip-flops (até 8 estados); sobram 2 códigos não usados.

---

> [!question] Autoavaliação
> Quantos acertou sem consultar? **11/11**: avance de nível. **70–90%**: revise as notas indicadas. **< 70%**: releia as notas e refaça.

↩ [[MOC 18 - Exercícios - Arquitetura de Computadores]] · Próximo: [[Exercícios Iniciante 3 - ISA e assembly RISC-V]]
