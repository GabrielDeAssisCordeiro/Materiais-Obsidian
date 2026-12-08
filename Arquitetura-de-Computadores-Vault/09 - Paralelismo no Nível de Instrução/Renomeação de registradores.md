---
titulo: "Renomeação de registradores"
aliases:
  - "Register renaming"
  - "Registradores físicos"
  - "Free list"
  - "Tabela de mapeamento"
tags:
  - "arquiteturadecomputadores"
  - "ilp"
tipo: "conceito"
nivel: "avancado"
criado: "2026-11-22"
relacionados:
  - "[[ILP e dependências]]"
  - "[[Execução fora de ordem]]"
  - "[[Hazards de dados]]"
---

# Renomeação de registradores

## Definição
Técnica que mapeia os **registradores arquiteturais** (`x0`–`x31`, nomes da ISA) para um conjunto maior de **registradores físicos**, eliminando as dependências falsas **WAR** e **WAW**.

## Como funciona
- **Tabela de mapeamento (RAT)**: registrador arquitetural → registrador físico atual.
- **Lista livre**: registradores físicos disponíveis.
- Ao despachar uma instrução que **escreve** `rd`: aloca um físico novo, atualiza a RAT; as leituras usam o mapeamento vigente.
- Ao **efetivar** (commit) a escrita, o físico antigo de `rd` é devolvido à lista livre.
- Processadores atuais têm centenas de registradores físicos para 32 (RISC-V/ARM64) ou 16 (x86-64) arquiteturais.

```mermaid
flowchart LR
    I["add x1, x2, x3"] --> REN["Renomeação:\nx1 → p10"] --> RS[Estações de reserva]
    RAT[("RAT: x→p")] --> REN
    FL[("Lista livre")] --> REN
```

## Exemplo resolvido
Mapa inicial: $x_N \to p_N$ (ex.: $x1\to p1$). Lista livre começa em $p10$.

| Instrução original | Renomeada | RAT depois |
|---|---|---|
| `add x1, x2, x3` | `add p10, p2, p3` | $x1\to p10$ |
| `sub x4, x1, x5` | `sub p11, p10, p5` | $x4\to p11$ |
| `add x1, x6, x7` | `add p12, p6, p7` | $x1\to p12$ |

A 3ª instrução escreve `p12` (e não `p10`): **não há mais WAW** com a 1ª nem **WAR** com a 2ª (que lê `p10`). As três podem executar em paralelo se os operandos estiverem prontos; só a 2ª depende da 1ª (RAW verdadeiro via `p10`).

Quando a 3ª for efetivada, `p10` (antigo mapeamento de `x1`) volta à lista livre — após a 2ª já ter lido.

## Erros comuns
> [!warning] Cuidado
> - Liberar o físico antigo **antes** do commit: um recuo por especulação precisaria dele.
> - Achar que renomeação remove RAW: só remove dependências **de nome**.
> - Esquecer que o número de físicos limita o tamanho da janela de execução.

## Dicas de prova
> [!question] Como cai
> Renomear um trecho dado (tabela como acima) e indicar quais dependências desaparecem.

## Resumo
Renomear = mapear nomes arquiteturais a físicos; elimina WAR/WAW; mantém RAW.

↩ [[MOC 09 - Paralelismo no Nível de Instrução]] · Próximo: [[Execução especulativa]]
