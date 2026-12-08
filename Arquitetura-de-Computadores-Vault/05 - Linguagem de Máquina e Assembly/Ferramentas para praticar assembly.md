---
titulo: "Ferramentas para praticar assembly"
aliases:
  - "RARS"
  - "Venus"
  - "Ripes"
  - "Spike"
  - "GCC RISC-V"
tags:
  - "arquiteturadecomputadores"
  - "assembly"
  - "riscv"
tipo: "guia"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Exemplos de programas em RISC-V]]"
  - "[[Do assembly ao binário]]"
  - "[[MOC 17 - Projetos Práticos - Arquitetura de Computadores]]"
  - "[[Compiler Explorer]]"
---

# Ferramentas para praticar assembly

## Definição
Programas que permitem escrever, montar, executar e depurar assembly RISC-V sem hardware real.

## Como funciona

| Ferramenta | Tipo | Para quê |
|---|---|---|
| **RARS** | Simulador (Java) | Editor + montador + simulador com `ecall`, janela de registradores/memória |
| **Venus** | Simulador web | Rodar trechos rapidamente, ver código de máquina |
| **Ripes** | Simulador gráfico | Visualizar o **pipeline** e o caminho de dados passo a passo |
| **riscv-gnu-toolchain** (GCC/binutils) | Compilador cruzado | Gerar assembly e binários reais |
| **Spike / QEMU** | Emuladores | Executar binários RISC-V |
| **Compiler Explorer (godbolt)** | Web | Ver o assembly gerado a partir de C para RISC-V, x86, ARM |
| Mini emulador próprio (Python) | Projeto | Ver [[MOC 17 - Projetos Práticos - Arquitetura de Computadores]] |

Fluxo com toolchain:
```bash
riscv64-unknown-elf-gcc -march=rv32im -mabi=ilp32 -O1 -S soma.c   # gera soma.s
riscv64-unknown-elf-gcc -march=rv32im -mabi=ilp32 -O1 -c soma.c   # gera soma.o
riscv64-unknown-elf-objdump -d soma.o                              # desmonta
```

```mermaid
flowchart LR
    E[Escrever .s] --> M[Montar] --> X[Executar passo a passo] --> I[Inspecionar registradores e memória] --> E
```

## Exemplo resolvido
Roteiro de estudo com RARS:
1. Cole o programa "soma de vetor" de [[Exemplos de programas em RISC-V]].
2. Monte (*Assemble*) e execute passo a passo; observe `t2` mudando: $3,4,8,9,14$.
3. Confira a aba de memória: `vetor` na área `.data`.
4. Altere o vetor e verifique o novo resultado.

## Erros comuns
> [!warning] Cuidado
> - Esquecer `.data`/`.text` e ter dados no segmento errado.
> - Usar códigos de `ecall` de outro simulador.
> - Comparar a saída do GCC (otimizada) com o código escrito à mão sem considerar as flags `-O`.

## Dicas de prova
> [!question] Como cai
> Para provas práticas, treine em um simulador com rastreio: registradores antes/depois de cada instrução.

## Resumo
RARS/Venus para começar, Ripes para ver o pipeline, GCC/godbolt para ver como compiladores geram assembly.

## Veja também

- [[Compiler Explorer]]

↩ [[MOC 05 - Linguagem de Máquina e Assembly]] · Próxima pasta: [[MOC 06 - Processador]]
