---
titulo: "Tipos de faltas de cache"
aliases:
  - "3 Cs"
  - "Compulsória"
  - "Capacidade"
  - "Conflito"
  - "Cache miss types"
tags:
  - "arquiteturadecomputadores"
  - "cache"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Cache de mapeamento direto]]"
  - "[[Cache associativa por conjunto]]"
  - "[[Otimizações de cache]]"
---

# Tipos de faltas de cache

## Definição
Classificação das faltas pelo **motivo** (modelo dos "3 Cs"):
- **Compulsória** (*cold/compulsory*): primeiro acesso ao bloco; inevitável.
- **De capacidade**: a cache é pequena demais para o conjunto de trabalho; blocos úteis são expulsos mesmo com associatividade total.
- **De conflito**: blocos disputam o mesmo conjunto/linha, embora haja espaço em outras partes da cache.
- (Em multiprocessadores, um 4º C: **coerência** — faltas por invalidação; ver [[Coerência de cache]].)

## Como funciona
Como medir:
1. Compulsórias = número de **blocos distintos** acessados.
2. Capacidade = faltas da cache **totalmente associativa** com a mesma capacidade, menos as compulsórias.
3. Conflito = faltas da cache real menos as da totalmente associativa.

| Para reduzir | Técnica |
|---|---|
| Compulsórias | Blocos maiores, prefetch |
| Capacidade | Cache maior, melhor localidade (blocking) |
| Conflito | Mais associatividade, cache vítima |

```mermaid
flowchart TB
    M[Falta] --> C1["Compulsória: 1º acesso"]
    M --> C2["Capacidade: não cabe"]
    M --> C3["Conflito: mesmo conjunto"]
```

## Exemplo resolvido
Sequência de blocos $0,8,0,6,8$ em cache de $4$ blocos:

| Organização | Faltas |
|---|---|
| Direta | 5 |
| Totalmente associativa | 3 |

- Compulsórias $=3$ (blocos distintos: $0,8,6$).
- Capacidade $=3-3=0$.
- Conflito (direta) $=5-3=2$.
Em 2 vias: $4-3=1$ falta de conflito.

## Erros comuns
> [!warning] Cuidado
> - Chamar toda falta de "capacidade": mapeamento direto sofre muito com conflito.
> - Achar que aumentar o bloco sempre reduz faltas: pode aumentar conflito e penalidade.
> - Esquecer que compulsórias não desaparecem com cache maior.

## Dicas de prova
> [!question] Como cai
> Classificar as faltas de um traço; indicar a técnica adequada para cada tipo.

## Resumo
Compulsória (primeiro acesso), capacidade (não cabe), conflito (mesmo conjunto); cada um pede uma técnica diferente.

↩ [[MOC 11 - Memória Cache]] · Próximo: [[Políticas de substituição]]
