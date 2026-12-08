---
titulo: "Recursão em assembly"
aliases:
  - "Fatorial recursivo"
  - "Recursão em RISC-V"
  - "Caso base"
tags:
  - "arquiteturadecomputadores"
  - "assembly"
  - "riscv"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Pilha e quadro de pilha]]"
  - "[[Chamadas de função em RISC-V]]"
  - "[[Exemplos de programas em RISC-V]]"
---

# Recursão em assembly

## Definição
Função recursiva chama a si mesma. Em assembly, cada chamada precisa de **seu próprio quadro** na pilha para guardar `ra` e os valores que ainda serão usados após a volta.

## Como funciona
Esqueleto:
1. Abrir quadro; salvar `ra` e variáveis necessárias após a chamada.
2. Testar o **caso base** (retorna sem recursão).
3. Caso recursivo: preparar argumentos, `call`.
4. Combinar o resultado com os valores restaurados.
5. Fechar quadro e `ret`.

**C:** `int fat(int n){ return n < 2 ? 1 : n * fat(n-1); }`

```
fat:
    addi sp, sp, -16
    sw   ra, 12(sp)
    sw   a0, 8(sp)         # guarda n
    li   t0, 2
    blt  a0, t0, base      # n < 2 ?
    addi a0, a0, -1
    call fat               # a0 = fat(n-1)
    lw   t1, 8(sp)         # recupera n
    mul  a0, a0, t1        # n * fat(n-1)  (extensão M)
    j    epilogo
base:
    li   a0, 1
epilogo:
    lw   ra, 12(sp)
    addi sp, sp, 16
    ret
```

## Exemplo resolvido
**fat(3)** — pilha (cada quadro $=16$ B):

| Passo | Ação | Quadros na pilha | `a0` |
|---|---|---|---|
| 1 | chama fat(3) | [n=3] | 3 |
| 2 | chama fat(2) | [n=3][n=2] | 2 |
| 3 | chama fat(1) | [n=3][n=2][n=1] | 1 |
| 4 | caso base | desempilha n=1 | **1** |
| 5 | $1\times2$ | desempilha n=2 | **2** |
| 6 | $2\times3$ | desempilha n=3 | **6** |

Pico de pilha: $3\times16 = 48$ B. Resultados testados: fat(0)=1, fat(1)=1, fat(5)=120, fat(6)=720; `sp` retorna ao valor inicial em todos os casos.

Custo: fat($n$) usa $n$ quadros → memória $O(n)$; versão iterativa usa $O(1)$.

## Erros comuns
> [!warning] Cuidado
> - Sem caso base (ou com caso base inalcançável): estouro de pilha.
> - Usar `a0` após o `call` sem salvar `n`: `a0` foi sobrescrito pelo retorno.
> - Esquecer de restaurar `ra` antes de `ret`.
> - Overflow de 32 bits: fat(13) = 6 227 020 800 > $2^{31}$.

## Dicas de prova
> [!question] Como cai
> Rastrear a pilha de uma recursão (fatorial, Fibonacci) e dizer o número de quadros.

## Resumo
Cada chamada = um quadro com `ra` e dados vivos; caso base fecha a recursão; memória proporcional à profundidade.

↩ [[MOC 05 - Linguagem de Máquina e Assembly]] · Próximo: [[Pseudoinstruções e chamadas de sistema]]
