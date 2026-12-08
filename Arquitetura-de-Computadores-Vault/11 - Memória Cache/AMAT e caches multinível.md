---
titulo: "AMAT e caches multinível"
aliases:
  - "AMAT"
  - "Average Memory Access Time"
  - "Cache L1 L2 L3"
  - "Taxa de faltas local e global"
tags:
  - "arquiteturadecomputadores"
  - "cache"
  - "desempenho"
  - "calculo"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Conceitos básicos de cache]]"
  - "[[Equação de desempenho da CPU]]"
  - "[[CPI e IPC]]"
---

# AMAT e caches multinível

## Definição
**AMAT** (*Average Memory Access Time*): tempo médio de acesso à memória.

$$AMAT = t_{acerto} + m \times t_{pen}$$

Com dois níveis (L1 e L2), a penalidade de L1 é o tempo médio de acesso do nível seguinte:

$$AMAT = t_{L1} + m_{L1}\,(t_{L2} + m_{L2,local}\, t_{mem})$$

Taxa de faltas **global** de L2 $= m_{L1}\times m_{L2,local}$.

## Como funciona
Hierarquia típica: **L1** (pequena, privada, I e D separadas), **L2** (média, privada), **L3** (grande, compartilhada, a "LLC"). Cada nível reduz o tráfego ao seguinte. Política de inclusão: **inclusiva** (L2 contém L1), **exclusiva** (sem duplicar), **não inclusiva (NINE)**.

Efeito no CPI: $CPI = CPI_{base} + \text{(acessos/instrução)}\times m\times t_{pen}$.

```mermaid
flowchart LR
    CPU --> L1["L1 (1 ciclo)"] -- falta --> L2["L2 (~10 ciclos)"] -- falta --> L3["L3"] -- falta --> MEM["DRAM (~100+ ciclos)"]
```

## Exemplo resolvido
**1) Um nível:** $t_{acerto}=1$, $m=5\%$, $t_{pen}=100$: $AMAT = 1+0{,}05\times100 = 6$ ciclos.

**2) Dois níveis:** $t_{L1}=1$, $m_{L1}=5\%$, $t_{L2}=10$, $m_{L2,local}=20\%$, $t_{mem}=100$:

$$AMAT = 1 + 0{,}05\times(10 + 0{,}20\times100) = 1+0{,}05\times30 = 2{,}5 \text{ ciclos}$$

Taxa de faltas global de L2: $0{,}05\times0{,}20 = 1\%$.

**3) CPI:** $CPI_{base}=1$, $1{,}3$ acessos à memória/instrução (1 busca + $0{,}3$ dados).
- Sem L2: $CPI = 1 + 1{,}3\times0{,}05\times100 = 7{,}5$.
- Com L2: $CPI = 1 + 1{,}3\times0{,}05\times30 = 2{,}95$.

$$\text{Speedup} = \frac{7{,}5}{2{,}95} \approx 2{,}54$$

## Erros comuns
> [!warning] Cuidado
> - Confundir taxa de faltas **local** com **global**.
> - Usar a penalidade da DRAM como penalidade de L1 quando há L2.
> - Esquecer o termo $t_{acerto}$ no AMAT.
> - Esquecer que um acesso por instrução é a **busca** (1 acesso de instrução por instrução).

## Dicas de prova
> [!question] Como cai
> Calcular AMAT de 1 e 2 níveis e o CPI resultante.

## Resumo
$AMAT = t_{acerto}+m\cdot t_{pen}$; multinível aninha as penalidades; taxa global $=\prod$ das taxas locais.

↩ [[MOC 11 - Memória Cache]] · Próximo: [[Coerência de cache]]
