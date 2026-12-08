---
titulo: "Pilha e quadro de pilha"
aliases:
  - "Stack"
  - "Stack frame"
  - "Prólogo e epílogo"
  - "Mapa de memória do programa"
tags:
  - "arquiteturadecomputadores"
  - "assembly"
  - "riscv"
  - "memoria"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Chamadas de função em RISC-V]]"
  - "[[Recursão em assembly]]"
  - "[[MOC 12 - Memória Virtual]]"
  - "[[04 - Procedimentos, Stack e Calling Conventions]]"
---

# Pilha e quadro de pilha

## Definição
A **pilha** (*stack*) é uma região de memória usada como LIFO para endereços de retorno, registradores salvos e variáveis locais. O registrador `sp` aponta para o **topo** (menor endereço em uso). Em RISC-V (e na maioria das ISAs) a pilha **cresce para endereços menores**.

## Como funciona
**Mapa de memória típico:**

```mermaid
flowchart TB
    A["Endereços altos: pilha (cresce ↓)"] --> B["... espaço livre ..."] --> C["Heap (cresce ↑)"] --> D["Dados estáticos (.data/.bss)"] --> E["Código (.text)"]
```

**Quadro de pilha** (*frame*): região reservada por chamada.

| Posição relativa a `sp` | Conteúdo (exemplo) |
|---|---|
| `12(sp)` | `ra` salvo |
| `8(sp)` | `s0` salvo ou variável local |
| `4(sp)` | local |
| `0(sp)` | local / argumentos excedentes |

**Prólogo:** `addi sp, sp, -N` (abre $N$ bytes) e `sw` dos registradores a salvar.
**Epílogo:** `lw` dos registradores, `addi sp, sp, N`, `ret`.

O ABI exige `sp` alinhado a **16 bytes** — por isso quadros têm múltiplos de 16.

> [!tip] Empilhar × desempilhar
> Empilhar: `addi sp, sp, -4; sw t0, 0(sp)`. Desempilhar: `lw t0, 0(sp); addi sp, sp, 4`.

## Exemplo resolvido
Função não-folha que usa `ra` e `s0`, com `sp = 0x7FFFFFF0` na entrada:

```
f:
    addi sp, sp, -16     # sp = 0x7FFFFFE0
    sw   ra, 12(sp)      # grava em 0x7FFFFFEC
    sw   s0,  8(sp)      # grava em 0x7FFFFFE8
    ...
    lw   s0,  8(sp)
    lw   ra, 12(sp)
    addi sp, sp, 16      # sp volta a 0x7FFFFFF0
    ret
```
Verificação de endereços: $0\text{x7FFFFFF0}-16 = 0\text{x7FFFFFE0}$; $+12 = 0\text{x7FFFFFEC}$; $+8 = 0\text{x7FFFFFE8}$ ✓.

Profundidade de chamada: com quadros de 16 B e pilha de 8 MiB (valor comum em Linux): $8\times2^{20}/16 = 524\,288$ níveis de recursão no máximo.

## Erros comuns
> [!warning] Cuidado
> - Epílogo que não desfaz **exatamente** o prólogo (`sp` desbalanceado → retorno para lugar errado).
> - Ler variável local depois de fechar o quadro.
> - Estourar a pilha (recursão sem caso-base): *stack overflow*.
> - Usar offsets positivos de `sp` antes de abrir o quadro.

## Dicas de prova
> [!question] Como cai
> Desenhar o quadro de pilha de uma função e calcular endereços; dizer o valor de `sp` ao longo da execução.

## Resumo
Pilha cresce para baixo; prólogo abre e salva, epílogo restaura e fecha; `sp` alinhado a 16 B.

## Veja também

- [[04 - Procedimentos, Stack e Calling Conventions]]

↩ [[MOC 05 - Linguagem de Máquina e Assembly]] · Próximo: [[Recursão em assembly]]
