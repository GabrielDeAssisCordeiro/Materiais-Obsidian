---
titulo: "Hierarquia de memória"
aliases:
  - "Pirâmide de memória"
  - "Memory hierarchy"
  - "Memory wall"
tags:
  - "arquiteturadecomputadores"
  - "memoria"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Princípio da localidade]]"
  - "[[Gargalo de von Neumann]]"
  - "[[MOC 11 - Memória Cache]]"
---

# Hierarquia de memória

## Definição
Organização da memória em **níveis**: os mais próximos da CPU são pequenos, rápidos e caros por bit; os mais distantes são grandes, lentos e baratos. A hierarquia dá a **ilusão** de uma memória grande e rápida, graças à [[Princípio da localidade|localidade]].

## Como funciona
Ordens de grandeza típicas (computadores atuais; variam por modelo):

| Nível | Tecnologia | Latência | Capacidade típica |
|---|---|---|---|
| Registradores | Flip-flops / SRAM | < 1 ns | ~1 KiB |
| Cache L1 | SRAM | ~1 ns (3–5 ciclos) | 32–64 KiB por núcleo |
| Cache L2 | SRAM | ~3–5 ns | 256 KiB–2 MiB |
| Cache L3 | SRAM | ~10–20 ns | 8–64+ MiB (compartilhada) |
| Memória principal | DRAM | ~60–100 ns | GiB |
| SSD (NVMe) | Flash NAND | ~20–100 µs | centenas de GB–TB |
| HDD | Magnético | ~5–10 ms | TB |

```mermaid
flowchart TB
    A["Registradores\n(menor, mais rápido, mais caro/bit)"] --> B["Caches L1/L2/L3"] --> C["Memória principal (DRAM)"] --> D["Armazenamento (SSD/HDD)"]
    D -.maior, mais lento, mais barato.-> D
```

Propriedades: **inclusão** (dados de um nível existem no nível abaixo, em geral); dados migram em **blocos** (linhas de cache, páginas).

## Exemplo resolvido
Em uma CPU de $3$ GHz (1 ciclo $\approx 0{,}33$ ns):
- DRAM a $80$ ns → $80\times10^{-9}\times3\times10^{9} = 240$ ciclos.
- SSD a $80$ µs → $240\,000$ ciclos.
- HDD a $8$ ms → $24\,000\,000$ ciclos.

**Analogia em escala humana** (L1 = 1 s): DRAM $=80$ s; SSD $\approx 22$ horas; HDD $\approx 93$ dias.

Sem caches, uma CPU com $CPI=1$ pararia $\approx240$ ciclos a cada acesso à DRAM — a hierarquia é indispensável.

## Erros comuns
> [!warning] Cuidado
> - Achar que "mais cache" sempre resolve: caches maiores são **mais lentas**.
> - Confundir **latência** com **largura de banda** (HBM tem muita largura, latência similar à DRAM).
> - Tratar os números como constantes: mudam por geração e modelo.

## Dicas de prova
> [!question] Como cai
> "Por que usar hierarquia?" → relação custo/desempenho e localidade. Ordene níveis por latência e capacidade.

## Resumo
Níveis pequenos/rápidos perto da CPU, grandes/lentos longe; a localidade faz o conjunto parecer rápido e grande.

↩ [[MOC 10 - Hierarquia de Memória]] · Próximo: [[Princípio da localidade]]
