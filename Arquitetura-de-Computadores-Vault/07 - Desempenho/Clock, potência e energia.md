---
titulo: "Clock, potência e energia"
aliases:
  - "Potência dinâmica"
  - "DVFS"
  - "TDP"
  - "Energia por tarefa"
  - "Eficiência energética"
tags:
  - "arquiteturadecomputadores"
  - "desempenho"
  - "calculo"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Fim da escala de Dennard]]"
  - "[[Equação de desempenho da CPU]]"
  - "[[MOC 16 - Arquiteturas Modernas]]"
---

# Clock, potência e energia

## Definição
- **Potência** (W): taxa de consumo de energia. **Energia** (J): $E = P\times T$.
- **Frequência de clock** $f$: ciclos por segundo; mais $f$ → mais trabalho por segundo, porém mais potência.
- **TDP** (*Thermal Design Power*): potência térmica para a qual o resfriamento é projetado.

## Como funciona
$$P_{total} = P_{din} + P_{est}, \qquad P_{din} = \alpha\,C\,V^2 f$$

$P_{est}$ (estática) vem de correntes de fuga: $P_{est} = V\cdot I_{fuga}$. Como a tensão mínima cresce com a frequência, $P \propto f^3$ aproximadamente ao escalar $V$ e $f$ juntos.

- **DVFS** (*dynamic voltage and frequency scaling*): ajusta $V$ e $f$ conforme a carga.
- **Clock gating / power gating**: desliga blocos ociosos.
- **Eficiência:** desempenho por watt ($\text{perf/W}$) e **energia por tarefa**.
- **big.LITTLE / núcleos heterogêneos:** núcleos eficientes para cargas leves, de alto desempenho para picos.

```mermaid
flowchart LR
    F["↑ f"] --> V["↑ V necessária"] --> P["P ∝ V²·f cresce rápido"] --> H[Calor / throttling]
```

## Exemplo resolvido
**Potência:** $60$ W a $3$ GHz e $1{,}2$ V. Passando para $2{,}4$ GHz e $1{,}0$ V:
$$P' = 60\cdot\left(\frac{1{,}0}{1{,}2}\right)^2\cdot\frac{2{,}4}{3} \approx 33{,}3\text{ W}$$

**Energia por tarefa** (tarefa limitada pela CPU, que levava $1$ s a $3$ GHz): a $2{,}4$ GHz leva $1{,}25$ s.
- Antes: $E = 60\times1 = 60$ J.
- Depois: $E = 33{,}3\times1{,}25 \approx 41{,}7$ J → **$\approx30\%$ menos** energia, com $25\%$ mais tempo.

**Clock não é tudo:** $4$ GHz com $CPI=2$ → $2$ bilhões inst./s; $3$ GHz com $CPI=1$ → $3$ bilhões inst./s.

**Bateria:** $3\,000$ mAh a $3{,}85$ V $= 11{,}55$ Wh; consumo de $5$ W → $11{,}55/5 = 2{,}31$ h.

## Erros comuns
> [!warning] Cuidado
> - Confundir potência (W) com energia (J ou Wh).
> - Assumir que frequência menor sempre economiza energia total: a potência estática continua enquanto o tempo aumenta (*race to idle* pode ser melhor).
> - Esquecer o termo $V^2$.

## Dicas de prova
> [!question] Como cai
> Calcular a nova potência ao mudar $V$ e $f$; comparar energia de duas configurações.

## Resumo
$P_{din}=\alpha CV^2f$; $E=P\cdot T$; reduzir $V$ é a alavanca mais forte; o limite de potência levou ao multicore e aos aceleradores.

↩ [[MOC 07 - Desempenho]] · Próxima pasta: [[MOC 08 - Pipeline]]
