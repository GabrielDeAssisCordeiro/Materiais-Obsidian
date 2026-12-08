---
titulo: "MOC 16 - Arquiteturas Modernas"
aliases:
  - "MOC 16"
  - "Arquiteturas Modernas"
  - "16 - MOC Arquiteturas Modernas"
tags:
  - "arquiteturadecomputadores"
  - "arquiteturas-modernas"
tipo: "moc"
nivel: "avancado"
criado: "2026-11-22"
relacionados:
  - "[[Home - Arquitetura de Computadores]]"
  - "[[MOC 15 - Multiprocessadores e Paralelismo]]"
  - "[[MOC 17 - Projetos Práticos - Arquitetura de Computadores]]"
---

# MOC 16 - Arquiteturas Modernas

> [!info] Objetivo
> Ver como os conceitos do vault se combinam nos sistemas atuais: SoCs, chiplets, aceleradores (TPU/NPU), nuvem e uma visão geral da computação quântica.

| Ordem | Nota | Ideia central |
|---|---|---|
| 1 | [[Sistemas em um chip - SoC]] | Tudo integrado em um chip |
| 2 | [[Chiplets e empacotamento avançado]] | Dividir o chip em peças |
| 3 | [[Aceleradores e arquiteturas de domínio específico]] | Eficiência por especialização |
| 4 | [[TPU e NPUs]] | Arranjos sistólicos, baixa precisão |
| 5 | [[Computação em nuvem e datacenters]] | Escala, virtualização, PUE |
| 6 | [[Computação quântica em visão geral]] | Qubits, portas, limites |
| 7 | [[Tendências e futuro da arquitetura de computadores]] | CXL, PIM, segurança, RISC-V |

```mermaid
flowchart LR
    SOC[SoC] --> CH[Chiplets] --> AC[Aceleradores] --> TPU["TPU/NPU"]
    SOC --> N[Nuvem]
    AC --> Q[Quântica]
    N --> T[Tendências]
    TPU --> T
    Q --> T
```

↩ [[Home - Arquitetura de Computadores]] · ⬅ [[MOC 15 - Multiprocessadores e Paralelismo]] · ➡ [[MOC 17 - Projetos Práticos - Arquitetura de Computadores]]
