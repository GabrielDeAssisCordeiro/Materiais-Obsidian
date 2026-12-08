---
titulo: "Tabela - Conversões e potências de 2"
aliases:
  - "Tabela - Conversões e potências de 2"
tags:
  - "arquiteturadecomputadores"
  - "referencia"
  - "representacao-de-dados"
tipo: "referencia"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Sistemas de numeração]]"
  - "[[Unidades de informação]]"
---

# Tabela - Conversões e potências de 2

## Dígitos 0–15

| Dec | Bin | Oct | Hex |
|---|---|---|---|
| 0 | 0000 | 0 | 0 |
| 1 | 0001 | 1 | 1 |
| 2 | 0010 | 2 | 2 |
| 3 | 0011 | 3 | 3 |
| 4 | 0100 | 4 | 4 |
| 5 | 0101 | 5 | 5 |
| 6 | 0110 | 6 | 6 |
| 7 | 0111 | 7 | 7 |
| 8 | 1000 | 10 | 8 |
| 9 | 1001 | 11 | 9 |
| 10 | 1010 | 12 | A |
| 11 | 1011 | 13 | B |
| 12 | 1100 | 14 | C |
| 13 | 1101 | 15 | D |
| 14 | 1110 | 16 | E |
| 15 | 1111 | 17 | F |

## Potências de 2

| $2^n$ | Valor | Nome usual |
|---|---|---|
| $2^{0}$ | 1 |  |
| $2^{1}$ | 2 |  |
| $2^{2}$ | 4 |  |
| $2^{3}$ | 8 |  |
| $2^{4}$ | 16 |  |
| $2^{5}$ | 32 |  |
| $2^{6}$ | 64 |  |
| $2^{7}$ | 128 |  |
| $2^{8}$ | 256 |  |
| $2^{9}$ | 512 |  |
| $2^{10}$ | 1 024 | 1 KiB |
| $2^{12}$ | 4 096 |  |
| $2^{13}$ | 8 192 |  |
| $2^{16}$ | 65 536 | 64 KiB |
| $2^{20}$ | 1 048 576 | 1 MiB |
| $2^{24}$ | 16 777 216 | 16 MiB |
| $2^{30}$ | 1 073 741 824 | 1 GiB |
| $2^{32}$ | 4 294 967 296 | 4 GiB |
| $2^{39}$ | 549 755 813 888 |  |
| $2^{40}$ | 1 099 511 627 776 | 1 TiB |
| $2^{48}$ | 281 474 976 710 656 | 256 TiB |
| $2^{57}$ | 144 115 188 075 855 872 |  |
| $2^{64}$ | 18 446 744 073 709 551 616 | 16 EiB |

## Prefixos decimais (SI) × binários (IEC)

| Decimal | Valor | Binário | Valor | Diferença |
|---|---|---|---|---|
| kB | $10^{3}$ | KiB | $2^{10}$ | 2,40% |
| MB | $10^{6}$ | MiB | $2^{20}$ | 4,86% |
| GB | $10^{9}$ | GiB | $2^{30}$ | 7,37% |
| TB | $10^{12}$ | TiB | $2^{40}$ | 9,95% |
| PB | $10^{15}$ | PiB | $2^{50}$ | 12,59% |

Conversão: $\dfrac{x\ \text{GB}}{1{,}0737}=x\ \text{GiB}$ aproximadamente. Disco de 500 GB $=465{,}66$ GiB; de 1 TB $=931{,}32$ GiB.

## Bits de endereço × espaço

| Bits | Espaço (bytes) | Exemplo |
|---|---|---|
| 16 | 64 KiB | microcontroladores clássicos |
| 32 | 4 GiB | RV32, x86 de 32 bits |
| 39 | 512 GiB | espaço virtual do Sv39 |
| 48 | 256 TiB | x86-64 / ARM64 / Sv48 (4 níveis) |
| 57 | 128 PiB | x86-64 com 5 níveis |

## Tempo × ciclos

| Frequência | Período | Distância da luz em 1 ciclo |
|---|---|---|
| 1 GHz | 1 ns | 30 cm |
| 3 GHz | 0,333 ns | $\approx10$ cm |
| 5 GHz | 0,2 ns | 6 cm |

A 3 GHz: 1 ns $=3$ ciclos; 80 ns (DRAM) $=240$ ciclos; 100 µs (SSD) $=3\times10^{5}$; 8 ms (HDD) $=2{,}4\times10^{7}$ ciclos. Prefixos: ms $=10^{-3}$; µs $=10^{-6}$; ns $=10^{-9}$; ps $=10^{-12}$; pJ $=10^{-12}$ J.

## ASCII (subconjunto útil)

| Faixa / código | Significado |
|---|---|
| `0x00` | NUL |
| `0x09` / `0x0A` / `0x0D` | TAB / LF (`\n`) / CR |
| `0x20` | espaço |
| `0x30`–`0x39` | `'0'`–`'9'` (valor = código − `0x30`) |
| `0x41`–`0x5A` | `'A'`–`'Z'` |
| `0x61`–`0x7A` | `'a'`–`'z'` (código = maiúscula + `0x20`) |
| `0x7F` | DEL |

## Hex ↔ binário (por dígito)
`0`=0000 · `1`=0001 · `2`=0010 · `3`=0011 · `4`=0100 · `5`=0101 · `6`=0110 · `7`=0111 · `8`=1000 · `9`=1001 · `A`=1010 · `B`=1011 · `C`=1100 · `D`=1101 · `E`=1110 · `F`=1111

Notas de origem: [[Sistemas de numeração]] · [[Conversão entre bases]] · [[Unidades de informação]] · [[ASCII e Unicode]]

↩ [[MOC 19 - Referências - Arquitetura de Computadores]]
