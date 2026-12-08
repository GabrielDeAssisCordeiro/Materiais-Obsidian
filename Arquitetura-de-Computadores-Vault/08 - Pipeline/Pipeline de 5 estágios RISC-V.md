---
titulo: "Pipeline de 5 estágios RISC-V"
aliases:
  - "Pipeline clássico"
  - "IF ID EX MEM WB"
  - "Registradores de pipeline"
  - "IF/ID"
  - "ID/EX"
  - "EX/MEM"
  - "MEM/WB"
tags:
  - "arquiteturadecomputadores"
  - "pipeline"
  - "riscv"
  - "processador"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Ciclo busca-decodificação-execução]]"
  - "[[Conceito de pipeline]]"
  - "[[Unidade de controle e sinais de controle]]"
---

# Pipeline de 5 estágios RISC-V

## Definição
Versão pipelined do [[Caminho de dados monociclo]] com cinco estágios separados por quatro **registradores de pipeline**: **IF/ID**, **ID/EX**, **EX/MEM**, **MEM/WB**.

## Como funciona
| Estágio | Operação | Registrador de saída |
|---|---|---|
| IF | Busca; PC ← PC+4 | IF/ID (instrução, PC) |
| ID | Decodifica; lê `rs1`,`rs2`; gera imediato; gera controle | ID/EX (A, B, imm, `rd`, controle) |
| EX | ULA; endereço; alvo e comparação do desvio | EX/MEM (resultado, B, `rd`, flags, controle) |
| MEM | `lw`/`sw` | MEM/WB (dado lido ou resultado, `rd`) |
| WB | Escreve `rd` | — |

- Os **sinais de controle** gerados em ID **acompanham** a instrução pelos registradores.
- O banco de registradores **escreve na 1ª metade** do ciclo e **lê na 2ª**, resolvendo o conflito entre WB e ID no mesmo ciclo.
- Memórias de instruções e de dados são separadas (ou caches L1 I/D) para evitar [[Hazards estruturais]].

```mermaid
flowchart LR
    IF --> R1[IF/ID] --> ID --> R2[ID/EX] --> EX --> R3[EX/MEM] --> MEM --> R4[MEM/WB] --> WB
    WB -.escrita rd.-> ID
```

## Exemplo resolvido
Quatro instruções sem dependências (`lw`, `add`, `sub`, `sw`):

| Ciclo | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| `lw` | IF | ID | EX | MEM | WB | | | |
| `add` | | IF | ID | EX | MEM | WB | | |
| `sub` | | | IF | ID | EX | MEM | WB | |
| `sw` | | | | IF | ID | EX | MEM | WB |

$n = 4$ instruções em $4+5-1 = 8$ ciclos. Com $100$ instruções: $104$ ciclos → $CPI = 104/100 = 1{,}04$. A partir do ciclo 5 o pipeline está **cheio** (cinco instruções em andamento).

## Erros comuns
> [!warning] Cuidado
> - Esquecer que os campos de controle e `rd` precisam percorrer o pipeline até o WB (senão a escrita vai para o registrador errado).
> - Achar que `sw` usa WB para escrever em registrador: apenas "passa" por ele.
> - Contar $5n$ ciclos em vez de $n+4$.

## Dicas de prova
> [!question] Como cai
> Desenhar o diagrama temporal de uma sequência e indicar o ciclo em que cada instrução termina.

## Resumo
5 estágios + 4 registradores de pipeline; controle viaja com a instrução; $n+4$ ciclos para $n$ instruções.

↩ [[MOC 08 - Pipeline]] · Próximo: [[Hazards estruturais]]
