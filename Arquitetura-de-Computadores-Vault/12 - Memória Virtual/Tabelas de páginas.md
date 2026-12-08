---
titulo: "Tabelas de páginas"
aliases:
  - "Page table"
  - "PTE"
  - "Tabela multinível"
  - "Sv32"
  - "Sv39"
  - "satp"
  - "Page walk"
  - "Tabela invertida"
tags:
  - "arquiteturadecomputadores"
  - "memoria-virtual"
  - "riscv"
tipo: "conceito"
nivel: "avancado"
criado: "2026-11-22"
relacionados:
  - "[[Paginação - Arquitetura de Computadores]]"
  - "[[TLB]]"
  - "[[Exemplo de tradução de endereço completa]]"
---

# Tabelas de páginas

## Definição
Estrutura mantida pelo SO na memória que associa cada **VPN** a um **PTE** (*page table entry*) com o PFN e bits de controle.

## Como funciona
**Campos típicos de um PTE:** **V** (válido), **R/W/X** (permissões), **U** (acessível ao usuário), **A** (acessada), **D** (suja), **G** (global) + PFN.

**Tabelas multinível:** dividem a VPN em campos; cada nível indexa uma tabela de uma página. Só as sub-tabelas **usadas** existem → grande economia para espaços esparsos.

| Esquema | VA | Níveis | PTE | Divisão |
|---|---|---|---|---|
| RISC-V **Sv32** | 32 bits | 2 | 4 B | 10 + 10 + 12 |
| RISC-V **Sv39** | 39 bits | 3 | 8 B | 9 + 9 + 9 + 12 |
| RISC-V **Sv48** | 48 bits | 4 | 8 B | 4 × 9 + 12 |
| x86-64 | 48 bits (ou 57) | 4 (ou 5) | 8 B | 4 × 9 + 12 |

Cada tabela cabe em uma página: $4\,096/8 = 512 = 2^9$ entradas (8 B) ou $4\,096/4=1\,024=2^{10}$ (4 B). Um PTE **folha** tem pelo menos um dos bits R/W/X; um **ponteiro** para o próximo nível tem R=W=X=0. Folhas em níveis altos formam **superpáginas** (ex.: 4 MiB em Sv32; 2 MiB em Sv39).

O registrador **`satp`** guarda o modo e o PPN da tabela raiz; o **ASID** identifica o espaço de endereços.

**Page walk:** o hardware (ou software) percorre os níveis: com $n$ níveis, **$n$ acessos** à memória para traduzir + 1 para o dado. A **TLB** evita isso.

Alternativas: **tabela invertida/hash** (uma entrada por quadro físico; busca por hash — PowerPC, IA-64).

```mermaid
flowchart LR
    SATP["satp (raiz)"] --> L1["Tabela nível 1\n(1024 PTEs)"] --> L0["Tabela nível 0\n(1024 PTEs)"] --> FR["Quadro físico"]
```

## Exemplo resolvido
**Economia (Sv32):** processo que usa apenas $4$ MiB contíguos alinhados:
- Tabela linear: $4$ MiB.
- Multinível: 1 tabela raiz ($4$ KiB) + 1 tabela de nível 0 ($4$ KiB, cobre $1\,024\times4$ KiB $=4$ MiB) $=8$ KiB → **$512\times$ menor**.

**Cobertura:** uma tabela de nível 0 em Sv32 mapeia $2^{10}\times4\text{ KiB} = 4$ MiB; em Sv39, $512\times4\text{ KiB} = 2$ MiB.

**Custo do walk:** Sv32: $2$ acessos de tabela + $1$ de dado $=3$ acessos à memória; Sv48/x86-64: $4+1=5$ acessos → a TLB é indispensável.

## Erros comuns
> [!warning] Cuidado
> - Achar que a tabela multinível tem "mais memória": ela tem **menos** para espaços esparsos, ao custo de mais acessos no walk.
> - Confundir PTE ponteiro (R=W=X=0) com folha.
> - Esquecer que as próprias tabelas residem em memória física e consomem páginas.

## Dicas de prova
> [!question] Como cai
> Calcular bits de cada nível; tamanho de tabelas lineares × multinível; número de acessos por tradução.

## Resumo
PTE = PFN + bits (V,R,W,X,U,A,D); multinível economiza memória; walk custa $n$ acessos; `satp` aponta a raiz.

↩ [[MOC 12 - Memória Virtual]] · Próximo: [[TLB]]
