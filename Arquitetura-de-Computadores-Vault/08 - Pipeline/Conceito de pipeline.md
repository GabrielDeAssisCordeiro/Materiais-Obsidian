---
titulo: "Conceito de pipeline"
aliases:
  - "Pipelining"
  - "Linha de montagem"
  - "Speedup do pipeline"
tags:
  - "arquiteturadecomputadores"
  - "pipeline"
  - "desempenho"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Caminho de dados monociclo]]"
  - "[[Processador multiciclo]]"
  - "[[Equação de desempenho da CPU]]"
---

# Conceito de pipeline

## Definição
**Pipeline** é a técnica de dividir a execução de uma instrução em **estágios** e executar **estágios de instruções diferentes simultaneamente**, como em uma linha de montagem. Não reduz a latência de uma instrução; aumenta a **vazão** (instruções concluídas por segundo).

## Como funciona
Analogia da lavanderia: 4 etapas de $30$ min (lavar, secar, dobrar, guardar) para 4 cargas.
- Sem pipeline: $4\times2\text{ h}=8$ h.
- Com pipeline: $(4+4-1)\times30\text{ min}=3{,}5$ h → speedup $2{,}29$.

Para $k$ estágios, $n$ instruções, ciclo $t$:

$$T_{pipe} = (k + n - 1)\,t, \qquad S = \frac{n\,k\,t}{(k+n-1)\,t} = \frac{n\,k}{k+n-1} \xrightarrow{n\to\infty} k$$

O clock é ditado pelo **estágio mais lento**; os estágios precisam ser balanceados. Entre estágios há **registradores de pipeline** que adicionam um pequeno atraso ($t_{reg}$).

```mermaid
gantt
    title 3 instruções em pipeline de 5 estágios
    dateFormat X
    axisFormat %s
    section I1
    IF :0, 1
    ID :1, 2
    EX :2, 3
    MEM :3, 4
    WB :4, 5
    section I2
    IF :1, 2
    ID :2, 3
    EX :3, 4
    MEM :4, 5
    WB :5, 6
    section I3
    IF :2, 3
    ID :3, 4
    EX :4, 5
    MEM :5, 6
    WB :6, 7
```

## Exemplo resolvido
**Speedup ideal:** $k = 5$, $n = 1\,000$: $S = \dfrac{5\,000}{1\,004} \approx 4{,}98$.

**Estágios desbalanceados** (IF 200, ID 100, EX 200, MEM 200, WB 100 ps): monociclo $=800$ ps; pipeline com clock $=200$ ps (maior estágio) → $S_{ideal} = 800/200 = 4$ (não 5). Com $t_{reg}=20$ ps: clock $220$ ps → $S = 800/220 \approx 3{,}64$.

**Latência de uma instrução:** $5\times200 = 1\,000$ ps (maior que os $800$ ps do monociclo!), mas a cada $200$ ps uma instrução termina.

## Erros comuns
> [!warning] Cuidado
> - Dizer que o pipeline reduz o tempo de **cada** instrução: reduz o tempo **total**.
> - Esperar speedup igual ao número de estágios: o balanceamento e os hazards o reduzem.
> - Esquecer o enchimento e o esvaziamento do pipeline em programas curtos.

## Dicas de prova
> [!question] Como cai
> "Quantos ciclos para $n$ instruções em um pipeline de $k$ estágios?" → $k+n-1$.

## Resumo
Pipeline = sobreposição de estágios; $S \to k$ no ideal; clock = estágio mais lento; aumenta vazão, não latência.

↩ [[MOC 08 - Pipeline]] · Próximo: [[Pipeline de 5 estágios RISC-V]]
