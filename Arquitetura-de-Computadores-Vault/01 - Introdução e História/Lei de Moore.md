---
titulo: "Lei de Moore"
aliases:
  - "Moore's Law"
tags:
  - "arquiteturadecomputadores"
  - "introducao"
  - "desempenho"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Fim da escala de Dennard]]"
  - "[[Gerações de computadores]]"
  - "[[Linha do tempo da computação]]"
---

# Lei de Moore

## Definição
Observação empírica de **Gordon Moore** (1965): o número de componentes por circuito integrado de custo mínimo dobrava a cada ano. Em **1975** ele revisou para uma dobra a cada **~2 anos**. Não é lei física: virou meta de indústria.

## Como funciona
Com $N_0$ transistores no instante inicial e período de dobra $T$:

$$N(t) = N_0 \cdot 2^{t/T}$$

Dado $N_1$ e $N_2$ medidos com intervalo $\Delta t$:

$$T = \frac{\Delta t}{\log_2(N_2/N_1)}$$

```mermaid
flowchart LR
    A[Litografia menor] --> B[Mais transistores por chip]
    B --> C[Custo por transistor cai]
    C --> D[Mais funcionalidades: cache, núcleos, SIMD]
    D --> A
```

> [!info] Estado atual
> O ritmo desacelerou (limites físicos e custo de fabricação), mas a densidade continua crescendo por novos nós de processo, empacotamento 3D e *chiplets*.

## Exemplo resolvido
**1) Previsão.** Intel 4004 (1971): $2\,300$ transistores. Com $T = 2$ anos, em 2021 ($t = 50$):

$$N = 2\,300 \cdot 2^{25} = 2\,300 \cdot 33\,554\,432 \approx 7{,}7\times 10^{10}$$

Ordem de grandeza compatível com os maiores chips atuais (dezenas de bilhões).

**2) Estimando $T$ real.** 4004 (1971): $2\,300$; 8086 (1978): $\approx 29\,000$.

$$\frac{29\,000}{2\,300} \approx 12{,}6;\quad \log_2(12{,}6) \approx 3{,}66;\quad T = \frac{7}{3{,}66} \approx 1{,}9 \text{ anos}$$

## Erros comuns
> [!warning] Cuidado
> - Dizer que a Lei de Moore trata de **velocidade**: ela trata de **densidade de transistores**.
> - Afirmar que "dobra a cada 18 meses": esse número é atribuído a David House (que falava de desempenho), não a Moore.
> - Confundir mais transistores com clock mais alto (ver [[Fim da escala de Dennard]]).

## Dicas de prova
> [!question] Como cai
> Questão típica: "em quantos anos a densidade multiplica por 64 se $T = 2$?" → $64 = 2^6$, logo $6\times 2 = 12$ anos.

## Resumo
$N(t) = N_0 2^{t/T}$, $T\approx 2$ anos. Crescimento exponencial da densidade; não garante velocidade.

↩ [[MOC 01 - Introdução e História]] · Próximo: [[Fim da escala de Dennard]]
