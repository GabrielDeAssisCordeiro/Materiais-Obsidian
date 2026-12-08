---
titulo: "Processador multiciclo"
aliases:
  - "Multiciclo"
  - "Multicycle"
  - "FSM de controle"
tags:
  - "arquiteturadecomputadores"
  - "processador"
  - "desempenho"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Caminho de dados monociclo]]"
  - "[[Máquinas de estados finitos]]"
  - "[[Microprogramação]]"
  - "[[MOC 08 - Pipeline]]"
---

# Processador multiciclo

## Definição
Cada instrução é dividida em **etapas** (uma por ciclo), e cada ciclo é curto. O controle deixa de ser combinacional e vira uma **máquina de estados** ([[Máquinas de estados finitos]]). Recursos (memória, ULA) podem ser **reutilizados** em ciclos diferentes.

## Como funciona
- Registradores intermediários guardam resultados entre ciclos: **IR**, **MDR**, **A**, **B**, **ALUOut**.
- Uma única memória e uma única ULA servem a várias etapas (busca de instrução, dados, PC+4, endereço, desvio).
- O clock é definido pela **etapa mais lenta**.

```mermaid
stateDiagram-v2
    [*] --> Busca
    Busca --> Decodifica: IR ← MEM[PC]; PC ← PC+4
    Decodifica --> Executa: lê A, B; calcula alvo
    Executa --> Fim_beq: beq (3 ciclos)
    Executa --> Memoria: lw / sw
    Executa --> Escrita: R-type / addi (4 ciclos)
    Memoria --> Escrita: lw (5 ciclos)
    Memoria --> Fim_sw: sw (4 ciclos)
    Escrita --> [*]
    Fim_beq --> [*]
    Fim_sw --> [*]
```

| Classe | Ciclos |
|---|---|
| R-type / `addi` | 4 (busca, decodifica, executa, escrita) |
| `lw` | 5 (+ memória) |
| `sw` | 4 (busca, decodifica, endereço, memória) |
| `beq` | 3 (busca, decodifica, executa) |

## Exemplo resolvido
Mesmas latências do [[Caminho de dados monociclo]] (maior etapa $=200$ ps → clock multiciclo $=200$ ps) e mistura $45\%$ R, $25\%$ `lw`, $10\%$ `sw`, $20\%$ `beq`:

$$CPI = 0{,}45\cdot4 + 0{,}25\cdot5 + 0{,}10\cdot4 + 0{,}20\cdot3 = 1{,}8+1{,}25+0{,}4+0{,}6 = 4{,}05$$

$$T_{inst} = 4{,}05 \times 200 = 810 \text{ ps} \quad (\text{monociclo: } 800\text{ ps})$$

Neste cenário, o multiciclo **não é mais rápido**: as etapas têm latências próximas e o ganho do monociclo-ideal (640 ps) não aparece. Vantagens reais: **menos hardware** (reuso), clock mais curto (maior frequência) e suporte a instruções de latência variável (ex.: `div` em dezenas de ciclos). O ganho de desempenho vem ao **sobrepor** etapas: pipeline com CPI $\approx 1$ e clock de 200 ps → $800/200 = 4\times$.

## Erros comuns
> [!warning] Cuidado
> - Assumir que "dividir em ciclos" sempre acelera: o clock é limitado pela etapa mais lenta.
> - Esquecer os registradores intermediários (sem eles, os dados se perdem entre ciclos).
> - Confundir **multiciclo** (uma instrução por vez) com **pipeline** (várias instruções simultâneas).

## Dicas de prova
> [!question] Como cai
> Calcular o CPI do multiciclo para uma mistura de instruções e comparar com o monociclo.

## Resumo
Multiciclo: controle FSM, ciclo curto, reuso de recursos; CPI > 1. O ganho de desempenho vem do [[MOC 08 - Pipeline]].

↩ [[MOC 06 - Processador]] · Próximo: [[Microprogramação]]
