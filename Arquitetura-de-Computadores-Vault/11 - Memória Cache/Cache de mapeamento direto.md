---
titulo: "Cache de mapeamento direto"
aliases:
  - "Direct-mapped"
  - "Mapeamento direto"
  - "Cache direta"
tags:
  - "arquiteturadecomputadores"
  - "cache"
  - "calculo"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Conceitos básicos de cache]]"
  - "[[Cache associativa por conjunto]]"
  - "[[Tipos de faltas de cache]]"
---

# Cache de mapeamento direto

## Definição
Cada bloco da memória só pode ocupar **uma** linha da cache, determinada pelo **índice**:

$$\text{linha} = (\text{endereço do bloco}) \bmod (\text{número de linhas})$$

## Como funciona
Acesso: usa o **índice** para escolher a linha → compara a **tag** → se igual **e** válido, acerto.

```mermaid
flowchart LR
    A["Endereço: tag | índice | offset"] --> IDX["Índice seleciona a linha"] --> CMP{"V=1 e tag igual?"}
    CMP -- sim --> HIT["Acerto: offset escolhe o byte"]
    CMP -- não --> MISS["Falta: busca bloco e substitui a linha"]
```

Vantagens: hardware simples, um único comparador, acesso rápido. Desvantagem: **faltas por conflito** (blocos que mapeiam na mesma linha se expulsam mutuamente).

## Exemplo resolvido
Cache de $16$ KiB, bloco de $64$ B, endereço de $32$ bits:
- Linhas: $16\,384/64 = 256$ → índice $=8$ bits; offset $=6$ bits; tag $=32-14=18$ bits.

**Endereço `0x1234ABCD`:**
- offset $=\text{0xABCD} \,\&\, 63 = 13$ (`0xD`);
- índice $=(\text{0x1234ABCD}\gg6)\,\&\,255 = 175$ (`0xAF`);
- tag $=\text{0x1234ABCD}\gg14 = \text{0x48D2}$.

**Armazenamento total:** por linha: $64\times8=512$ bits de dados $+18$ de tag $+1$ de validade $=531$ bits.
$256\times531 = 135\,936$ bits $=16{,}59$ KiB → **overhead $3{,}7\%$** ($531/512 = 1{,}037$).

**Conflito:** blocos de endereço `0x0000` e `0x4000` ($16$ KiB de distância) têm o **mesmo índice** (0) e tags diferentes → alternar entre eles gera faltas a cada acesso, mesmo com o resto da cache vazia.

## Erros comuns
> [!warning] Cuidado
> - Contar o offset como parte do índice.
> - Esquecer o bit de validade no cálculo de armazenamento.
> - Achar que a cache direta tem poucas faltas só por ser simples: sofre muito com conflitos (acessos com passo potência de 2).

## Dicas de prova
> [!question] Como cai
> Calcular tag/índice/offset e o total de bits da cache; simular uma sequência e contar faltas ([[Exemplo de simulação de cache]]).

## Resumo
Uma linha por bloco: $\text{índice}=\text{bloco}\bmod N$; simples e rápida; sensível a conflitos.

↩ [[MOC 11 - Memória Cache]] · Próximo: [[Cache totalmente associativa]]
