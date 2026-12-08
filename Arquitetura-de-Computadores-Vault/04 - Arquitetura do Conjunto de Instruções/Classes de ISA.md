---
titulo: "Classes de ISA"
aliases:
  - "ISA de pilha"
  - "Acumulador"
  - "Registrador-memória"
  - "Load-store"
tags:
  - "arquiteturadecomputadores"
  - "isa"
  - "comparacao"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[O que é uma ISA]]"
  - "[[CISC vs RISC]]"
  - "[[Modos de endereçamento]]"
---

# Classes de ISA

## Definição
Classificação segundo **onde ficam os operandos** das instruções aritméticas:

| Classe | Operandos | Exemplo de ISA |
|---|---|---|
| Pilha | implícitos no topo da pilha | JVM bytecode, x87 (FPU antiga) |
| Acumulador | um operando implícito (acumulador) | 6502, primeiros computadores |
| Registrador-memória | um operando pode estar na memória | x86 |
| Registrador-registrador (**load-store**) | aritmética só entre registradores; `load`/`store` acessam a memória | RISC-V, ARM, MIPS |

## Como funciona
Cálculo de `C = A + B` ($A,B,C$ na memória):

| Pilha | Acumulador | Registrador-memória | Load-store |
|---|---|---|---|
| `PUSH A` | `LOAD A` | `MOV R1, A` | `LOAD R1, A` |
| `PUSH B` | `ADD B` | `ADD R1, B` | `LOAD R2, B` |
| `ADD` | `STORE C` | `MOV C, R1` | `ADD R3, R1, R2` |
| `POP C` | | | `STORE R3, C` |
| **4 instr.** | **3 instr.** | **3 instr.** | **4 instr.** |

Em todos há 3 acessos a dados na memória ($A$, $B$, $C$); muda o **número de instruções** e a facilidade de reutilizar valores em registradores.

```mermaid
flowchart LR
    MEM[(Memória)] -- load --> REG[Registradores] --> ULA --> REG -- store --> MEM
```

> [!info] Por que load-store domina
> Instruções simples e regulares facilitam [[MOC 08 - Pipeline]] e a decodificação; registradores reduzem acessos à memória.

## Exemplo resolvido
Expressão $E = (A+B)\times(C+D)$ em uma máquina de **pilha**:
`PUSH A; PUSH B; ADD; PUSH C; PUSH D; ADD; MUL; POP E` → 8 instruções, sem nomear registradores.
Em load-store (RISC-V): 4 `lw`, 2 `add`, 1 `mul`, 1 `sw` = 8 instruções, mas os temporários ficam em registradores e podem ser reutilizados.

## Erros comuns
> [!warning] Cuidado
> - Achar que "mais instruções = mais lento": depende do CPI e do clock.
> - Chamar o x86 de load-store: ele permite operandos em memória (`add eax, [rbx]`).

## Dicas de prova
> [!question] Como cai
> Escrever `C = A + B` em cada classe e contar instruções e acessos à memória.

## Resumo
Pilha e acumulador = operandos implícitos; reg-mem = x86; load-store = RISC-V/ARM.

↩ [[MOC 04 - Arquitetura do Conjunto de Instruções]] · Próximo: [[Tamanho e codificação de instruções]]
