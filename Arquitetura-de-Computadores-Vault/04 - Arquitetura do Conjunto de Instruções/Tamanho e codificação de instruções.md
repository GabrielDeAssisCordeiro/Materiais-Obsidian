---
titulo: "Tamanho e codificação de instruções"
aliases:
  - "Instruções de tamanho fixo"
  - "Instruções de tamanho variável"
  - "Opcode"
  - "Densidade de código"
tags:
  - "arquiteturadecomputadores"
  - "isa"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Formatos de instrução RISC-V]]"
  - "[[CISC vs RISC]]"
  - "[[Arquitetura x86]]"
---

# Tamanho e codificação de instruções

## Definição
Uma instrução é codificada em bits: **opcode** (qual operação), **operandos** (registradores, imediatos, endereços) e, às vezes, campos auxiliares (funct, condição). O projetista escolhe entre tamanho **fixo**, **variável** ou **misto**.

## Como funciona

| Estratégia | Vantagem | Desvantagem | Exemplo |
|---|---|---|---|
| Fixo | Decodificação simples; pipeline fácil | Menor densidade de código | RISC-V base (32), ARM A64 (32) |
| Variável | Código compacto; muitos modos | Decodificação difícil (achar limites) | x86 (1 a 15 bytes) |
| Misto | Equilíbrio | Complexidade moderada | RISC-V + extensão C (16/32), Thumb-2 |

Compromisso de bits: mais registradores → mais bits por operando. Com 32 registradores: 5 bits por campo; um formato de 3 operandos gasta 15 bits só em registradores.

```mermaid
flowchart LR
    I["Instrução (32 bits)"] --> OP[opcode]
    I --> RG[registradores]
    I --> IM[imediato/deslocamento]
```

## Exemplo resolvido
Programa de $1\,000$ instruções.
- RISC-V fixo: $1\,000\times4=4\,000$ B.
- Com extensão **C** (supondo $50\%$ das instruções comprimíveis em 2 B): $500\times2+500\times4 = 3\,000$ B → redução de $25\%$.
- x86 com tamanho médio $\approx3$ B: $3\,000$ B (densidade comparável, mas decodificação mais cara).

Número de registradores: com 16 registradores, 4 bits/campo; formato de 3 operandos usa 12 bits em vez de 15, sobrando mais bits para o imediato.

## Erros comuns
> [!warning] Cuidado
> - Concluir que código menor é sempre mais rápido: o decodificador variável pode limitar a taxa de busca.
> - Esquecer o alinhamento: instruções de 32 bits ficam em endereços múltiplos de 4 (ou 2 com a extensão C).

## Dicas de prova
> [!question] Como cai
> Calcular tamanho de código para um conjunto de instruções com tamanhos diferentes; discutir fixo × variável.

## Resumo
Fixo = simples e rápido de decodificar; variável = denso; misto tenta ambos.

↩ [[MOC 04 - Arquitetura do Conjunto de Instruções]] · Próximo: [[Formatos de instrução RISC-V]]
