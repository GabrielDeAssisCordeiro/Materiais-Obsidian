---
titulo: "Extensão de sinal e overflow"
aliases:
  - "Sign extension"
  - "Estouro"
tags:
  - "arquiteturadecomputadores"
  - "representacao-de-dados"
  - "calculo"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Complemento de dois]]"
  - "[[Aritmética binária]]"
  - "[[Unidade Lógica e Aritmética - ULA]]"
  - "[[Overflow aritmético]]"
---

# Extensão de sinal e overflow

## Definição
- **Extensão de sinal**: ampliar um número com sinal para mais bits mantendo o valor, replicando o bit de sinal.
- **Overflow (estouro)**: o resultado não cabe na faixa do formato.

## Como funciona
**Extensão:** de $n$ para $m>n$ bits, copie o MSB nos bits novos. (Para números **sem sinal**, preencha com zeros.)

**Detecção de overflow em complemento de dois:**
- Soma de dois positivos dando negativo, ou dois negativos dando positivo.
- Equivalente: $V = c_{n-1} \oplus c_{n}$ (vai-um **para** o MSB $\ne$ vai-um **do** MSB).
- Operandos de sinais diferentes **nunca** geram overflow na soma.

**Sem sinal:** o overflow é o vai-um final ($C=1$).

| Flag | Significado |
|---|---|
| Z | Resultado zero |
| N | Resultado negativo (MSB = 1) |
| C | Vai-um (overflow sem sinal) |
| V | Overflow com sinal |

## Exemplo resolvido
**Extensão:** 4 bits `1010` ($-6$) → 8 bits `1111 1010` = $-128+64+32+16+8+2 = -6$ ✓. `0101` ($+5$) → `0000 0101`.

**Overflow:** 8 bits, $0111\,1111 (+127) + 0000\,0001 (+1) = 1000\,0000$.
Vai-um para o MSB $=1$, vai-um do MSB $=0$ ⇒ $V=1$ (overflow). Resultado seria $-128$.

**Sem overflow:** $-3 + 5$ em 4 bits: $1101 + 0101 = 1\,0010$; $c_{in}=1, c_{out}=1 \Rightarrow V=0$; $C=1$ (ignorado em complemento de 2); resultado $+2$ ✓.

## Erros comuns
> [!warning] Cuidado
> - Usar extensão de zeros em número negativo: $1010\to 0000\,1010 = +10$ (errado).
> - Confundir **C** com **V**: C vale para sem sinal; V para com sinal.
> - Em RISC-V, `lb` estende sinal; `lbu` estende com zeros.

## Dicas de prova
> [!question] Como cai
> "A soma gerou overflow?" Teste: sinais dos operandos iguais e sinal do resultado diferente.

## Resumo
Extensão: replicar o bit de sinal. Overflow com sinal: $c_{in}\ne c_{out}$ no MSB. Sem sinal: vai-um final.

## Veja também

- [[Overflow aritmético]]

↩ [[MOC 02 - Representação de Dados]] · Próximo: [[Operações bit a bit e deslocamentos]]
