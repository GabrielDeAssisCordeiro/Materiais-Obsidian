---
titulo: "Desvios e laços em RISC-V"
aliases:
  - "beq"
  - "bne"
  - "blt"
  - "bge"
  - "if else"
  - "Desvios condicionais"
tags:
  - "arquiteturadecomputadores"
  - "assembly"
  - "riscv"
  - "processador"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Formatos de instrução RISC-V]]"
  - "[[Exemplos de programas em RISC-V]]"
  - "[[MOC 08 - Pipeline]]"
---

# Desvios e laços em RISC-V

## Definição
Instruções que alteram o fluxo de execução, mudando o **PC**. **Desvios condicionais** comparam dois registradores; **saltos incondicionais** (`jal`, `jalr`) sempre desviam.

## Como funciona

| Instrução | Condição |
|---|---|
| `beq rs1, rs2, label` | $rs1 = rs2$ |
| `bne` | $rs1 \ne rs2$ |
| `blt / bge` | $<$ / $\ge$ (com sinal) |
| `bltu / bgeu` | $<$ / $\ge$ (sem sinal) |
| `j label` (pseudo) | salto: `jal x0, label` |

Pseudoinstruções: `bgt a,b,L` ≡ `blt b,a,L`; `ble a,b,L` ≡ `bge b,a,L`; `beqz a,L` ≡ `beq a,x0,L`.

Alvo = $PC + \text{offset}$, onde offset é de 13 bits (múltiplo de 2): alcance $\pm4$ KiB.

**Padrões C → assembly**

*if-else:*
```
# if (i == j) f = g + h; else f = g - h;
    bne  s3, s4, Else
    add  s0, s1, s2
    j    Fim
Else:
    sub  s0, s1, s2
Fim:
```
*while:*
```
# while (n != 0) { ...; n--; }
Loop:
    beq  t1, zero, Fim
    ...
    addi t1, t1, -1
    j    Loop
Fim:
```

```mermaid
flowchart TB
    T{"i == j ?"} -- sim --> A["f = g + h"] --> F[Fim]
    T -- não --> B["f = g - h"] --> F
```

## Exemplo resolvido
**Soma de 1 a 10:**
```
    li   t0, 1         # i = 1
    li   t1, 10        # n = 10
    li   t2, 0         # soma = 0
Loop:
    bgt  t0, t1, Fim   # se i > n, sai
    add  t2, t2, t0    # soma += i
    addi t0, t0, 1     # i++
    j    Loop
Fim:                   # t2 = 55
```
Verificação: $\sum_{i=1}^{10} i = 55$ ✓. Cada iteração executa 4 instruções (`bgt`, `add`, `addi`, `j`); 10 iterações + teste final $=41$ instruções de laço (+3 de inicialização).

**Sem sinal × com sinal:** com `t0 = -1` e `t1 = 1`: `blt t0, t1, L` **salta** ($-1<1$); `bltu t0, t1, L` **não salta** ($4\,294\,967\,295 > 1$).

## Erros comuns
> [!warning] Cuidado
> - Condição invertida: para "if (x) corpo", normalmente desvia-se **para fora** quando a condição é **falsa**.
> - Esquecer o `j Fim` no final do ramo *then*.
> - Usar `blt` em comparações de ponteiros/inteiros sem sinal.
> - Laço infinito por esquecer de atualizar a variável de controle.

## Dicas de prova
> [!question] Como cai
> Traduzir `for`/`while`/`if` para RISC-V e contar instruções executadas (impacta o [[MOC 07 - Desempenho]]).

## Resumo
`beq/bne/blt/bge` (+ `u`) comparam registradores; `j` salta; `if` e laços usam rótulos e desvios invertidos.

↩ [[MOC 05 - Linguagem de Máquina e Assembly]] · Próximo: [[Chamadas de função em RISC-V]]
