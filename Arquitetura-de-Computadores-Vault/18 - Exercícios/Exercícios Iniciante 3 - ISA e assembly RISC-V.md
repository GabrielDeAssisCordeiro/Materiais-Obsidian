---
titulo: "Exercícios Iniciante 3 - ISA e assembly RISC-V"
aliases:
  - "Exercícios Iniciante 3 - ISA e assembly RISC-V"
tags:
  - "arquiteturadecomputadores"
  - "riscv"
tipo: "exercicio"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[MOC 04 - Arquitetura do Conjunto de Instruções]]"
  - "[[MOC 05 - Linguagem de Máquina e Assembly]]"
---

# Exercícios Iniciante 3 - ISA e assembly RISC-V

> [!info] Como usar
> Tente resolver **sem olhar** o gabarito (clique para expandir). Compare o raciocínio, não só o resultado. 
> **Nível:** iniciante · **Tema:** ISA e assembly RISC-V · **Exercícios:** 12

> [!tip] Revise antes
> Notas: [[Arquitetura vs Organização de Computadores]], [[Formatos de instrução RISC-V]], [[Registradores RISC-V e convenção ABI]], [[Acesso à memória em RISC-V]], [[Desvios e laços em RISC-V]], [[Chamadas de função em RISC-V]].

### Exercício 1 — Arquitetura × organização

Classifique cada item como **arquitetura** (ISA) ou **organização**: (a) número de registradores; (b) tamanho da cache L1; (c) modos de endereçamento; (d) profundidade do pipeline; (e) formato das instruções; (f) latência da DRAM.

> [!success]- Gabarito e resolução
> (a) arquitetura · (b) organização · (c) arquitetura · (d) organização · (e) arquitetura · (f) organização.
>
> Regra: se mudar o item quebra o programa binário, é arquitetura.

### Exercício 2 — Codificar uma instrução

Codifique `add x10, x11, x12` em hexadecimal.

> [!success]- Gabarito e resolução
> Formato R: `funct7=0000000 | rs2=01100 | rs1=01011 | funct3=000 | rd=01010 | opcode=0110011`.
>
> `0000000 01100 01011 000 01010 0110011` = **0x00C58533**.

### Exercício 3 — Decodificar

Decodifique `0x00B50533`.

> [!success]- Gabarito e resolução
> Opcode `0110011` (R); $rd=10$ (`a0`); $rs1=10$ (`a0`); $rs2=11$ (`a1`); `funct3=000`, `funct7=0000000` → **`add a0, a0, a1`**.

### Exercício 4 — Traduzir expressão

Traduza `f = (g + h) - (i + j);` com `g,h,i,j` em `a0..a3` e `f` em `a4`.

> [!success]- Gabarito e resolução
> ```
> add t0, a0, a1     # g + h
> add t1, a2, a3     # i + j
> sub a4, t0, t1     # f
> ```

### Exercício 5 — Vetor

Traduza `A[10] = A[2] + 5;` com a base de `A` em `s3` (`int` de 4 bytes). Dê também a codificação do `lw` e do `sw`.

> [!success]- Gabarito e resolução
> Deslocamentos: $2\times4=8$ e $10\times4=40$.
> ```
> lw   t0, 8(s3)
> addi t0, t0, 5
> sw   t0, 40(s3)
> ```
> `lw t0, 8(s3)` = **0x0089A283**; `sw t0, 40(s3)` = **0x0259A423**.

### Exercício 6 — Rastrear registradores

Qual o valor de `t0` ao final? `li t0, 5` · `slli t0, t0, 3` · `addi t0, t0, -4`.

> [!success]- Gabarito e resolução
> $5\ll3 = 5\times8 = 40$; $40-4=\mathbf{36}$.

### Exercício 7 — lb × lbu

Um byte em memória vale `0xF0`. Que valor `lb` e `lbu` carregam em um registrador de 32 bits?

> [!success]- Gabarito e resolução
> - `lb` (com sinal): estende o bit de sinal → `0xFFFFFFF0` $=\mathbf{-16}$.
> - `lbu` (sem sinal): `0x000000F0` $=\mathbf{240}$.

### Exercício 8 — if-else

Escreva em assembly: `if (a < b) c = a; else c = b;` (mínimo), com `a=a0`, `b=a1`, `c=a2` (valores com sinal).

> [!success]- Gabarito e resolução
> ```
>     blt  a0, a1, usa_a
>     mv   a2, a1          # else: c = b
>     j    fim
> usa_a:
>     mv   a2, a0          # then: c = a
> fim:
> ```

### Exercício 9 — Contar instruções

O laço de soma de 1 a 10 abaixo executa quantas instruções no total?
```
    li   t0, 1
    li   t1, 10
    li   t2, 0
Loop:
    bgt  t0, t1, Fim
    add  t2, t2, t0
    addi t0, t0, 1
    j    Loop
Fim:
```

> [!success]- Gabarito e resolução
> - Inicialização: $3$ instruções.
> - Cada iteração: `bgt`, `add`, `addi`, `j` = $4$; são $10$ iterações → $40$.
> - Teste final (`bgt` que sai): $1$.
>
> Total $=3+40+1=\mathbf{44}$ (contando cada pseudoinstrução como uma). Resultado: $t2=55$.

### Exercício 10 — Convenção de chamada

Quais registradores uma função **deve** preservar? E o que muda se ela chama outra função?

> [!success]- Gabarito e resolução
> Deve preservar `s0`–`s11` e `sp`. Se for **não-folha**, também precisa salvar `ra` (e qualquer `t*`/`a*` de que ainda precise após a chamada).

### Exercício 11 — Constante grande

Como `li t0, 0x12345FFF` é expandido? Por quê?

> [!success]- Gabarito e resolução
> `lui t0, 0x12346` e `addi t0, t0, -1`.
>
> Os 12 bits baixos (`0xFFF`) têm o bit 11 em 1: o `addi` os trata como $-1$. Para compensar, o `lui` carrega `0x12346` (somou 1). Conferência: $0x12346000-1=0x12345FFF$ ✓.

### Exercício 12 — Verdadeiro ou falso

Julgue: (a) RISC-V tem registrador de flags; (b) `x0` sempre vale 0; (c) x86 é load-store; (d) ARM A64 tem instruções de 32 bits fixos; (e) o deslocamento de `lw` é em bytes.

> [!success]- Gabarito e resolução
> (a) **Falso** — compara registradores diretamente nos desvios. (b) **Verdadeiro**. (c) **Falso** — x86 admite operando em memória. (d) **Verdadeiro**. (e) **Verdadeiro**.

---

> [!question] Autoavaliação
> Quantos acertou sem consultar? **12/12**: avance de nível. **70–90%**: revise as notas indicadas. **< 70%**: releia as notas e refaça.

↩ [[MOC 18 - Exercícios - Arquitetura de Computadores]] · Próximo: [[Exercícios Iniciante 4 - Fundamentos, desempenho e memória]]
