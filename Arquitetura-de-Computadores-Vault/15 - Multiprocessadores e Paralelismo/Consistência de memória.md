---
titulo: "Consistência de memória"
aliases:
  - "Memory consistency"
  - "Consistência sequencial"
  - "TSO"
  - "RVWMO"
  - "Fence"
  - "Litmus test"
  - "Modelos de memória"
tags:
  - "arquiteturadecomputadores"
  - "paralelismo"
  - "riscv"
tipo: "conceito"
nivel: "avancado"
criado: "2026-11-22"
relacionados:
  - "[[Coerência de cache]]"
  - "[[Sincronização e operações atômicas]]"
  - "[[Execução fora de ordem]]"
---

# Consistência de memória

## Definição
A **coerência** ([[Coerência de cache]]) trata de **um endereço**. O **modelo de consistência de memória** define **a ordem em que acessos a endereços diferentes, feitos por vários núcleos, podem ser observados**.

- **Consistência sequencial (SC)** (Lamport): o resultado é como se todas as operações executassem em **alguma ordem sequencial** que respeita a ordem de programa de cada thread.
- **TSO** (*Total Store Order*, x86): permite que um **load** passe à frente de um **store** anterior (buffer de stores); demais ordens preservadas.
- **Modelos fracos** (**RVWMO** do RISC-V, ARM): muitas reordenações permitidas; o programador usa **fences** ou *acquire/release*.

## Como funciona
Reordenações vêm de **buffers de store**, execução fora de ordem, caches e compiladores. Instruções de ordenação em RISC-V: `fence r,r`, `fence w,w`, `fence rw,rw` (completa); `.aq`/`.rl` em instruções atômicas; em C/C++: `std::atomic` com `memory_order`.

**Teste de litmus 1 — *Store buffering* (Dekker)** (inicialmente $x=y=0$):

| Thread 0 | Thread 1 |
|---|---|
| `x = 1` | `y = 1` |
| `r0 = y` | `r1 = x` |

- SC: $(r0,r1)\in\{(0,1),(1,0),(1,1)\}$ — **$(0,0)$ impossível**.
- TSO e modelos fracos: **$(0,0)$ é possível** (cada store ainda está no buffer). Com `fence rw,rw` entre o store e o load: $(0,0)$ proibido.

**Teste 2 — *Message passing*:**

| Thread 0 | Thread 1 |
|---|---|
| `dado = 42` | `while (flag == 0) ;` |
| `flag = 1` | `r = dado` |

- SC e TSO: $r=42$ sempre.
- RVWMO/ARM **sem fences**: $r$ pode ser $0$ (o store de `flag` pode ser visto antes do de `dado`). Correção: `fence w,w` entre os stores, `fence r,r` após o laço (ou *release/acquire*).

```mermaid
flowchart LR
    S["Programa (ordem de programa)"] --> R["Hardware/compilador reordenam"] --> O["Ordem observada por outros núcleos"]
    F["fence / acquire / release"] -. restringe .-> R
```

## Exemplo resolvido
Em RISC-V, publicar `dado` e depois `flag`:
```asm
    li   t0, 42
    sw   t0, 0(a0)        # dado = 42
    fence w,w             # garante: dado visível antes de flag
    li   t1, 1
    sw   t1, 0(a1)        # flag = 1
```
Leitor:
```asm
1:  lw   t2, 0(a1)        # lê flag
    beqz t2, 1b
    fence r,r             # garante: leitura de dado depois de flag
    lw   t3, 0(a0)        # dado = 42
```

## Erros comuns
> [!warning] Cuidado
> - Confundir coerência com consistência.
> - Supor SC em hardware real (x86 é TSO; ARM e RISC-V são fracos).
> - Usar `volatile` em C como substituto de sincronização entre threads (não gera barreiras).
> - Esquecer que **o compilador** também reordena.

## Dicas de prova
> [!question] Como cai
> Dado um litmus test, listar os resultados permitidos em SC e em modelos relaxados; onde colocar a fence.

## Resumo
Coerência = um endereço; consistência = ordem entre endereços; SC é forte, x86 TSO é intermediário, RISC-V/ARM são fracos e exigem fences.

↩ [[MOC 15 - Multiprocessadores e Paralelismo]] · Próximo: [[Sincronização e operações atômicas]]
