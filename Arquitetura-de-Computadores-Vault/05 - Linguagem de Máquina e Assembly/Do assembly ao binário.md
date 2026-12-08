---
titulo: "Do assembly ao binário"
aliases:
  - "Montador"
  - "Ligador"
  - "Linker"
  - "Carregador"
  - "Loader"
  - "Compilação"
  - "Código objeto"
tags:
  - "arquiteturadecomputadores"
  - "assembly"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Pseudoinstruções e chamadas de sistema]]"
  - "[[Formatos de instrução RISC-V]]"
  - "[[MOC 12 - Memória Virtual]]"
---

# Do assembly ao binário

## Definição
Caminho que leva um programa em linguagem de alto nível até a execução: **compilação → montagem → ligação → carga**.

## Como funciona
```mermaid
flowchart LR
    C["programa.c"] -->|compilador| S["programa.s (assembly)"] -->|montador| O["programa.o (objeto)"]
    LIB["bibliotecas .o/.a"] --> L
    O --> L["Ligador (linker)"] --> EXE["executável"] -->|carregador (SO)| MEM[(Memória)]
```

- **Montador**: expande pseudoinstruções, resolve rótulos locais, gera código de máquina e **tabela de símbolos**; deixa **relocações** para símbolos externos.
- **Ligador**: junta objetos e bibliotecas, atribui endereços finais e **resolve referências** entre arquivos.
- **Carregador**: o SO mapeia segmentos (`.text`, `.data`, pilha) na memória e inicia no ponto de entrada.
- **Ligação estática** copia a biblioteca no executável; **dinâmica** resolve em tempo de carga/execução.

Cálculo de desvios: $\text{offset} = \text{endereço do alvo} - \text{endereço da instrução}$ (em bytes).

## Exemplo resolvido
Programa "soma de vetor" (5 elementos; ver [[Exemplos de programas em RISC-V]]) montado com `.text` começando em 0:

| Endereço | Instrução (expandida) | Código |
|---|---|---|
| 0x00 | `auipc t0, hi(vetor)` | depende da posição de `vetor` |
| 0x04 | `addi t0, t0, lo(vetor)` | idem |
| 0x08 | `addi t1, zero, 5` | `0x00500313` |
| 0x0C | `addi t2, zero, 0` | `0x00000393` |
| 0x10 `loop:` | `beq t1, zero, fim` | `0x00030C63` (offset +24) |
| 0x14 | `lw t3, 0(t0)` | `0x0002AE03` |
| 0x18 | `add t2, t2, t3` | `0x01C383B3` |
| 0x1C | `addi t0, t0, 4` | `0x00428293` |
| 0x20 | `addi t1, t1, -1` | `0xFFF30313` |
| 0x24 | `j loop` = `jal x0, -20` | `0xFEDFF06F` |
| 0x28 `fim:` | — | |

Verificação dos offsets: `beq` em `0x10`, alvo `fim`=`0x28` → $0x28-0x10 = 24$ ✓. `jal` em `0x24`, alvo `loop`=`0x10` → $0x10-0x24 = -20$ ✓.
Tamanho do código: 10 instruções $\times$ 4 B $=40$ B.

## Erros comuns
> [!warning] Cuidado
> - Achar que o montador gera o endereço final: quem decide é o **ligador**.
> - Confundir erro de **montagem** (sintaxe) com erro de **ligação** (símbolo indefinido: *undefined reference*).
> - Esquecer que `la` e `call` precisam de **relocação**.

## Dicas de prova
> [!question] Como cai
> Dizer a função de cada ferramenta e calcular o offset de um desvio a partir de endereços.

## Resumo
Compilador → montador → ligador → carregador; offsets de desvio são relativos ao PC da própria instrução.

↩ [[MOC 05 - Linguagem de Máquina e Assembly]] · Próximo: [[Exemplos de programas em RISC-V]]
