---
titulo: "Exemplos de programas em RISC-V"
aliases:
  - "Programas RISC-V"
  - "Soma de vetor"
  - "Máximo de vetor"
  - "strlen"
  - "Fibonacci"
tags:
  - "arquiteturadecomputadores"
  - "assembly"
  - "riscv"
  - "exemplo"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Desvios e laços em RISC-V]]"
  - "[[Acesso à memória em RISC-V]]"
  - "[[Recursão em assembly]]"
  - "[[MOC 17 - Projetos Práticos - Arquitetura de Computadores]]"
---

# Exemplos de programas em RISC-V

## Definição
Programas curtos e completos em assembly RISC-V que ilustram os padrões básicos: laço com ponteiro e contador, acumulação, leitura de bytes e chamada de função.

> [!info] Todos os programas abaixo foram executados em um simulador RV32I e os resultados conferidos.

## Como funciona
Padrão comum: (1) inicializar ponteiro, contador e acumulador; (2) testar a condição de parada no início do laço; (3) ler o elemento (`lw` para `int`, `lbu` para `char`); (4) atualizar acumulador; (5) avançar ponteiro (4 B ou 1 B) e contador; (6) voltar com `j`.

```mermaid
flowchart TB
    I[Inicializa ponteiro, contador, acumulador] --> T{contador = 0?}
    T -- não --> L[Lê elemento] --> A[Acumula] --> P[Avança ponteiro e contador] --> T
    T -- sim --> F[Fim]
```

## Exemplo resolvido
Os quatro programas a seguir; cada um traz o resultado esperado.

## 1. Soma de vetor
**C:** `int s=0; for(i=0;i<5;i++) s+=v[i];` com `v = {3,1,4,1,5}`.
```
.data
vetor: .word 3, 1, 4, 1, 5
.text
main:
    la   t0, vetor      # ponteiro
    li   t1, 5          # contador
    li   t2, 0          # soma
loop:
    beq  t1, zero, fim
    lw   t3, 0(t0)
    add  t2, t2, t3
    addi t0, t0, 4
    addi t1, t1, -1
    j    loop
fim:                    # t2 = 14
```
Resultado: **14**. Instruções dinâmicas: $2\ (\texttt{la}) + 1 + 1 + 5\times6 + 1 = 35$.

## 2. Máximo de um vetor
`v = {7, -2, 19, 4, 11}` → máximo **19**.
```
.data
v: .word 7, -2, 19, 4, 11
.text
    la   t0, v
    li   t1, 5
    lw   a0, 0(t0)       # max = v[0]
    addi t0, t0, 4
    addi t1, t1, -1
loop:
    beq  t1, zero, fim
    lw   t2, 0(t0)
    ble  t2, a0, prox    # se v[i] <= max, ignora
    mv   a0, t2
prox:
    addi t0, t0, 4
    addi t1, t1, -1
    j    loop
fim:                      # a0 = 19
```

## 3. Comprimento de string (`strlen`)
`"arquitetura"` → **11** caracteres.
```
.data
txt: .asciz "arquitetura"
.text
    la   a0, txt
    call strlen
    j    fim
strlen:
    li   t0, 0
loop:
    add  t1, a0, t0
    lbu  t2, 0(t1)
    beq  t2, zero, done  # fim da string ('\0')
    addi t0, t0, 1
    j    loop
done:
    mv   a0, t0
    ret
fim:
```
Usa `lbu` (byte sem sinal) porque caracteres são bytes.

## 4. Fibonacci iterativo
$F_{10} = 55$ (com $F_0=0$, $F_1=1$).
```
    li   t0, 0          # F(n)
    li   t1, 1          # F(n+1)
    li   t2, 10         # iterações
loop:
    beqz t2, fim
    add  t3, t0, t1
    mv   t0, t1
    mv   t1, t3
    addi t2, t2, -1
    j    loop
fim:                    # t0 = 55
```

## Erros comuns
> [!warning] Cuidado
> - Esquecer de avançar o ponteiro de 4 em 4 (`int`) ou de 1 em 1 (`char`).
> - Usar `lw` para ler caracteres.
> - Não inicializar acumulador/contador.

## Dicas de prova
> [!question] Como cai
> Rastrear o valor dos registradores a cada iteração (tabela) e contar instruções executadas.

## Resumo
Padrão comum: ponteiro + contador + acumulador, laço com `beq`/`j`, `lw`/`lbu` para ler elementos.

↩ [[MOC 05 - Linguagem de Máquina e Assembly]] · Próximo: [[Assembly RISC-V x86 e ARM lado a lado]]
