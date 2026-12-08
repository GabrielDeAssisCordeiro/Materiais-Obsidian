---
titulo: "Exercícios Intermediário 2 - Assembly, processador e desempenho"
aliases:
  - "Exercícios Intermediário 2 - Assembly"
  - "processador e desempenho"
tags:
  - "arquiteturadecomputadores"
  - "riscv"
  - "processador"
  - "desempenho"
tipo: "exercicio"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[MOC 05 - Linguagem de Máquina e Assembly]]"
  - "[[MOC 06 - Processador]]"
  - "[[MOC 07 - Desempenho]]"
---

# Exercícios Intermediário 2 - Assembly, processador e desempenho

> [!info] Como usar
> Tente resolver **sem olhar** o gabarito (clique para expandir). Compare o raciocínio, não só o resultado. 
> **Nível:** intermediário · **Tema:** Assembly, processador e desempenho · **Exercícios:** 11

> [!tip] Revise antes
> Notas: [[Formatos de instrução RISC-V]], [[Desvios e laços em RISC-V]], [[Pilha e quadro de pilha]], [[Caminho de dados monociclo]], [[Unidade de controle e sinais de controle]], [[Processador multiciclo]], [[Lei de Amdahl]], [[Clock, potência e energia]], [[MIPS e FLOPS]].

### Exercício 1 — Codificar `sw`

Codifique `sw x6, -8(x2)` em hexadecimal.

> [!success]- Gabarito e resolução
> Formato S: $imm=-8=111111111000_2$ → $imm[11:5]=1111111$, $imm[4:0]=11000$; $rs2=6=00110$; $rs1=2=00010$; `funct3=010`; `opcode=0100011`.
>
> `1111111 00110 00010 010 11000 0100011` = **0xFE612C23**.

### Exercício 2 — Decodificar um desvio

Decodifique `0xFE0518E3`.

> [!success]- Gabarito e resolução
> `1111 1110 0000 0101 0001 1000 1110 0011`:
> - opcode `1100011` → desvio condicional (formato B);
> - `funct3=001` → **bne**; $rs1=01010=10$ (`a0`); $rs2=0$ (`zero`);
> - $imm[12]=1$, $imm[10{:}5]=111111$, $imm[4{:}1]=1000$ (bits 11–8), $imm[11]=1$ (bit 7).
>
> $imm=1\,1\,111111\,1000\,0_2$ (13 bits) $=-16$ → **`bne a0, zero, -16`**.

### Exercício 3 — Offset de desvio

Um `beq` em `0x200` desvia para o rótulo em `0x1F0`. Qual o imediato? Qual o alcance máximo do formato B?

> [!success]- Gabarito e resolução
> $imm=\text{alvo}-\text{PC}=\text{0x1F0}-\text{0x200}=\mathbf{-16}$. Imediato de 13 bits com sinal (múltiplo de 2): alcance $\mathbf{-4096}$ a $+4094$ bytes ($\pm4$ KiB).

### Exercício 4 — Rastrear MDC

Rastreie `a0`, `a1` no MDC por subtrações com $(a0,a1)=(36,24)$:
```
loop: beq a0, a1, fim
      blt a0, a1, menor
      sub a0, a0, a1
      j   loop
menor: sub a1, a1, a0
       j   loop
```

> [!success]- Gabarito e resolução
> | Iteração | $a0$ | $a1$ | Ação |
> |---|---|---|---|
> | início | 36 | 24 | $a0>a1$ |
> | 1 | 12 | 24 | $a0<a1$ |
> | 2 | 12 | 12 | $a0=a1$ → fim |
>
> **MDC $=12$**.

### Exercício 5 — Quadro de pilha

Uma função não-folha usa `s0` e `s1`. Quantos bytes reservar na pilha e qual o prólogo?

