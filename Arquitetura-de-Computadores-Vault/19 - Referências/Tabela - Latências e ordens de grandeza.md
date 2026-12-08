---
titulo: "Tabela - Latências e ordens de grandeza"
aliases:
  - "Tabela - Latências e ordens de grandeza"
tags:
  - "arquiteturadecomputadores"
  - "referencia"
  - "desempenho"
tipo: "referencia"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Hierarquia de memória]]"
  - "[[MOC 10 - Hierarquia de Memória]]"
---

# Tabela - Latências e ordens de grandeza

> [!info] Valores aproximados
> Ordens de grandeza típicas de sistemas atuais; variam por geração e fabricante. Servem para raciocinar, não para especificar.

## Latências

| Nível | Latência | Ciclos a 3 GHz | Escala humana (L1 = 1 s) |
|---|---|---|---|
| Registrador | < 0,3 ns | ~1 | — |
| Cache L1 | ~1 ns | 3–5 | 1 s |
| Cache L2 | 3–5 ns | 10–15 | 4 s |
| Cache L3 | 10–20 ns | 30–60 | 15 s |
| DRAM | 60–100 ns | ~240 | 80 s |
| SSD NVMe | 20–100 µs | $\sim2\times10^{5}$ | ~22 h |
| HDD | 5–10 ms | $\sim2{,}4\times10^{7}$ | ~93 dias |
| Rede (mesmo datacenter) | 50–500 µs | — | — |
| Rede (entre continentes) | 100–200 ms | — | — |

Outras: troca de contexto (µs), falta de página com SSD (~100 µs), falta de página com HDD (~8 ms), `syscall` (centenas de ns).

## Banda

| Interface | Banda (por sentido) |
|---|---|
| DDR4-3200 (1 canal) | 25,6 GB/s |
| DDR5-4800 (1 canal) | 38,4 GB/s |
| GDDR6 (chip de 32 bits a 16 Gb/s) | 64 GB/s |
| HBM2E (1 pilha) | ≈ 460 GB/s |
| PCIe Gen 4 x16 | ≈ 31,5 GB/s |
| PCIe Gen 5 x16 | ≈ 63 GB/s |
| NVMe Gen 4 x4 | ≈ 7,9 GB/s |
| SATA III | ≈ 600 MB/s |
| USB 3.2 Gen 1 (útil) | ≈ 500 MB/s |
| Ethernet 10 GbE / 100 GbE | 1,25 GB/s / 12,5 GB/s |

## Energia por operação (≈ 45 nm; ordem de grandeza)

| Operação | Energia |
|---|---|
| Soma de inteiros de 32 bits | ~0,1 pJ |
| Multiplicação FP32 | ~3,7 pJ |
| Leitura de 32 bits em SRAM de 8 KiB | ~5 pJ |
| Leitura de 32 bits na DRAM | ~640 pJ |

Mover dados custa **muito** mais que calcular — base das [[Aceleradores e arquiteturas de domínio específico|arquiteturas de domínio específico]].

## Capacidades e tamanhos típicos
L1: 32–64 KiB · L2: 256 KiB–2 MiB · L3: 8–64+ MiB · DRAM: 8–512 GiB · SSD: 256 GB–8 TB · HDD: 1–24 TB · linha de cache: 64 B · página: 4 KiB (2 MiB e 1 GiB como *huge pages*).

Notas de origem: [[Hierarquia de memória]] · [[Evolução da DRAM e largura de banda]] · [[PCIe]] · [[Interfaces de armazenamento SATA SAS e NVMe]]

↩ [[MOC 19 - Referências - Arquitetura de Computadores]]
