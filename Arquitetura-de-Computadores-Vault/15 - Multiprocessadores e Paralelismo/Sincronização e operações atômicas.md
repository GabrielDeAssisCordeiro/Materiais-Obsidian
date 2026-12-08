---
titulo: "Sincronização e operações atômicas"
aliases:
  - "Spinlock"
  - "Test-and-set"
  - "Compare-and-swap"
  - "LR/SC"
  - "amoswap"
  - "Barreira"
  - "Data race"
tags:
  - "arquiteturadecomputadores"
  - "paralelismo"
  - "riscv"
tipo: "conceito"
nivel: "avancado"
criado: "2026-11-22"
relacionados:
  - "[[Consistência de memória]]"
  - "[[Coerência de cache]]"
  - "[[Memória compartilhada e troca de mensagens]]"
  - "[[Mutex]]"
  - "[[Data races]]"
---

# Sincronização e operações atômicas

## Definição
**Sincronização** coordena threads que compartilham dados. **Operações atômicas** (leitura-modificação-escrita indivisíveis) são o bloco básico para construir **locks**, **contadores** e **barreiras**. Sem elas, ocorrem **condições de corrida** (*data races*).

## Como funciona
**Primitivas de hardware:**
- **Test-and-set / swap atômico:** troca o valor de uma posição e devolve o antigo (RISC-V: `amoswap`; x86: `xchg`).
- **Compare-and-swap (CAS):** escreve só se o valor atual for o esperado (x86: `lock cmpxchg`).
- **Fetch-and-add:** `amoadd` (RISC-V), `lock xadd` (x86).
- **LR/SC** (*load-reserved / store-conditional*, RISC-V e ARM): `lr` marca uma reserva; `sc` só escreve se ninguém tocou o endereço (retorna 0 em caso de sucesso).

**Spinlock com `amoswap` (RISC-V, extensão A):**
```asm
lock:                                # a0 = endereço do lock (0 = livre)
    li    t0, 1
1:  amoswap.w.aq t1, t0, (a0)        # t1 = valor antigo; mem = 1 (acquire)
    bnez  t1, 1b                     # se já estava 1, tenta de novo
    ret
unlock:
    amoswap.w.rl x0, x0, (a0)        # mem = 0 (release)
    ret
```
**Incremento atômico com LR/SC:**
```asm
retry:
    lr.w  t0, (a0)
    addi  t0, t0, 1
    sc.w  t1, t0, (a0)               # t1 = 0 se sucesso
    bnez  t1, retry
```
Sufixos `.aq`/`.rl` impõem ordenação ([[Consistência de memória]]).

**Problemas:** **contenção** (a linha do lock "pinga" entre caches — [[Coerência de cache]]), **deadlock** (A espera B e B espera A), **inversão de prioridade**, **fome**. Remédios: locks de bilhete (*ticket*), filas (MCS), estruturas sem lock, reduzir seção crítica, **barreiras** para pontos de encontro.

```mermaid
flowchart LR
    T1["Thread 1: lê 5"] --> W1["escreve 6"]
    T2["Thread 2: lê 5"] --> W2["escreve 6"]
    W1 --> R["Resultado 6 (deveria ser 7)\n→ atualização perdida"]
    W2 --> R
```

## Exemplo resolvido
`contador++` em duas threads, $10^6$ incrementos cada, **sem** sincronização: cada incremento é *load–add–store*; se ambas leem 5 antes de qualquer escrita, as duas gravam 6 → **atualização perdida**. O resultado final é **menor que $2\times10^{6}$** e varia a cada execução.

Correções: `amoadd.w` (1 instrução atômica) ou lock em volta do incremento; o custo é a transferência da linha entre núcleos ($\sim$dezenas de ns por incremento sob contenção).

**Deadlock:** Thread A: `lock(X); lock(Y)`; Thread B: `lock(Y); lock(X)` → ambas ficam bloqueadas. Solução: **ordem global** de aquisição de locks.

## Erros comuns
> [!warning] Cuidado
> - Usar `volatile` esperando atomicidade.
> - Esquecer o `release` ao sair da seção crítica (ou o `acquire` ao entrar).
> - Misturar acessos atômicos e não atômicos à mesma variável.
> - Spinlock em seção crítica longa (desperdiça CPU); considere bloquear (mutex do SO).
> - Esquecer que `sc` pode falhar espuriamente (por isso o laço).

## Dicas de prova
> [!question] Como cai
> Escrever um spinlock com swap atômico; explicar por que `counter++` não é atômico.

## Resumo
Atômicas (`amo*`, CAS, LR/SC) evitam corridas; locks exigem acquire/release; cuidado com contenção e deadlock.

## Veja também

- [[Mutex]]
- [[Data races]]

↩ [[MOC 15 - Multiprocessadores e Paralelismo]] · Próximo: [[SIMD e processamento vetorial]]
