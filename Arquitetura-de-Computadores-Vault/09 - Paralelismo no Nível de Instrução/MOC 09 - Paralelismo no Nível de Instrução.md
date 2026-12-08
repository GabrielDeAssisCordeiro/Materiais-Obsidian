---
titulo: "MOC 09 - Paralelismo no Nível de Instrução"
aliases:
  - "MOC 09"
  - "ILP"
  - "Paralelismo no Nível de Instrução"
  - "09 - MOC Paralelismo no Nível de Instrução"
tags:
  - "arquiteturadecomputadores"
  - "ilp"
tipo: "moc"
nivel: "avancado"
criado: "2026-11-22"
relacionados:
  - "[[Home - Arquitetura de Computadores]]"
  - "[[MOC 08 - Pipeline]]"
  - "[[MOC 10 - Hierarquia de Memória]]"
---

# MOC 09 - Paralelismo no Nível de Instrução

> [!info] Objetivo
> Ir além de 1 instrução por ciclo: emitir várias instruções, executá-las fora de ordem, renomear registradores, especular e compartilhar o núcleo entre threads.

| Ordem | Nota | Ideia central |
|---|---|---|
| 1 | [[ILP e dependências]] | Quanto paralelismo o programa oferece |
| 2 | [[Processadores superescalares]] | Emissão múltipla |
| 3 | [[Execução fora de ordem]] | Estações de reserva, ROB |
| 4 | [[Renomeação de registradores]] | Eliminar WAR e WAW |
| 5 | [[Execução especulativa]] | Executar antes de saber |
| 6 | [[VLIW e EPIC]] | O compilador agenda |
| 7 | [[Multithreading e SMT]] | Várias threads por núcleo |
| 8 | [[Limites do ILP e regra de Pollack]] | Por que vieram os multicores |

```mermaid
flowchart LR
    D[ILP e dependências] --> S[Superescalar] --> O[Fora de ordem] --> R[Renomeação]
    O --> E[Especulação]
    D --> V[VLIW/EPIC]
    S --> T[SMT]
    E --> L[Limites]
    T --> L
```

↩ [[Home - Arquitetura de Computadores]] · ⬅ [[MOC 08 - Pipeline]] · ➡ [[MOC 10 - Hierarquia de Memória]]
