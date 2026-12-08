---
titulo: "Links e ferramentas"
aliases:
  - "Links e ferramentas"
tags:
  - "arquiteturadecomputadores"
  - "referencia"
tipo: "referencia"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Ferramentas para praticar assembly]]"
  - "[[Bibliografia e leituras]]"
---

# Links e ferramentas

> [!warning] Verifique os links
> Endereços podem mudar. Se algum não abrir, procure o nome da ferramenta em um buscador.

## Simuladores e ambientes RISC-V
| Ferramenta | Endereço | Uso |
|---|---|---|
| RARS (simulador RISC-V em Java) | https://github.com/TheThirdOne/rars | Assembly RV32IM com `ecall` |
| Venus (simulador web, CS61C) | https://venus.cs61c.org | Rodar assembly no navegador |
| Ripes (simulador gráfico com pipeline) | https://github.com/mortbopet/Ripes | Ver o pipeline e o caminho de dados |
| Especificações RISC-V | https://riscv.org/technical/specifications/ | ISA oficial |
| Compiler Explorer | https://godbolt.org | Ver o assembly de C em x86, ARM, RISC-V |

## Lógica digital
| Ferramenta | Endereço |
|---|---|
| Logisim-evolution | https://github.com/logisim-evolution/logisim-evolution |
| Digital (H. Neemann) | https://github.com/hneemann/Digital |
| Nand2Tetris | https://www.nand2tetris.org |

## Desempenho e dados reais
| Recurso | Endereço |
|---|---|
| SPEC (benchmarks de CPU) | https://www.spec.org |
| TOP500 (supercomputadores) | https://www.top500.org |
| WikiChip (microarquiteturas) | https://en.wikichip.org |
| uops.info (latências e vazão de instruções x86) | https://uops.info |
| Manuais de otimização de Agner Fog | https://www.agner.org/optimize/ |

## Ferramentas de linha de comando
- `perf stat -e instructions,cycles,cache-misses ./programa` (Linux): IPC, CPI, faltas de cache.
- `lscpu`, `lstopo` (hwloc): topologia de núcleos, caches e NUMA.
- `riscv64-unknown-elf-gcc`, `objdump -d`: compilar e desmontar para RISC-V.
- `valgrind --tool=cachegrind`: simulação de cache; `--tool=lackey --trace-mem=yes`: trilhas de memória.
- `fio`: benchmark de armazenamento (IOPS, vazão, latência).

## Obsidian
- Site: https://obsidian.md. Recursos nativos usados neste vault: wikilinks, backlinks, grafo, Canvas, callouts, Mermaid, LaTeX.

Relacionado: [[Ferramentas para praticar assembly]] · [[Bibliografia e leituras]]

↩ [[MOC 19 - Referências - Arquitetura de Computadores]]
