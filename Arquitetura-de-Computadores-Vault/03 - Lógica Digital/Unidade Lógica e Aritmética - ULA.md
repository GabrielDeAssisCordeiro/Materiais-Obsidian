---
titulo: "Unidade Lógica e Aritmética - ULA"
aliases:
  - "ULA"
  - "ALU"
  - "Unidade Lógica e Aritmética"
  - "Unidade Lógica e Aritmética (ULA)"
tags:
  - "arquiteturadecomputadores"
  - "logica-digital"
  - "processador"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Somador de n bits e carry-lookahead]]"
  - "[[Multiplexadores e decodificadores]]"
  - "[[Extensão de sinal e overflow]]"
  - "[[MOC 06 - Processador]]"
---

# Unidade Lógica e Aritmética - ULA

## Definição
Circuito **combinacional** que executa operações aritméticas e lógicas sobre dois operandos e produz um resultado e **flags** de estado. Seleciona a operação por um **código de controle** gerado pela unidade de controle.

## Como funciona
ULA de 1 bit: portas AND, OR, um somador completo e um MUX 4:1 que escolhe a operação. Para a **subtração**, uma entrada `Binvert` inverte $B$ e põe $C_{in}=1$. $n$ fatias em cascata formam a ULA de $n$ bits.

```mermaid
flowchart LR
    A --> AND
    B --> BINV["Binvert"] --> AND
    A --> OR
    BINV --> OR
    A --> ADD["Somador (Cin = Binvert)"]
    BINV --> ADD
    AND --> MUX["MUX\n(controle)"]
    OR --> MUX
    ADD --> MUX
    SLT["bit de sinal da soma (SLT)"] --> MUX
    MUX --> R[Resultado]
```

| Controle (3 bits) | Operação |
|---|---|
| 000 | AND |
| 001 | OR |
| 010 | ADD |
| 110 | SUB |
| 111 | SLT (menor que) |

**Flags:** $Z$ (zero: NOR de todos os bits do resultado), $N$ (MSB do resultado), $C$ (vai-um), $V$ (overflow). SLT com sinal: $\text{SLT} = N \oplus V$. Comparações para `beq`/`bne` usam $Z$ da subtração.

> [!info] RISC-V
> RISC-V não tem registrador de flags: `beq`, `blt` etc. comparam os registradores diretamente na ULA. Em x86 e ARM (condicional) as flags $Z,N,C,V$ existem.

## Exemplo resolvido
4 bits, $A=0110$ (6), $B=0011$ (3):

| Operação | Resultado |
|---|---|
| ADD | $1001$ (9) |
| SUB | $0110+1100+1=0011$ (3) |
| AND | $0010$ |
| OR | $0111$ |
| SLT | 0 ($6<3$ falso) |

**Flags** para $0111 + 0001$ ($7+1$, com sinal): resultado $1000$ → $Z=0$, $N=1$, $C=0$, $V=1$ (overflow, $c_{in}=1\ne c_{out}=0$).
Para $0101 - 0101$: resultado $0000$ → $Z=1$ (iguais).

## Erros comuns
> [!warning] Cuidado
> - Achar que a ULA guarda valores: é combinacional; o resultado vai para um registrador.
> - Esquecer o $+1$ da subtração ($\overline B + 1$).
> - Usar $N$ sozinho para SLT: o correto com sinal é $N\oplus V$.

## Dicas de prova
> [!question] Como cai
> Dados $A$, $B$ e o controle, calcular o resultado e as flags ($Z,N,C,V$).

## Resumo
ULA = AND/OR/somador (com inversão de $B$) + MUX; gera flags $Z,N,C,V$. É o núcleo aritmético do caminho de dados.

↩ [[MOC 03 - Lógica Digital]] · Próxima pasta: [[MOC 04 - Arquitetura do Conjunto de Instruções]]
