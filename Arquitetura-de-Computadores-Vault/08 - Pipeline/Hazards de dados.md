---
titulo: "Hazards de dados"
aliases:
  - "Data hazard"
  - "RAW"
  - "WAR"
  - "WAW"
  - "Load-use"
  - "Dependência de dados"
  - "Escalonamento de instruções"
tags:
  - "arquiteturadecomputadores"
  - "pipeline"
  - "ilp"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Forwarding]]"
  - "[[Pipeline de 5 estágios RISC-V]]"
  - "[[Renomeação de registradores]]"
---

# Hazards de dados

## Definição
**Hazard de dados**: uma instrução precisa de um resultado que uma instrução anterior **ainda não escreveu**. Tipos de dependência (entre $i$ anterior e $j$ posterior):
- **RAW** (*read after write*, verdadeira): $j$ lê o que $i$ escreve.
- **WAR** (*write after read*, antidependência): $j$ escreve o que $i$ lê.
- **WAW** (*write after write*, de saída): ambas escrevem o mesmo registrador.

No pipeline em ordem de 5 estágios, só **RAW** causa hazards. WAR/WAW surgem com execução fora de ordem ([[MOC 09 - Paralelismo no Nível de Instrução]]).

## Como funciona
Sem forwarding, a leitura em ID só vê o valor após o WB (escrita na 1ª metade do ciclo).

```
add x1, x2, x3
sub x4, x1, x5     # RAW em x1
and x6, x1, x7
```

| Ciclo | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| `add` | IF | ID | EX | MEM | **WB** | | |
| `sub` | | IF | ID✗ | ID✗ | **ID** | EX | MEM |

`sub` espera até o ciclo 5 (leitura depois da escrita) → **2 stalls**. Com uma instrução independente entre elas: 1 stall; com duas: 0.

Soluções: **forwarding** ([[Forwarding]]), **stalls** e **escalonamento pelo compilador**.

**Load-use:** mesmo com forwarding, `lw` seguido imediatamente de uma instrução que usa o dado exige **1 stall**: o dado só existe no fim de MEM.

## Exemplo resolvido
**C:** `a = b + e; c = b + f;` (`b` em `s0`; `b[0]`, `b[1]`, `b[2]`, `b[3]`, `b[4]`):
```
lw  t1, 0(s0)
lw  t2, 4(s0)
add t3, t1, t2     # usa t2 recém-carregado → 1 stall
sw  t3, 12(s0)
lw  t4, 8(s0)
add t5, t1, t4     # usa t4 recém-carregado → 1 stall
sw  t5, 16(s0)
```
$7$ instruções + $2$ stalls $=9$ ciclos de emissão. **Reordenando** (subir o `lw t4`):
```
lw  t1, 0(s0)
lw  t2, 4(s0)
lw  t4, 8(s0)
add t3, t1, t2
sw  t3, 12(s0)
add t5, t1, t4
sw  t5, 16(s0)
```
$7$ instruções, **0 stalls** → $9/7 \approx 1{,}29\times$ mais rápido, mesmo resultado.

## Erros comuns
> [!warning] Cuidado
> - Dizer que forwarding elimina **todos** os stalls: o load-use ainda custa 1 ciclo.
> - Reordenar instruções violando dependências (RAW/WAR/WAW).
> - Confundir RAW (verdadeira) com WAR/WAW (de nome, eliminável por renomeação).

## Dicas de prova
> [!question] Como cai
> Identificar as dependências RAW em um trecho e contar stalls com e sem forwarding.

## Resumo
RAW é o hazard do pipeline em ordem; reduzem-no forwarding e escalonamento; load-use sempre custa 1 ciclo.

↩ [[MOC 08 - Pipeline]] · Próximo: [[Forwarding]]
