---
titulo: "Forwarding"
aliases:
  - "Bypass"
  - "Adiantamento"
  - "Data forwarding"
  - "Detecção de hazard"
tags:
  - "arquiteturadecomputadores"
  - "pipeline"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Hazards de dados]]"
  - "[[Pipeline de 5 estágios RISC-V]]"
  - "[[Multiplexadores e decodificadores]]"
---

# Forwarding

## Definição
**Forwarding** (ou *bypass*) envia um resultado **diretamente** de um registrador de pipeline (EX/MEM ou MEM/WB) para a entrada da ULA de uma instrução posterior, sem esperar a escrita no banco de registradores.

## Como funciona
Dois caminhos de adiantamento para as entradas da ULA, escolhidos por multiplexadores (`ForwardA` para `rs1`, `ForwardB` para `rs2`):

```mermaid
flowchart LR
    EXMEM["EX/MEM.resultado"] -->|ForwardA=10| MUXA{{"MUX A"}}
    MEMWB["MEM/WB.resultado"] -->|ForwardA=01| MUXA
    IDEX["ID/EX.rs1 (do banco)"] -->|00| MUXA --> ULA
```

**Condições (para `rs1`; análogas para `rs2`):**
- **Hazard EX:** `EX/MEM.RegWrite` e `EX/MEM.rd ≠ x0` e `EX/MEM.rd = ID/EX.rs1` → `ForwardA = 10`.
- **Hazard MEM:** `MEM/WB.RegWrite` e `MEM/WB.rd ≠ x0` e **não** há hazard EX e `MEM/WB.rd = ID/EX.rs1` → `ForwardA = 01`.

O teste `rd ≠ x0` evita adiantar escritas em `x0` (sempre 0).

**Unidade de detecção de hazard (load-use):** se `ID/EX.MemRead` e `ID/EX.rd` = `IF/ID.rs1` ou `IF/ID.rs2` → **stall**: PC e IF/ID congelados e uma **bolha** (controle zerado) entra no ID/EX.

## Exemplo resolvido
```
add x1, x2, x3
sub x4, x1, x5
and x6, x1, x7
or  x8, x1, x9
```

| Ciclo | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| `add` | IF | ID | EX | MEM | WB | | | |
| `sub` | | IF | ID | EX | MEM | WB | | |
| `and` | | | IF | ID | EX | MEM | WB | |
| `or` | | | | IF | ID | EX | MEM | WB |

- `sub` (EX no ciclo 4) recebe `x1` de **EX/MEM** (resultado do `add` calculado no ciclo 3).
- `and` (EX no ciclo 5) recebe `x1` de **MEM/WB**.
- `or` lê `x1` normalmente em ID (ciclo 5: escrita na 1ª metade, leitura na 2ª).

**0 stalls** (sem forwarding seriam 2 para `sub`).

**Load-use:** `lw x1, 0(x2)` seguido de `add x3, x1, x4`: `lw` tem o dado ao fim de MEM (ciclo 4); `add` entraria em EX no ciclo 4 → atrasa para o ciclo 5 e recebe o dado de **MEM/WB**. Custo: **1 stall**.

## Erros comuns
> [!warning] Cuidado
> - Esquecer a prioridade: EX/MEM (resultado mais recente) vence MEM/WB.
> - Adiantar de `x0`.
> - Esquecer de adiantar também o dado de um `sw` (`rs2`) que vai para a memória.
> - Achar que forwarding resolve load-use.

## Dicas de prova
> [!question] Como cai
> Escrever as condições de forwarding e indicar de qual registrador de pipeline cada operando vem.

## Resumo
Forwarding evita a maioria dos stalls RAW usando EX/MEM e MEM/WB; load-use ainda exige 1 bolha.

↩ [[MOC 08 - Pipeline]] · Próximo: [[Hazards de controle]]
