---
titulo: "Mapas de Karnaugh"
aliases:
  - "K-map"
  - "Mapa de Karnaugh"
  - "Simplificação por mapas"
tags:
  - "arquiteturadecomputadores"
  - "logica-digital"
  - "calculo"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Álgebra booleana]]"
  - "[[Portas lógicas]]"
  - "[[Multiplexadores e decodificadores]]"
---

# Mapas de Karnaugh

## Definição
Representação gráfica da tabela-verdade em que células **adjacentes** (código de Gray) diferem em apenas uma variável, permitindo agrupar uns e eliminar variáveis visualmente.

## Como funciona
1. Desenhe o mapa com linhas/colunas em ordem Gray (00, 01, 11, 10).
2. Marque 1 nas células dos minitermos.
3. Agrupe 1s em retângulos de tamanho $2^k$ (1, 2, 4, 8…), os **maiores possíveis**; o mapa é "cilíndrico" (bordas se tocam).
4. Cada grupo vira um termo produto com as variáveis que **não mudam** no grupo.
5. Some os termos. *Don't cares* (X) podem ser usados como 0 ou 1 para aumentar grupos.

## Exemplo resolvido
$F(A,B,C) = \sum m(1,3,6,7)$

| $A\backslash BC$ | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 0 | 0 | **1** (m1) | **1** (m3) | 0 |
| 1 | 0 | 0 | **1** (m7) | **1** (m6) |

- Grupo $\{m1,m3\}$: $A=0$ e $C=1$ fixos, $B$ varia → $\overline A\,C$.
- Grupo $\{m6,m7\}$: $A=1$ e $B=1$ fixos, $C$ varia → $AB$.

$$F = \overline A C + AB$$

Verificação para $m3$ ($A=0,B=1,C=1$): $\overline A C=1$ ✓; $m5$ ($101$): $\overline AC=0$, $AB=0$ → 0 ✓.

Custo: 2 produtos de 2 literais + 1 OR (versus 4 minitermos de 3 literais).

## Erros comuns
> [!warning] Cuidado
> - Usar a ordem binária (00, 01, 10, 11) em vez de **Gray**.
> - Agrupar em quantidades que não são potência de 2.
> - Esquecer grupos "de borda" (ex.: m0 e m2 em 3 variáveis).
> - Usar *don't care* como 1 sem necessidade (não precisa cobri-los).

## Dicas de prova
> [!question] Como cai
> Mapas de 3 e 4 variáveis com *don't cares*; liste os implicantes primos essenciais.

## Resumo
Agrupar 1s adjacentes em blocos $2^k$ elimina $k$ variáveis; produz SOP mínima.

↩ [[MOC 03 - Lógica Digital]] · Próximo: [[Circuitos combinacionais e sequenciais]]
