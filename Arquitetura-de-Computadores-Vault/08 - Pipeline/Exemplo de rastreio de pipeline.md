---
titulo: "Exemplo de rastreio de pipeline"
aliases:
  - "Diagrama de pipeline"
  - "Rastreio ciclo a ciclo"
  - "Pipeline trace"
tags:
  - "arquiteturadecomputadores"
  - "pipeline"
  - "exemplo"
  - "calculo"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Forwarding]]"
  - "[[Hazards de controle]]"
  - "[[Hazards de dados]]"
  - "[[MOC 17 - Projetos Práticos - Arquitetura de Computadores]]"
---

# Exemplo de rastreio de pipeline

## Definição
Rastreio completo, ciclo a ciclo, de um trecho que combina **load-use**, **forwarding** e **desvio tomado** em um pipeline RISC-V de 5 estágios com forwarding, predição **não-tomado** e desvio resolvido em EX.

## Como funciona
Regras:
1. Forwarding EX/MEM→EX e MEM/WB→EX.
2. Load-use: 1 bolha.
3. Desvio resolvido em EX; se tomado, as 2 instruções seguintes são descartadas e o alvo é buscado no ciclo seguinte.

Código (`beq` será tomado):
```
lw  x1, 0(x2)
add x3, x1, x4      # load-use
sub x5, x3, x6      # forward de add
beq x5, x0, ALVO    # forward de sub; tomado
and x7, x8, x9      # caminho errado (descartado)
or  x10, x11, x12   # caminho errado (descartado)
ALVO: xor x13, x14, x15
```

## Exemplo resolvido

| Ciclo | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| `lw` | IF | ID | EX | MEM | WB | | | | |
| `add` | | IF | ID | **stall** | EX | MEM | WB | | |
| `sub` | | | IF | **stall** | ID | EX | MEM | WB | |
| `beq` | | | | | IF | ID | EX | MEM | WB |
| `and` | | | | | | IF | ID | ✗ | |
| `or` | | | | | | | IF | ✗ | |
| `xor` | | | | | | | | IF | ID |

- **Ciclo 4:** `add` fica em ID (bolha no EX), pois precisa de `x1` (dado do `lw` só sai da MEM). `sub` permanece em IF.
- **Ciclo 5:** `add` em EX recebe `x1` por forwarding de MEM/WB.
- **Ciclo 6:** `sub` em EX recebe `x3` de EX/MEM (resultado do `add` calculado no ciclo 5).
- **Ciclo 7:** `beq` em EX recebe `x5` de EX/MEM (resultado do `sub`); como é tomado, `and` e `or` são **descartados** (flush) e o PC recebe `ALVO`.
- **Ciclo 8:** `xor` é buscado.

**Contagem:** sem nenhuma penalidade, `xor` seria buscado no ciclo 5 (é a 5ª instrução). Aqui é buscado no ciclo 8: **3 ciclos perdidos** = 1 (load-use) + 2 (desvio tomado, resolvido em EX). `beq` termina (WB) no ciclo 9, um ciclo após o previsto (ciclo 8) por causa do load-use.

## Erros comuns
> [!warning] Cuidado
> - Esquecer que `sub` fica parada em **IF** (não avança) durante o stall.
> - Esquecer de descartar as instruções do caminho errado.
> - Aplicar forwarding de `lw` para a instrução seguinte sem inserir a bolha.

## Dicas de prova
> [!question] Como cai
> "Desenhe o diagrama do pipeline e conte os ciclos" — numere os ciclos e marque **stall**, **forward** e **flush**.

## Resumo
Rastreio = tabela ciclo × instrução; marque bolhas, caminhos de forwarding e descartes; some as penalidades.

↩ [[MOC 08 - Pipeline]] · Próxima pasta: [[MOC 09 - Paralelismo no Nível de Instrução]]
