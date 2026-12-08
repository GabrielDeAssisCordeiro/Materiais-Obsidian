---
titulo: "Registradores RISC-V e convenção ABI"
aliases:
  - "x0-x31"
  - "Nomes ABI"
  - "zero ra sp"
  - "a0-a7"
  - "t0-t6"
  - "s0-s11"
tags:
  - "arquiteturadecomputadores"
  - "assembly"
  - "riscv"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Chamadas de função em RISC-V]]"
  - "[[Pilha e quadro de pilha]]"
  - "[[Arquitetura RISC-V]]"
  - "[[02 - Registradores e Memória]]"
---

# Registradores RISC-V e convenção ABI

## Definição
O RISC-V tem 32 registradores de uso geral (`x0`–`x31`), cada um com um **nome ABI** que indica seu papel convencional. Mais o **PC** (não acessível como registrador comum).

## Como funciona

| Registrador | Nome ABI | Papel | Preservado pela função chamada? |
|---|---|---|---|
| x0 | `zero` | Constante 0 | — |
| x1 | `ra` | Endereço de retorno | Não (chamador salva) |
| x2 | `sp` | Ponteiro de pilha | Sim |
| x3 | `gp` | Ponteiro global | — |
| x4 | `tp` | Ponteiro de thread | — |
| x5–x7 | `t0–t2` | Temporários | Não |
| x8 | `s0`/`fp` | Salvo / ponteiro de quadro | Sim |
| x9 | `s1` | Salvo | Sim |
| x10–x11 | `a0–a1` | Argumentos / valores de retorno | Não |
| x12–x17 | `a2–a7` | Argumentos | Não |
| x18–x27 | `s2–s11` | Salvos | Sim |
| x28–x31 | `t3–t6` | Temporários | Não |

- **Temporários** (`t*`) e **argumentos** (`a*`): *caller-saved* — a função chamada pode destruí-los.
- **Salvos** (`s*`) e `sp`: *callee-saved* — a função deve restaurá-los antes de retornar.

```mermaid
flowchart LR
    ZERO["x0 zero"] --- RA["x1 ra"] --- SP["x2 sp"] --- TEMP["t0-t6"] --- ARG["a0-a7"] --- SAV["s0-s11"]
```

## Exemplo resolvido
`C: g = h + 5` com `h` em `a1` e `g` em `a0`:
```
addi a0, a1, 5     # a0 = a1 + 5
```
Zerando um registrador: `add t0, zero, zero` (ou `li t0, 0`). Copiando: `add t1, t0, zero` ≡ `mv t1, t0`. Escrever em `zero` não tem efeito: `addi zero, a0, 9` é um `nop` efetivo.

## Erros comuns
> [!warning] Cuidado
> - Usar `s*` sem salvar/restaurar numa função.
> - Supor que `t*`/`a*` sobrevivem a uma chamada de função (`jal`).
> - Confundir `x5` (`t0`) com `x10` (`a0`).

## Dicas de prova
> [!question] Como cai
> "Quais registradores uma função deve preservar?" → `s0–s11`, `sp` (e `ra` se chamar outra função).

## Resumo
`zero`=0; `ra`=retorno; `sp`=pilha; `a*`=argumentos/retorno; `t*`=temporários; `s*`=salvos.

## Veja também

- [[02 - Registradores e Memória]]

↩ [[MOC 05 - Linguagem de Máquina e Assembly]] · Próximo: [[Instruções aritméticas e lógicas em RISC-V]]