> [!success]- Gabarito e resolução
> Salvar `ra`, `s0`, `s1` = $3\times4=12$ B → alinhar a **16 B**.
> ```
> addi sp, sp, -16
> sw   ra, 12(sp)
> sw   s0, 8(sp)
> sw   s1, 4(sp)
> ```
> Epílogo: `lw` dos três, `addi sp, sp, 16`, `ret`.

### Exercício 6 — Caminho crítico

Latências: memórias (I e D) $250$ ps; banco de registradores $100$ ps (leitura e escrita); ULA $200$ ps. Calcule o tempo de cada tipo de instrução e a frequência do monociclo.

> [!success]- Gabarito e resolução
> | Instrução | Blocos | Tempo |
> |---|---|---|
> | R-type | IM+RF+ULA+RF | $250+100+200+100=650$ ps |
> | `lw` | IM+RF+ULA+DM+RF | $250+100+200+250+100=\mathbf{900}$ ps |
> | `sw` | IM+RF+ULA+DM | $800$ ps |
> | `beq` | IM+RF+ULA | $550$ ps |
>
> Clock $=900$ ps (caminho crítico = `lw`) → $f=1/900\ \text{ps}\approx\mathbf{1{,}11\ GHz}$.

### Exercício 7 — Sinais de controle

Dê os sinais de controle do monociclo para `sw`.

> [!success]- Gabarito e resolução
> `RegWrite=0`, `ALUSrc=1`, `MemRead=0`, `MemWrite=1`, `MemtoReg=X`, `Branch=0`, `ALUOp=00` (soma para o endereço).

### Exercício 8 — CPI do multiciclo

Mistura: $50\%$ R (4 ciclos), $20\%$ `lw` (5), $10\%$ `sw` (4), $20\%$ `beq` (3); $10^9$ instruções; clock de $250$ ps. Calcule CPI e tempo.

> [!success]- Gabarito e resolução
> $CPI=0{,}5\cdot4+0{,}2\cdot5+0{,}1\cdot4+0{,}2\cdot3=2+1+0{,}4+0{,}6=\mathbf{4{,}0}$.
> $T=10^{9}\times4\times250\ \text{ps}=\mathbf{1{,}0\ s}$.

### Exercício 9 — Amdahl inverso

Que fração $p$ do tempo precisa ser acelerada por $s=10$ para obter speedup global $4$? Qual o speedup máximo possível com esse $p$?

> [!success]- Gabarito e resolução
> $\dfrac{1}{(1-p)+p/10}=4\Rightarrow1-p+0{,}1p=0{,}25\Rightarrow0{,}9p=0{,}75\Rightarrow p=\mathbf{0{,}833}$ ($83{,}3\%$).
> Máximo: $1/(1-p)=1/0{,}1667=\mathbf6$.

### Exercício 10 — Energia

O processador A leva 10 s a 80 W; o B, 14 s a 50 W. Qual é mais rápido? Qual gasta menos energia?

> [!success]- Gabarito e resolução
> A é $14/10=1{,}4\times$ mais rápido. Energia: A $=80\times10=800$ J; B $=50\times14=\mathbf{700}$ J → **B gasta menos energia** (12,5% a menos).

### Exercício 11 — MIPS enganoso

Para o mesmo programa: A executa $120\times10^{6}$ instruções em $1{,}0$ s; B executa $200\times10^{6}$ (ISA mais simples) em $1{,}25$ s. Compare MIPS e desempenho.

> [!success]- Gabarito e resolução
> MIPS: A $=120$; B $=200/1{,}25=\mathbf{160}$ → B tem **mais MIPS**, mas leva mais tempo: A é $1{,}25\times$ mais rápido. MIPS não é comparável entre ISAs diferentes.

---

> [!question] Autoavaliação
> Quantos acertou sem consultar? **11/11**: avance de nível. **70–90%**: revise as notas indicadas. **< 70%**: releia as notas e refaça.

↩ [[MOC 18 - Exercícios - Arquitetura de Computadores]] · Próximo: [[Exercícios Intermediário 3 - Pipeline]]
