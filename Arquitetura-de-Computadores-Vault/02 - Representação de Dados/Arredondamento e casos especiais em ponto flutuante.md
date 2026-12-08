---
titulo: "Arredondamento e casos especiais em ponto flutuante"
aliases:
  - "NaN"
  - "Infinito"
  - "Denormais"
  - "Subnormais"
  - "Erro de arredondamento"
tags:
  - "arquiteturadecomputadores"
  - "representacao-de-dados"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Ponto flutuante IEEE 754]]"
  - "[[Conversão entre bases]]"
---

# Arredondamento e casos especiais em ponto flutuante

## Definição
Valores reservados e regras de arredondamento do [[Ponto flutuante IEEE 754]], que explicam resultados "estranhos" em cálculos reais.

## Como funciona

| Expoente $e$ | Fração $f$ | Significado |
|---|---|---|
| 0 | 0 | $\pm 0$ |
| 0 | $\ne 0$ | **Subnormal**: $(-1)^s\,0.f\times2^{-126}$ (float) |
| 1 … 254 | qualquer | Normal: $(-1)^s\,1.f\times 2^{e-127}$ |
| 255 | 0 | $\pm\infty$ |
| 255 | $\ne0$ | **NaN** (Not a Number) |

- **Arredondamento padrão**: para o mais próximo, empate para o par (*round to nearest even*).
- Operações indefinidas: $0/0$, $\infty-\infty$ → NaN; $1/0 \to +\infty$.
- `NaN != NaN` (comparação sempre falsa).
- Subnormais preenchem o vão entre 0 e o menor normal (*underflow gradual*), com perda de precisão.

> [!info] Bits extras
> O hardware usa bits de guarda, arredondamento e *sticky* para arredondar corretamente.

## Exemplo resolvido
**0,1 não é exato.** $0{,}1 = 0{,}0\overline{0011}_2 = 1{,}\overline{1001}_2\times2^{-4}$. Em float: `0x3DCCCCCD` $\approx 0{,}100000001490116$ (erro $\approx1{,}5\times10^{-9}$).
Em double: $0{,}1+0{,}2 = 0{,}30000000000000004 \ne 0{,}3$.

**Absorção:** em float há 24 bits de precisão: $2^{24}=16\,777\,216$; $2^{24}+1$ **não** é representável → arredonda para $16\,777\,216$. Então $16\,777\,216 + 1 = 16\,777\,216$.

**Exemplo de código (Python):**
```python
import math
print(0.1 + 0.2 == 0.3)               # False
print(math.isclose(0.1 + 0.2, 0.3))   # True
```

## Erros comuns
> [!warning] Cuidado
> - Comparar floats com `==`: use tolerância.
> - Somar números de ordens de grandeza muito diferentes (absorção).
> - A soma em ponto flutuante **não é associativa**: $(a+b)+c \ne a+(b+c)$ em geral.
> - Usar float para dinheiro: prefira inteiros (centavos) ou decimais.

## Dicas de prova
> [!question] Como cai
> "Qual é o resultado de $1/0$ em IEEE 754?" → $+\infty$ (e $0/0$ → NaN). "Por que $0{,}1$ não é exato?" → dízima periódica em binário.

## Resumo
$e=255$: infinito/NaN; $e=0$: zero/subnormal; arredondamento ao par; igualdade exata de floats é perigosa.

↩ [[MOC 02 - Representação de Dados]] · Próximo: [[ASCII e Unicode]]
