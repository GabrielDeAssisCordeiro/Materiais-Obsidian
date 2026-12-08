---
titulo: "Aceleradores e arquiteturas de domínio específico"
aliases:
  - "DSA"
  - "Domain-Specific Architecture"
  - "ASIC"
  - "FPGA"
  - "DSP"
  - "Computação heterogênea"
  - "Energia por operação"
tags:
  - "arquiteturadecomputadores"
  - "arquiteturas-modernas"
tipo: "conceito"
nivel: "avancado"
criado: "2026-11-22"
relacionados:
  - "[[Fim da escala de Dennard]]"
  - "[[Lei de Amdahl]]"
  - "[[TPU e NPUs]]"
---

# Aceleradores e arquiteturas de domínio específico

## Definição
Com o fim da escala de Dennard e o desaceleramento da Lei de Moore, o desempenho por watt passou a vir da **especialização**. Uma **DSA** (*domain-specific architecture*) é hardware projetado para um **domínio** (gráficos, IA, vídeo, criptografia, redes). Computação **heterogênea** combina CPU com vários aceleradores.

## Como funciona
Opções, da mais flexível à mais eficiente:

| Tipo | Flexibilidade | Eficiência |
|---|---|---|
| CPU | Máxima | Baixa |
| GPU | Alta (programável, paralela) | Média-alta |
| DSP / ISP | Média (domínio de sinais) | Alta |
| **FPGA** (lógica reconfigurável) | Média (reconfigurável) | Alta |
| **ASIC** (função fixa) | Nenhuma | Máxima |

Por que especializar economiza energia: a maior parte da energia de uma CPU vai para **controle e movimentação de dados**, não para a operação aritmética. Energias aproximadas (processo de 45 nm, ordem de grandeza):

| Operação | Energia |
|---|---|
| Soma de inteiros de 32 bits | ~0,1 pJ |
| Multiplicação FP de 32 bits | ~3,7 pJ |
| Leitura de 32 bits em SRAM de 8 KiB | ~5 pJ |
| Leitura de 32 bits na **DRAM** | ~640 pJ |

Princípios das DSAs: **memórias locais** (scratchpads) no lugar de caches; **paralelismo** dedicado ao domínio; **tipos de dado reduzidos** (INT8, BF16); **linguagens/compiladores** específicos (DSLs).

```mermaid
flowchart LR
    APP["Aplicação"] --> CPU["CPU (controle)"]
    CPU --> GPU["GPU"] & NPU["NPU"] & ISP["ISP"] & ENC["Codec de vídeo"] & CRY["Cripto"]
```

## Exemplo resolvido
**Energia do dado × do cálculo:** ler um operando da DRAM ($640$ pJ) custa $640/3{,}7\approx173\times$ uma multiplicação FP32 e $6\,400\times$ uma soma inteira. Por isso aceleradores maximizam o **reuso de dados** em memórias locais: se cada operando lido da DRAM for reutilizado $100$ vezes, o custo de memória por operação cai de $640$ pJ para $6{,}4$ pJ.

**Amdahl:** acelerar $70\%$ do tempo por $20\times$: $S=1/(0{,}3+0{,}7/20)=1/0{,}335\approx2{,}99$ — o restante ($30\%$) limita o ganho; um acelerador só compensa se cobre **grande fração** do tempo.

## Erros comuns
> [!warning] Cuidado
> - Esperar ganho do acelerador sem contar o custo de **mover os dados** até ele.
> - Escolher ASIC para algoritmos que mudam rápido (FPGA/GPU são mais seguros).
> - Esquecer o custo de software (drivers, compiladores, ecossistema).

## Dicas de prova
> [!question] Como cai
> Justificar por que a especialização aumenta a eficiência energética; ordenar CPU/GPU/FPGA/ASIC por flexibilidade × eficiência.

## Resumo
Especialização ataca o custo de dados e controle; reuso em memória local, paralelismo e precisão reduzida; Amdahl limita o ganho.

↩ [[MOC 16 - Arquiteturas Modernas]] · Próximo: [[TPU e NPUs]]
