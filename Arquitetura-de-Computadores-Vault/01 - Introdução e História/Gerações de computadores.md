---
titulo: "Gerações de computadores"
aliases:
  - "Gerações"
  - "Evolução tecnológica dos computadores"
tags:
  - "arquiteturadecomputadores"
  - "introducao"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Linha do tempo da computação]]"
  - "[[Lei de Moore]]"
  - "[[Fim da escala de Dennard]]"
---

# Gerações de computadores

## Definição
Classificação histórica dos computadores segundo a **tecnologia dominante de hardware**. As datas são aproximadas e variam conforme o autor.

## Como funciona

| Geração | Período | Tecnologia | Exemplos | Características |
|---|---|---|---|---|
| 1ª | ~1945–1955 | Válvulas a vácuo | ENIAC, UNIVAC I | Enormes, alto consumo, programação em linguagem de máquina |
| 2ª | ~1955–1965 | Transistores discretos | IBM 7090, PDP-1 | Menores, mais confiáveis, surgem FORTRAN e COBOL |
| 3ª | ~1965–1971 | Circuitos integrados (SSI/MSI) | IBM System/360 | Famílias compatíveis, sistemas operacionais multitarefa |
| 4ª | ~1971–hoje | VLSI e microprocessador | Intel 4004, 8086, PCs | CPU inteira em um chip; computador pessoal |
| Era atual | ~2005–hoje | Multicore, SoC, aceleradores | Smartphones, GPUs, TPUs | Paralelismo e eficiência energética acima de clock |

```mermaid
flowchart LR
    V[Válvulas] --> T[Transistores] --> CI[Circuitos integrados] --> MP[Microprocessador VLSI] --> MC[Multicore / SoC / Aceleradores]
```

> [!info] O fio condutor
> Cada salto reduziu tamanho, custo e consumo **por operação** e aumentou a densidade de componentes — ver [[Lei de Moore]].

## Exemplo resolvido
**Comparar ENIAC (1945) e uma CPU moderna.**
O ENIAC fazia cerca de $5\,000$ adições por segundo e usava cerca de $17\,500$ válvulas. Uma CPU de $3$ GHz com $\text{IPC}=1$ executa $3\times 10^{9}$ instruções/s.

$$\frac{3\times 10^{9}}{5\times 10^{3}} = 6\times 10^{5} = 600\,000\times$$

Com IPC maior e vários núcleos, o fator passa de milhões (comparação grosseira: adições do ENIAC × instruções modernas).

## Erros comuns
> [!warning] Cuidado
> - Tratar as datas como fronteiras rígidas: há sobreposição entre gerações.
> - Chamar de "5ª geração" qualquer coisa: o termo foi usado pelo projeto japonês de IA (anos 1980) e não é consenso para a era atual.

## Dicas de prova
> [!question] Como cai
> Relacione tecnologia ↔ geração: válvula = 1ª; transistor = 2ª; CI = 3ª; microprocessador/VLSI = 4ª.

## Resumo
Válvulas → transistores → CIs → microprocessador → multicore/SoC. Cada transição aumentou densidade e eficiência.

↩ [[MOC 01 - Introdução e História]] · Próximo: [[Linha do tempo da computação]]
