---
titulo: "Processadores superescalares"
aliases:
  - "Superescalar"
  - "Emissão múltipla"
  - "Issue width"
  - "Dual-issue"
tags:
  - "arquiteturadecomputadores"
  - "ilp"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[ILP e dependências]]"
  - "[[Execução fora de ordem]]"
  - "[[CPI e IPC]]"
---

# Processadores superescalares

## Definição
Processador que **busca, decodifica e emite várias instruções por ciclo** (largura de emissão $w$) usando várias unidades funcionais. O IPC máximo é $w$ (CPI mínimo $1/w$).

## Como funciona
- **Em ordem (*in-order*)**: emite no máximo $w$ instruções **consecutivas** independentes; para ao encontrar dependência. Simples e eficiente em energia.
- **Fora de ordem (*out-of-order*)**: escolhe instruções prontas fora da ordem ([[Execução fora de ordem]]).
- Requer: busca de $w$ instruções/ciclo, decodificadores múltiplos, banco de registradores com $2w$ leituras e $w$ escritas, múltiplas ALUs, portas de load/store e **forwarding** entre as unidades.

```mermaid
flowchart LR
    F["Busca (w instr.)"] --> D["Decodificação"] --> I["Emissão (w)"] --> U1["ALU 1"] & U2["ALU 2"] & U3["Load/Store"] & U4["Desvio"] --> C[Conclusão]
```

$$IPC_{real} = \frac{1}{CPI_{ideal} + \text{stalls}} \quad\text{com}\quad CPI_{ideal} = \frac{1}{w}$$

## Exemplo resolvido
**2-way em ordem:** 8 instruções independentes → 4 ciclos → $IPC = 2$. Se forem 8 `add` dependentes em cadeia → 8 ciclos → $IPC = 1$ (a largura não ajuda).

**4-way realista:** $CPI_{ideal} = 0{,}25$; perdas por desvios errados: $0{,}20\times0{,}05\times15 = 0{,}15$; faltas de cache: $0{,}10$.

$$CPI = 0{,}25+0{,}15+0{,}10 = 0{,}50 \Rightarrow IPC = 2{,}0$$

Metade do pico de 4. Dobrar a largura para 8 não dobra o IPC: as perdas permanecem.

## Erros comuns
> [!warning] Cuidado
> - Achar que $w$ = IPC real: IPC é limitado por dependências, desvios e memória.
> - Esquecer que o custo do hardware cresce **mais que linearmente** com $w$ (forwarding, ports).
> - Confundir superescalar (hardware descobre o paralelismo) com VLIW (compilador).

## Dicas de prova
> [!question] Como cai
> Calcular o IPC de um trecho em um 2-way em ordem; explicar por que IPC < largura.

## Resumo
Superescalar = $w$ instruções/ciclo; IPC real bem abaixo do pico; mais largura exige muito mais hardware.

↩ [[MOC 09 - Paralelismo no Nível de Instrução]] · Próximo: [[Execução fora de ordem]]
