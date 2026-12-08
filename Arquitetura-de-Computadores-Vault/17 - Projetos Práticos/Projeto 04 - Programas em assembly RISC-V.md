---
titulo: "Projeto 04 - Programas em assembly RISC-V"
aliases:
  - "Assembly RISC-V"
  - "Laços funções e recursão em RISC-V"
tags:
  - "arquiteturadecomputadores"
  - "riscv"
  - "assembly"
tipo: "projeto"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Desvios e laços em RISC-V]]"
  - "[[Chamadas de função em RISC-V]]"
  - "[[Recursão em assembly]]"
---

# Projeto 04 - Programas em assembly RISC-V

> [!info] Ficha do projeto
> **Nível:** intermediário · **Tempo estimado:** 3 a 4 horas · **Ferramentas:** RARS, Venus ou Ripes (ou o mini emulador do Projeto 09)

## Objetivo
Escrever e executar quatro programas em assembly **RISC-V** — um **laço**, uma **função**, uma **recursão** e um algoritmo clássico (MDC) — inspecionando registradores e pilha.

## Pré-requisitos
- Ler [[Registradores RISC-V e convenção ABI]], [[Desvios e laços em RISC-V]], [[Chamadas de função em RISC-V]], [[Pilha e quadro de pilha]] e [[Recursão em assembly]].
- Um simulador instalado ([[Ferramentas para praticar assembly]]): **RARS** (Java) ou **Venus** (web).

## Passo a passo
1. Abra o simulador e crie um arquivo para cada programa abaixo.
2. **Montar** (*Assemble*) e verificar se não há erros de sintaxe.
3. Execute **passo a passo** e acompanhe os registradores citados na tabela de resultados.
4. No Programa C, observe o registrador `sp` e a memória da pilha a cada `call`: devem aparecer quadros de 16 bytes.
5. Compare o resultado final com a tabela "Resultado esperado".
6. Anote o **número de instruções executadas** (ferramenta *Instruction Counter* do RARS) e calcule o CPI de um processador hipotético usando [[Equação de desempenho da CPU]].

> [!tip] Rótulos de simulador
> O RARS/Venus esperam o programa a partir de `main:`; ao final, adicione `li a7, 10` e `ecall` para encerrar. O trecho final `fim:` abaixo marca apenas onde inspecionar os valores.

## Código completo
**Programa A — soma de 1 a 100 (laço)**
```asm
# Programa A - soma de 1 a 100
main:
    li   t0, 1            # i = 1
    li   t1, 100          # n = 100
    li   t2, 0            # soma = 0
loop:
    bgt  t0, t1, fim      # se i > n, sai
    add  t2, t2, t0       # soma += i
    addi t0, t0, 1        # i++
    j    loop
fim:                      # t2 = 5050
```

**Programa B — função `max2` (chamada e retorno)**
```asm
# Programa B - funcao max2(a0, a1) devolvendo o maior em a0
main:
    li   a0, 17
    li   a1, 42
    call max2             # a0 = 42
    mv   s1, a0           # guarda em s1
    li   a0, -5
    li   a1, -9
    call max2             # a0 = -5
    j    fim
max2:
    bge  a0, a1, ret_max  # se a0 >= a1, ja esta em a0
    mv   a0, a1
ret_max:
    ret
fim:
```

**Programa C — fatorial recursivo (pilha)**
```asm
# Programa C - fatorial recursivo (RV32IM: usa mul)
main:
    li   a0, 6
    call fat              # a0 = 720
    j    fim
fat:
    addi sp, sp, -16
    sw   ra, 12(sp)
    sw   a0, 8(sp)        # guarda n
    li   t0, 2
    blt  a0, t0, base     # n < 2 ?
    addi a0, a0, -1
    call fat              # a0 = fat(n-1)
    lw   t1, 8(sp)        # recupera n
    mul  a0, a0, t1       # n * fat(n-1)
    j    epilogo
base:
    li   a0, 1
epilogo:
    lw   ra, 12(sp)
    addi sp, sp, 16
    ret
fim:
```

**Programa D — MDC por subtrações (Euclides)**
```asm
# Programa D - MDC por subtracoes sucessivas (Euclides)
main:
    li   a0, 48
    li   a1, 18
loop:
    beq  a0, a1, fim      # a0 == a1 -> achou
    blt  a0, a1, menor
    sub  a0, a0, a1       # a0 > a1
    j    loop
menor:
    sub  a1, a1, a0       # a1 > a0
    j    loop
fim:                      # a0 = 6
```

## Resultado esperado
Saída real da execução (conferida):
```text
Programa A: t2 = 5050
Programa B: s1 = 42, a0 = -5
Programa C: a0 = 720 (fat(6)); sp volta ao valor inicial
Programa D: a0 = 6 (mdc(48, 18))
```

| Programa | Registrador final | Valor | Observação |
|---|---|---|---|
| A | `t2` | **5050** | $\sum_{i=1}^{100} i = 100\cdot101/2$ |
| B | `s1`, `a0` | **42**, **−5** | $\max(17,42)$ e $\max(-5,-9)$ |
| C | `a0` | **720** | $6!$; 6 quadros de pilha ($96$ B) no pico, desfeitos ao final |
| D | `a0` | **6** | passos: $48\to30\to12$, depois $a1\to6$, depois $a0\to6$ |

(Valores conferidos em um simulador RV32IM; o Programa A executa 404 instruções contando as pseudoinstruções como uma.)

## Desafio extra
- **Bubble sort** de um vetor de 8 inteiros em memória (`.data`), com laço duplo e `lw/sw`.
- **Inverter uma string** (`lbu`/`sb`) usando dois ponteiros.
- Reescreva o fatorial **iterativo** e compare o uso de pilha e o número de instruções com a versão recursiva.
- Implemente a multiplicação por **somas sucessivas** (sem `mul`) e meça quantas instruções gasta para $a=12345,\ b=100$.
- Escreva uma função **não-folha** que chame `max2` duas vezes e preserve `s0` e `ra` corretamente.

## Conceitos relacionados
[[Desvios e laços em RISC-V]] · [[Chamadas de função em RISC-V]] · [[Pilha e quadro de pilha]] · [[Recursão em assembly]] · [[Exemplos de programas em RISC-V]] · [[Pseudoinstruções e chamadas de sistema]]

↩ [[MOC 17 - Projetos Práticos - Arquitetura de Computadores]] · Próximo: [[Projeto 05 - Calculadora de desempenho e lei de Amdahl]]
