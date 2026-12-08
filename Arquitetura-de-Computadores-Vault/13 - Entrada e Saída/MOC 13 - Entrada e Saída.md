---
titulo: "MOC 13 - Entrada e Saída"
aliases:
  - "MOC 13"
  - "13 - MOC Entrada e Saída"
tags:
  - "arquiteturadecomputadores"
  - "entrada-saida"
tipo: "moc"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Home - Arquitetura de Computadores]]"
  - "[[MOC 12 - Memória Virtual]]"
  - "[[MOC 14 - Armazenamento]]"
---

# MOC 13 - Entrada e Saída

> [!info] Objetivo
> Entender como a CPU conversa com o mundo externo: barramentos, controladores, E/S programada, interrupções, DMA e as interfaces PCIe e USB.

| Ordem | Nota | Ideia central |
|---|---|---|
| 1 | [[Visão geral de entrada e saída]] | Dispositivos, controladores, MMIO |
| 2 | [[Barramentos]] | Largura, taxa, arbitragem |
| 3 | [[Entrada e saída programada e polling]] | CPU consulta o dispositivo |
| 4 | [[Interrupções de entrada e saída]] | Dispositivo avisa a CPU |
| 5 | [[DMA]] | Transferência sem a CPU |
| 6 | [[PCIe]] | Interconexão serial de alta velocidade |
| 7 | [[USB]] | Periféricos externos |
| 8 | [[Controladores de dispositivo e drivers]] | Registradores, driver, exemplo de UART |
| 9 | [[Desempenho de entrada e saída]] | Latência, vazão, IOPS, Amdahl |

```mermaid
flowchart LR
    V[Visão geral] --> B[Barramentos] --> P[Polling] --> I[Interrupções] --> D[DMA]
    B --> PC[PCIe] & U[USB]
    V --> C[Controladores e drivers]
    D --> DE[Desempenho de E/S]
    I --> DE
```

↩ [[Home - Arquitetura de Computadores]] · ⬅ [[MOC 12 - Memória Virtual]] · ➡ [[MOC 14 - Armazenamento]]
