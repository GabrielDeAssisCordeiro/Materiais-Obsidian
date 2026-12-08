---
titulo: "Exercícios Intermediário 1 - Dados e lógica"
aliases:
  - "Exercícios Intermediário 1 - Dados e lógica"
tags:
  - "arquiteturadecomputadores"
  - "representacao-de-dados"
  - "logica-digital"
tipo: "exercicio"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[MOC 02 - Representação de Dados]]"
  - "[[MOC 03 - Lógica Digital]]"
---

# Exercícios Intermediário 1 - Dados e lógica

> [!info] Como usar
> Tente resolver **sem olhar** o gabarito (clique para expandir). Compare o raciocínio, não só o resultado. 
> **Nível:** intermediário · **Tema:** Dados e lógica · **Exercícios:** 11

> [!tip] Revise antes
> Notas: [[Ponto flutuante IEEE 754]], [[Arredondamento e casos especiais em ponto flutuante]], [[Extensão de sinal e overflow]], [[Operações bit a bit e deslocamentos]], [[Mapas de Karnaugh]], [[Registradores e contadores]], [[Somador de n bits e carry-lookahead]], [[Confiabilidade e disponibilidade]], [[Portas lógicas]].

### Exercício 1 — Decodificar IEEE 754

Decodifique `0xC1480000` (float de 32 bits).

> [!success]- Gabarito e resolução
> `1100 0001 0100 1000 0000 …` → `1 | 10000010 | 10010000000000000000000`.
> - sinal $=1$ (negativo);
> - expoente $=130\Rightarrow E=130-127=3$;
> - $1{,}f=1{,}1001_2=1+0{,}5+0{,}0625=1{,}5625$.
>
> $V=-1{,}5625\times2^{3}=\mathbf{-12{,}5}$.

### Exercício 2 — Precisão do float

Qual a menor diferença entre `1,0` e o próximo `float` de 32 bits?

> [!success]- Gabarito e resolução
> A fração tem 23 bits: $\varepsilon=2^{-23}\approx\mathbf{1{,}19\times10^{-7}}$ (o próximo valor é $1+2^{-23}$).

### Exercício 3 — Absorção

Em `float` de 32 bits, quanto vale $16\,777\,216+1$? Por quê?

> [!success]- Gabarito e resolução
> **$16\,777\,216$**. Com $24$ bits de precisão (23 + 1 implícito), $2^{24}=16\,777\,216$ é o último inteiro consecutivamente representável: $2^{24}+1$ cai entre dois floats e arredonda ao par ($2^{24}$).

### Exercício 4 — Overflow em complemento de dois

Some $-100$ e $-50$ em 8 bits. Dê o resultado, $C$ e $V$.

> [!success]- Gabarito e resolução
> $-100=10011100$; $-50=11001110$.
>
> $10011100+11001110=1\,01101010$ → resultado **01101010** ($=+106$), vai-um final **C=1**.
> Dois negativos deram positivo → **V=1** (overflow): o valor real $-150<-128$.

### Exercício 5 — Extensão de sinal

Estenda `0x8F` de 8 para 16 bits, interpretando-o (a) com sinal e (b) sem sinal.

> [!success]- Gabarito e resolução
> (a) com sinal ($-113$): replica o MSB → **0xFF8F**.
> (b) sem sinal ($143$): zeros → **0x008F**.

### Exercício 6 — Extrair um campo

Use deslocamento e máscara para extrair `rd` (bits 11–7) de `0x00B50533`.

> [!success]- Gabarito e resolução
> $rd=(\text{0x00B50533}\gg7)\ \&\ \text{0x1F}$. $\text{0x00B50533}\gg7=\text{0x16A0A}$; $\text{0x16A0A}\ \&\ \text{0x1F}=\text{0x0A}=\mathbf{10}$ (`a0`).

### Exercício 7 — Karnaugh com don't care

Simplifique $F(A,B,C,D)=\sum m(1,3,5,7,9)+d(11,13,15)$.

> [!success]- Gabarito e resolução
> Os minitermos ímpares são $1,3,5,7,9,11,13,15$ (todos com $D=1$). Os *don't cares* $11,13,15$ completam o grupo de **8 células**: todas as células com $D=1$.
>
> $$F=\mathbf{D}$$

### Exercício 8 — Contador T

Um contador síncrono de 3 bits (flip-flops T com $T_0=1$, $T_1=Q_0$, $T_2=Q_0Q_1$) parte de `000`. Qual o estado após 13 pulsos?

> [!success]- Gabarito e resolução
> Módulo 8: $13\bmod8=5$ → **101**.

### Exercício 9 — Atraso do somador

Um somador ripple-carry de 32 bits tem atraso de $0{,}1$ ns por vai-um. Qual o atraso total e a frequência máxima limitada só por ele? Como o CLA ajuda?

> [!success]- Gabarito e resolução
> $32\times0{,}1=\mathbf{3{,}2\ ns}$ → $f\le1/3{,}2\ \text{ns}=\mathbf{312{,}5\ MHz}$.
> O CLA calcula os vai-uns em paralelo com $G_i,P_i$: atraso quase **independente** de $n$ (poucos níveis de portas).

### Exercício 10 — Hamming

Quantos bits de verificação para proteger **32 bits** de dados com SEC-DED? Qual o overhead?

> [!success]- Gabarito e resolução
> $2^r\ge32+r+1\Rightarrow r=6$ ($64\ge39$). Mais 1 bit de paridade global para detectar erros duplos: **7 bits** → código (39, 32). Overhead $=7/32\approx\mathbf{21{,}9\%}$.

### Exercício 11 — NAND universal

Implemente $F=AB+CD$ usando somente portas NAND.

> [!success]- Gabarito e resolução
> $F=\overline{\overline{AB}\cdot\overline{CD}}=\text{NAND}\big(\text{NAND}(A,B),\ \text{NAND}(C,D)\big)$ (De Morgan): **3 portas NAND**.
>
> Verificação: $A=B=1$, $C=D=0$: $\text{NAND}(1,1)=0$, $\text{NAND}(0,0)=1$, $\text{NAND}(0,1)=1=F$ ✓.

---

> [!question] Autoavaliação
> Quantos acertou sem consultar? **11/11**: avance de nível. **70–90%**: revise as notas indicadas. **< 70%**: releia as notas e refaça.

↩ [[MOC 18 - Exercícios - Arquitetura de Computadores]] · Próximo: [[Exercícios Intermediário 2 - Assembly, processador e desempenho]]
