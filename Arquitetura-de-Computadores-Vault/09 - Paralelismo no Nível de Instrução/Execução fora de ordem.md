---
titulo: "Execução fora de ordem"
aliases:
  - "Out-of-order"
  - "OoO"
  - "Tomasulo"
  - "Estações de reserva"
  - "Reorder buffer"
  - "ROB"
  - "Escalonamento dinâmico"
tags:
  - "arquiteturadecomputadores"
  - "ilp"
tipo: "conceito"
nivel: "avancado"
criado: "2026-11-22"
relacionados:
  - "[[Renomeação de registradores]]"
  - "[[Execução especulativa]]"
  - "[[Hazards de dados]]"
---

# Execução fora de ordem

## Definição
**Execução fora de ordem (OoO)** permite que instruções **prontas** (operandos disponíveis) executem antes de instruções anteriores que estão esperando, sempre **preservando a semântica** do programa. O algoritmo clássico é o de **Tomasulo** (IBM 360/91, 1967).

## Como funciona
Etapas (visão moderna):
1. **Busca/decodificação em ordem.**
2. **Despacho (*issue*)**: renomeia registradores ([[Renomeação de registradores]]), aloca entrada no **ROB** e em uma **estação de reserva** (fila de espera).
3. **Execução fora de ordem**: a instrução executa quando todos os operandos chegam (via **CDB**, o barramento de resultados comum).
4. **Escrita do resultado** e *wakeup* das dependentes.
5. **Efetivação (*commit/retire*) em ordem**, pelo **ROB** (*Reorder Buffer*), que garante **exceções precisas** e permite desfazer especulação.

```mermaid
flowchart LR
    F[Busca/Decodifica\nem ordem] --> R[Renomeia + aloca ROB] --> RS[("Estações de reserva")] --> EX["Unidades funcionais\n(fora de ordem)"] --> ROB[("ROB")] --> C["Commit em ordem"]
    EX -->|CDB| RS
```

## Exemplo resolvido
Latências: `lw` $=5$ ciclos (acerto lento/cache), demais $=1$. Emissão de 1 instrução/ciclo.

```
1: lw  x1, 0(x2)
2: add x3, x1, x4     # depende de 1
3: sub x5, x6, x7
4: and x8, x9, x10
```

| | Em ordem | Fora de ordem |
|---|---|---|
| `lw` | ciclos 1–5 | ciclos 1–5 |
| `add` | ciclo 6 (espera `lw`) | ciclo 6 (espera na estação) |
| `sub` | ciclo 7 (bloqueada atrás de `add`) | ciclo 3 |
| `and` | ciclo 8 | ciclo 4 |
| **Total** | **8 ciclos** | **6 ciclos** |

Ganho idealizado: $8/6 = 1{,}33\times$. Os resultados de `sub`/`and` ficam no ROB e só são **efetivados em ordem** depois de `lw` e `add`. OoO **esconde latência** de loads e de unidades lentas.

## Erros comuns
> [!warning] Cuidado
> - Achar que as instruções "terminam" fora de ordem do ponto de vista do programador: o **commit** é em ordem.
> - Esquecer o ROB: sem ele, exceções ficam imprecisas.
> - Esquecer o custo: janelas de centenas de entradas aumentam área e energia.

## Dicas de prova
> [!question] Como cai
> Diferenciar emissão (*issue*), execução e efetivação (*commit*); desenhar a linha do tempo de um trecho em ordem × fora de ordem.

## Resumo
OoO executa o que está pronto; ROB efetiva em ordem; ganho vem de esconder latências e extrair mais ILP.

↩ [[MOC 09 - Paralelismo no Nível de Instrução]] · Próximo: [[Renomeação de registradores]]
