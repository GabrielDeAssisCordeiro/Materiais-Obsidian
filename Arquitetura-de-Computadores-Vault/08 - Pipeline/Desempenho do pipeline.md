---
titulo: "Desempenho do pipeline"
aliases:
  - "CPI do pipeline"
  - "Speedup real do pipeline"
  - "Pipeline profundo"
tags:
  - "arquiteturadecomputadores"
  - "pipeline"
  - "desempenho"
  - "calculo"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Equação de desempenho da CPU]]"
  - "[[CPI e IPC]]"
  - "[[Conceito de pipeline]]"
---

# Desempenho do pipeline

## Definição
No pipeline ideal $CPI = 1$. Na prática:

$$CPI_{pipe} = 1 + \text{stalls por instrução}, \qquad T_{inst} = CPI_{pipe}\times T_{clk}$$

$$\text{Speedup} \approx \frac{T_{sem\ pipeline}}{CPI_{pipe}\times T_{clk}} \approx \frac{\text{profundidade}}{1+\text{stalls/inst}} \ (\text{estágios balanceados})$$

## Como funciona
Fontes de stalls: [[Hazards estruturais]], [[Hazards de dados]] (load-use), [[Hazards de controle]] e faltas de cache. **Pipelines mais profundos** permitem clock maior, mas aumentam as penalidades (mais ciclos até resolver desvios e mais distância até forwarding) e o consumo; o ganho cresce menos que linearmente. O Pentium 4 (2000–2006) chegou a 20–31 estágios; processadores atuais usam cerca de 10–20.

## Exemplo resolvido
**Pipeline de 5 estágios** (clock $200$ ps; monociclo $800$ ps):
- $25\%$ são `lw`; $40\%$ deles seguidos de uso imediato → $0{,}25\times0{,}40 = 0{,}10$ stalls (load-use, 1 ciclo).
- $20\%$ desvios, preditor $90\%$, penalidade 2 → $0{,}20\times0{,}10\times2 = 0{,}04$.

$$CPI = 1 + 0{,}10 + 0{,}04 = 1{,}14 \Rightarrow T_{inst} = 1{,}14\times200 = 228 \text{ ps}$$

$$\text{Speedup sobre monociclo} = \frac{800}{228} \approx 3{,}51$$

Com $t_{reg}=20$ ps (clock $220$ ps): $T_{inst} = 1{,}14\times220 = 250{,}8$ ps → $3{,}19\times$.

**Pipeline mais profundo** (10 estágios; clock $100$ ps + $20$ ps de overhead $=120$ ps; load-use $2$ ciclos; penalidade de desvio $4$):

$$CPI = 1+0{,}10\times2+0{,}20\times0{,}10\times4 = 1{,}28,\quad T_{inst}=1{,}28\times120 = 153{,}6\text{ ps}$$

Comparado ao de 5 estágios ($250{,}8$ ps): $250{,}8/153{,}6 \approx 1{,}63\times$ — dobrar a profundidade deu $1{,}63\times$, não $2\times$.

## Erros comuns
> [!warning] Cuidado
> - Supor que mais estágios = proporcionalmente mais rápido.
> - Calcular speedup só com o número de estágios, esquecendo stalls e overhead dos registradores.
> - Esquecer que o clock é limitado pelo estágio mais lento.

## Dicas de prova
> [!question] Como cai
> Calcular $CPI$ com stalls de load-use e desvio, e o speedup frente ao monociclo.

## Resumo
$CPI_{pipe}=1+\text{stalls}$; speedup real < profundidade; pipelines profundos têm retorno decrescente.

↩ [[MOC 08 - Pipeline]] · Próximo: [[Exemplo de rastreio de pipeline]]
