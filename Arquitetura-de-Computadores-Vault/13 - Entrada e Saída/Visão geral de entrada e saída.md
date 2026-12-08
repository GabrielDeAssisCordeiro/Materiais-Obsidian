---
titulo: "Visão geral de entrada e saída"
aliases:
  - "E/S"
  - "I/O"
  - "MMIO"
  - "Memory-mapped I/O"
  - "Port-mapped I/O"
  - "Dispositivos de E/S"
  - "Visão geral de E/S"
tags:
  - "arquiteturadecomputadores"
  - "entrada-saida"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Componentes básicos de um computador]]"
  - "[[Controladores de dispositivo e drivers]]"
  - "[[Barramentos]]"
  - "[[Entrada e Saída (E-S)]]"
---

# Visão geral de entrada e saída

## Definição
**Entrada e Saída (E/S)** reúne tudo que conecta o processador ao mundo externo: teclado, rede, vídeo, discos, sensores. Cada dispositivo é acessado por um **controlador** (hardware) com **registradores** próprios, controlado por um **driver** (software do SO).

## Como funciona
Dispositivos diferem muito em **taxa de dados** (ordens de grandeza):

| Dispositivo | Taxa típica |
|---|---|
| Teclado / mouse | bytes/s |
| Áudio | ~100 KB/s – 1 MB/s |
| Ethernet 1 Gb/s | 125 MB/s |
| SSD NVMe | GB/s |
| GPU (PCIe) | dezenas de GB/s |

**Como a CPU endereça um dispositivo:**
- **E/S mapeada em memória (MMIO)**: registradores do dispositivo ocupam endereços do espaço de memória; usa-se `lw/sw` comuns. É o modelo de **RISC-V** e ARM.
- **E/S mapeada em portas (port-mapped)**: espaço separado, acessado por instruções especiais (`in`/`out` do x86).

```mermaid
flowchart LR
    CPU --- BUS(("Barramento / interconexão"))
    BUS --- MEM[(RAM)]
    BUS --- C1["Controlador de disco"] --- D1[(SSD/HDD)]
    BUS --- C2["Controlador de rede"] --- D2[Rede]
    BUS --- C3["Controlador USB"] --- D3[Teclado/Mouse]
```

Três formas de sincronizar CPU e dispositivo: **polling** ([[Entrada e saída programada e polling]]), **interrupções** ([[Interrupções de entrada e saída]]) e **DMA** ([[DMA]]).

## Exemplo resolvido
Mapa de endereços hipotético (RISC-V, 32 bits):

| Faixa | Conteúdo |
|---|---|
| `0x0000_0000`–`0x0FFF_FFFF` | ROM / boot |
| `0x1000_0000`–`0x1000_00FF` | UART (registradores MMIO) |
| `0x8000_0000`–… | RAM |

`sb a0, 0(t0)` com `t0 = 0x10000000` **não** grava na RAM: envia o byte ao registrador de dados da UART.

## Erros comuns
> [!warning] Cuidado
> - Tratar registradores MMIO como memória comum: o compilador pode eliminar/reordenar acessos (use `volatile`) e **caches** não devem armazená-los (região *não cacheável*).
> - Achar que o dispositivo é "o controlador": o controlador é a interface eletrônica do dispositivo.
> - Confundir MMIO com DMA.

## Dicas de prova
> [!question] Como cai
> Diferenciar MMIO × port-mapped; dizer qual a vantagem do MMIO (instruções de memória comuns).

## Resumo
Dispositivos têm controladores com registradores acessados por MMIO ou portas; sincronização por polling, interrupção ou DMA.

## Veja também

- [[Entrada e Saída (E-S)]]

↩ [[MOC 13 - Entrada e Saída]] · Próximo: [[Barramentos]]
