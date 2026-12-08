---
titulo: "MOC 06 - Processador"
aliases:
  - "MOC 06"
  - "Processador"
  - "06 - MOC Processador"
tags:
  - "arquiteturadecomputadores"
  - "processador"
tipo: "moc"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Home - Arquitetura de Computadores]]"
  - "[[MOC 05 - Linguagem de Máquina e Assembly]]"
  - "[[MOC 07 - Desempenho]]"
---

# MOC 06 - Processador

> [!info] Objetivo
> Abrir a "caixa-preta" da CPU: registradores, caminho de dados, unidade de controle e como uma instrução RISC-V é realmente executada.

| Ordem | Nota | Ideia central |
|---|---|---|
| 1 | [[Visão geral da CPU]] | Blocos e registradores internos |
| 2 | [[Ciclo busca-decodificação-execução]] | As fases de uma instrução |
| 3 | [[Caminho de dados monociclo]] | Implementação simples e seu caminho crítico |
| 4 | [[Unidade de controle e sinais de controle]] | Tabela de controle e controle da ULA |
| 5 | [[Processador multiciclo]] | Uma instrução em vários ciclos |
| 6 | [[Microprogramação]] | Controle por microcódigo |
| 7 | [[Exceções e interrupções no processador]] | Traps, `mepc`, `mcause` |

```mermaid
flowchart LR
    V[Visão geral] --> C[Ciclo de instrução] --> D[Caminho de dados] --> U[Controle]
    U --> M[Multiciclo] --> MP[Microprogramação]
    U --> E[Exceções]
    D -.->|próximo passo| P["08 - MOC Pipeline"]
```

↩ [[Home - Arquitetura de Computadores]] · ⬅ [[MOC 05 - Linguagem de Máquina e Assembly]] · ➡ [[MOC 07 - Desempenho]]
