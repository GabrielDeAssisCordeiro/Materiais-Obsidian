---
titulo: "Desempenho paralelo e modelo Roofline"
aliases:
  - "Roofline"
  - "Eficiência paralela"
  - "Escalabilidade forte e fraca"
  - "Karp-Flatt"
  - "Intensidade aritmética"
tags:
  - "arquiteturadecomputadores"
  - "paralelismo"
  - "desempenho"
  - "calculo"
tipo: "conceito"
nivel: "avancado"
criado: "2026-11-22"
relacionados:
  - "[[Lei de Amdahl]]"
  - "[[SIMD e processamento vetorial]]"
  - "[[Evolução da DRAM e largura de banda]]"
---

# Desempenho paralelo e modelo Roofline

## Definição
Métricas para avaliar programas paralelos:
- **Speedup** $S(p)=T_1/T_p$; **eficiência** $E(p)=S(p)/p$.
- **Escalabilidade forte**: problema fixo, aumenta $p$ ([[Lei de Amdahl]]). **Fraca**: o problema cresce com $p$ (Gustafson).
- **Métrica de Karp–Flatt**: fração serial **experimental** $e = \dfrac{1/S - 1/p}{1 - 1/p}$.
- **Modelo Roofline**: desempenho atingível limitado pelo pico de computação ou pela banda de memória.

## Como funciona
**Intensidade aritmética** $AI$ = FLOPs por byte movido da memória.

$$P_{atingível} = \min\left(P_{pico},\ BW\times AI\right)$$

O **ponto de cruzamento** (*ridge*) é $AI^* = P_{pico}/BW$: abaixo dele o código é **limitado por memória**; acima, **limitado por computação**.

```mermaid
flowchart LR
    AI["Baixa AI (soma de vetores)"] --> MB["Limitado por memória: P = BW × AI"]
    AI2["Alta AI (multiplicação de matrizes em blocos)"] --> CB["Limitado por computação: P = P_pico"]
```

Causas de perda de eficiência: fração serial, **desequilíbrio de carga**, sincronização, comunicação, falso compartilhamento, contenção de memória.

## Exemplo resolvido
**Eficiência:** $T_1=100$ s; $p=8$, $T_8=16$ s → $S=6{,}25$; $E=6{,}25/8=78\%$.

**Karp–Flatt:** $S=6$ com $p=8$: $e=\dfrac{1/6-1/8}{1-1/8}=\dfrac{0{,}0417}{0{,}875}\approx0{,}048$ → $\approx4{,}8\%$ serial efetivo. Se $e$ **cresce** com $p$, há overhead de paralelização (não só fração serial).

**Roofline:** CPU com $P_{pico}=384$ GFLOP/s e $BW=51{,}2$ GB/s → $AI^*=384/51{,}2=7{,}5$ FLOP/B.

| Kernel | $AI$ (FLOP/B) | $P_{atingível}$ | Regime |
|---|---|---|---|
| Soma de vetores | $1/12\approx0{,}083$ | $51{,}2\times0{,}083\approx4{,}27$ GFLOP/s | memória |
| Multiplicação de matrizes em blocos | $\approx32$ | $\min(384,\,1\,638)=384$ GFLOP/s | computação |

Moral: antes de vetorizar ou paralelizar, calcule o $AI$; se estiver abaixo do *ridge*, **reduza o tráfego de memória** (blocking, reuso, compressão) — mais núcleos não adiantam.

## Erros comuns
> [!warning] Cuidado
> - Medir speedup contra a versão paralela com $p=1$ em vez da **melhor versão sequencial**.
> - Confundir escalabilidade forte e fraca.
> - Usar o pico de FLOPS como desempenho esperado sem checar a banda.
> - Ignorar desequilíbrio de carga: o mais lento define $T_p$.

## Dicas de prova
> [!question] Como cai
> Calcular $S$, $E$, Karp–Flatt; localizar um kernel no Roofline.

## Resumo
$E=S/p$; Karp–Flatt estima a fração serial real; Roofline: $P=\min(P_{pico},BW\cdot AI)$ — diagnostique memória × computação antes de otimizar.

↩ [[MOC 15 - Multiprocessadores e Paralelismo]] · Próxima pasta: [[MOC 16 - Arquiteturas Modernas]]
