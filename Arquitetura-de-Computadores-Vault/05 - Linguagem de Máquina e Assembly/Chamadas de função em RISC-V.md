---
titulo: "Chamadas de função em RISC-V"
aliases:
  - "jal"
  - "jalr"
  - "ret"
  - "call"
  - "Convenção de chamada"
  - "Caller-saved"
  - "Callee-saved"
  - "Função folha"
tags:
  - "arquiteturadecomputadores"
  - "assembly"
  - "riscv"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Registradores RISC-V e convenção ABI]]"
  - "[[Pilha e quadro de pilha]]"
  - "[[Recursão em assembly]]"
  - "[[04 - Procedimentos, Stack e Calling Conventions]]"
---

# Chamadas de função em RISC-V

## Definição
Uma chamada transfere o controle para uma sub-rotina e **guarda o endereço de retorno**. A **convenção de chamada (ABI)** define onde ficam argumentos, valor de retorno e quais registradores cada lado deve preservar.

## Como funciona
Passos (chamador → função):
1. Colocar argumentos em `a0–a7`.
2. `jal ra, função` (pseudo: `call`): `ra ← PC+4`; `PC ← função`.
3. A função executa e coloca o resultado em `a0` (e `a1`).
4. `ret` (≡ `jalr x0, 0(ra)`) devolve o controle ao chamador.

| Instrução | Efeito |
|---|---|
| `jal rd, label` | $rd = PC+4$; salta (alcance ±1 MiB) |
| `jalr rd, off(rs1)` | $rd = PC+4$; $PC = rs1+off$ (salto por registrador) |
| `ret` | `jalr x0, 0(ra)` |
| `call f` | `auipc`+`jalr` (alcance total) ou `jal` |

**Quem salva o quê:**
- **Chamador** salva `t*`, `a*` e `ra` que ainda precisará depois da chamada.
- **Função chamada** salva e restaura `s*` (e `ra` se for **não-folha**, isto é, chamar outras).
- **Função folha** (não chama ninguém) que usa só `t*`/`a*` não precisa de pilha.

```mermaid
sequenceDiagram
    participant C as Chamador
    participant F as Função
    C->>F: a0..a7 = args; jal ra, F
    Note right of F: ra = PC+4
    F-->>C: a0 = retorno; ret
```

## Exemplo resolvido
**C:** `int leaf(int g,int h,int i,int j){ return (g+h)-(i+j); }`
```
leaf:
    addi sp, sp, -16     # abre quadro
    sw   s0, 12(sp)      # salva s0 (callee-saved)
    add  t0, a0, a1
    add  t1, a2, a3
    sub  s0, t0, t1
    mv   a0, s0          # valor de retorno
    lw   s0, 12(sp)      # restaura s0
    addi sp, sp, 16      # fecha quadro
    ret
```
Chamada com $g=5,h=3,i=2,j=1$: `a0 = (5+3)-(2+1) = 5`; `s0` volta ao valor original e `sp` ao valor inicial.

(Se usássemos só `t0`–`t2`, o salvamento de `s0` e o quadro seriam desnecessários: função folha enxuta com 4 instruções.)

## Erros comuns
> [!warning] Cuidado
> - Esquecer de salvar `ra` em função **não-folha**: o segundo `jal` sobrescreve `ra` e o retorno se perde.
> - Supor que `t*` sobrevivem a uma chamada.
> - Não restaurar `sp` (desbalanceamento de pilha).
> - Colocar o retorno em registrador diferente de `a0`.

## Dicas de prova
> [!question] Como cai
> Identificar o que deve ser salvo na pilha numa função que chama outra; explicar o que `jal` faz com `ra`.

## Resumo
Argumentos em `a0–a7`; `jal` guarda retorno em `ra`; `s*` e `sp` são preservados pela função; função não-folha salva `ra`.

## Veja também

- [[04 - Procedimentos, Stack e Calling Conventions]]

↩ [[MOC 05 - Linguagem de Máquina e Assembly]] · Próximo: [[Pilha e quadro de pilha]]
