---
titulo: "Segmentação - Arquitetura de Computadores"
aliases:
  - "Segmentation"
  - "Segmento"
  - "Base e limite"
  - "Fragmentação externa"
tags:
  - "arquiteturadecomputadores"
  - "memoria-virtual"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Paginação - Arquitetura de Computadores]]"
  - "[[Proteção e compartilhamento de memória]]"
  - "[[Arquitetura x86]]"
  - "[[Segmentação]]"
---

# Segmentação - Arquitetura de Computadores

## Definição
Divide o espaço de endereços em **segmentos de tamanho variável** que refletem a estrutura lógica do programa (código, dados, pilha, heap). Um endereço lógico é o par **(segmento, deslocamento)**.

## Como funciona
A **tabela de segmentos** guarda, para cada segmento, **base** e **limite**:

$$PA = \text{base}[s] + d \quad\text{se } d < \text{limite}[s],\ \text{senão exceção}$$

Vantagens: proteção e compartilhamento por segmento (lógicos). Desvantagem: **fragmentação externa** (buracos de tamanhos variados), alocação complexa.

**Segmentação paginada:** cada segmento é paginado (usada no x86 legado de 32 bits). Em **x86-64** e **RISC-V**, usa-se o modelo **plano** (*flat*): a segmentação é praticamente desativada (restam FS/GS para dados por thread), e a proteção vem da **paginação**.

| | Paginação | Segmentação |
|---|---|---|
| Tamanho da unidade | Fixo | Variável |
| Visível ao programador | Não | Sim |
| Fragmentação | Interna | Externa |
| Compartilhamento/proteção | Por página | Por segmento lógico |

```mermaid
flowchart LR
    L["(segmento, deslocamento)"] --> T["Tabela de segmentos\n(base, limite)"] --> C{"desl. < limite?"}
    C -- sim --> PA["PA = base + desl."]
    C -- não --> X["Exceção"]
```

## Exemplo resolvido
Tabela: seg 0 → base `0x1000`, limite `0x400`; seg 1 → base `0x5000`, limite `0x200`.
- $(1,\ \text{0x1F0})$: $0x1F0 < 0x200$ ✓ → $PA = 0x5000+0x1F0 = \text{0x51F0}$.
- $(1,\ \text{0x250})$: $0x250 \ge 0x200$ ✗ → **falta de segmentação** (acesso fora do limite).
- $(0,\ \text{0x3FF})$ → $\text{0x13FF}$ ✓.

## Erros comuns
> [!warning] Cuidado
> - Confundir "falta de segmentação" (violação de limite) com *segmentation fault* do Unix (acesso inválido em geral, hoje detectado pela paginação).
> - Esquecer de checar o **limite**.
> - Achar que x86-64 usa segmentação como mecanismo principal.

## Dicas de prova
> [!question] Como cai
> Traduzir (seg, desl.) usando uma tabela base/limite e indicar acessos inválidos.

## Resumo
Segmentos de tamanho variável com base+limite; fragmentação externa; hoje a paginação domina e a segmentação é residual.

## Veja também

- [[Segmentação]]

↩ [[MOC 12 - Memória Virtual]] · Próximo: [[Proteção e compartilhamento de memória]]
