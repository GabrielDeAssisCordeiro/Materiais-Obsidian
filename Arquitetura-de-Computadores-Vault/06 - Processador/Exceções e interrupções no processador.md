---
titulo: "Exceções e interrupções no processador"
aliases:
  - "Trap"
  - "Exceção"
  - "Interrupção"
  - "mepc"
  - "mcause"
  - "mtvec"
  - "mret"
tags:
  - "arquiteturadecomputadores"
  - "processador"
  - "riscv"
tipo: "conceito"
nivel: "avancado"
criado: "2026-11-22"
relacionados:
  - "[[Pseudoinstruções e chamadas de sistema]]"
  - "[[MOC 13 - Entrada e Saída]]"
  - "[[Processador multiciclo]]"
  - "[[Traps e Exceções]]"
---

# Exceções e interrupções no processador

## Definição
- **Exceção**: evento **síncrono** causado pela instrução em execução (instrução ilegal, acesso inválido, `ecall`, falta de página).
- **Interrupção**: evento **assíncrono** vindo de fora (timer, dispositivo de E/S).
- **Trap**: termo geral para ambos; o processador desvia para um **tratador** e depois retoma o programa.

## Como funciona
Em RISC-V (modo máquina), registradores de controle e status (CSRs):

| CSR | Função |
|---|---|
| `mepc` | PC da instrução que causou a exceção (ou a ser retomada) |
| `mcause` | Causa (bit 31 = 1 → interrupção) |
| `mtvec` | Endereço-base do tratador |
| `mstatus` | Habilitação de interrupções, modo anterior |

Sequência de um trap: (1) completa/descarta instruções; (2) `mepc ← PC`; (3) `mcause ← código`; (4) desabilita interrupções; (5) `PC ← mtvec`. O tratador termina com `mret`, que faz `PC ← mepc`.

Códigos de `mcause` (exceções): 2 = instrução ilegal, 4/6 = desalinhamento de load/store, 5/7 = falha de acesso a load/store, 8 = `ecall` do modo usuário. Interrupções: 3 = software, 7 = timer, 11 = externa.

```mermaid
sequenceDiagram
    participant P as Programa
    participant H as Hardware
    participant T as Tratador
    P->>H: evento (exceção/interrupção)
    H->>H: mepc ← PC; mcause ← código; PC ← mtvec
    H->>T: executa tratador
    T->>H: mret
    H->>P: PC ← mepc (retoma)
```

> [!info] Exceção precisa
> O estado visível deve ser como se todas as instruções **anteriores** tivessem terminado e nenhuma posterior tivesse começado. Em pipelines/fora de ordem isso exige cuidado extra.

## Exemplo resolvido
Timer interrompe em `PC = 0x400120`: `mepc = 0x400120`; `mcause = 0x80000007` (bit 31 = 1, código 7). Tratador roda, termina com `mret`; execução continua em `0x400120`.

**`ecall` do modo usuário em `PC = 0x400200`:** `mcause = 8`; para voltar **depois** do `ecall`, o tratador soma 4: `mepc ← mepc + 4` (senão repetiria a chamada).

## Erros comuns
> [!warning] Cuidado
> - Esquecer de avançar `mepc` em `ecall`/`ebreak`: laço infinito de chamadas.
> - Confundir exceção (síncrona) com interrupção (assíncrona).
> - Não salvar os registradores usados pelo tratador.

## Dicas de prova
> [!question] Como cai
> "Cite um exemplo de exceção e um de interrupção." Exceção: divisão por zero/instrução ilegal; interrupção: teclado, timer.

## Resumo
Trap: salva PC em `mepc`, grava causa em `mcause`, salta para `mtvec`; `mret` retoma. Exceção = síncrona; interrupção = assíncrona.

## Veja também

- [[Traps e Exceções]]

↩ [[MOC 06 - Processador]] · Próxima pasta: [[MOC 07 - Desempenho]]
