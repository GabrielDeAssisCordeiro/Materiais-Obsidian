---
titulo: "Conceito de memória virtual"
aliases:
  - "Virtual memory"
  - "Endereço virtual"
  - "Endereço físico"
  - "MMU"
tags:
  - "arquiteturadecomputadores"
  - "memoria-virtual"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Hierarquia de memória]]"
  - "[[Paginação - Arquitetura de Computadores]]"
  - "[[Proteção e compartilhamento de memória]]"
  - "[[Memória Virtual]]"
---

# Conceito de memória virtual

## Definição
**Memória virtual** dá a cada processo a ilusão de um **espaço de endereçamento próprio, grande e contíguo**, independente da memória física instalada. O programa usa **endereços virtuais (VA)**; a **MMU** (*Memory Management Unit*) os traduz em **endereços físicos (PA)** a cada acesso, com ajuda do SO.

## Como funciona
Motivações:
1. **Isolamento e proteção** entre processos e entre usuário e kernel.
2. **Relocação**: o programa é compilado para endereços fixos, mas pode ficar em qualquer lugar da RAM.
3. **Espaço maior que a RAM**: partes menos usadas ficam em disco/SSD (*swap*).
4. **Compartilhamento** de código e bibliotecas entre processos.
5. **Alocação simples**: páginas físicas não precisam ser contíguas.

```mermaid
flowchart LR
    CPU -->|"endereço virtual"| MMU["MMU + TLB"] -->|"endereço físico"| MEM[("Memória física")]
    MMU -->|"página ausente"| OS["Sistema operacional\n(falta de página)"] --> DISCO[("Disco/SSD")]
```

**Analogia com cache** (a memória principal é uma "cache" do disco):

| Cache | Memória virtual |
|---|---|
| Bloco/linha (64 B) | Página (4 KiB+) |
| Falta (*miss*) | Falta de página (*page fault*) |
| Penalidade: ~100 ciclos | Penalidade: milhões de ciclos |
| Mapeamento direto/associativo | **Totalmente associativo** (via tabela) |
| Write-through/back | Sempre **write-back** |

A penalidade enorme explica as escolhas: páginas grandes, mapeamento totalmente associativo, substituição inteligente, gerenciamento por software.

## Exemplo resolvido
Espaço virtual de $32$ bits $=2^{32}$ B $=4$ GiB por processo, mesmo em um computador com $2$ GiB de RAM: dois processos podem usar o **mesmo VA** `0x00400000` e acessar **dados diferentes** (PAs diferentes). A memória física instalada só limita quantas páginas ficam residentes ao mesmo tempo.

Em 64 bits, o espaço virtual de $48$ bits ($2^{48}$ B $=256$ TiB) é muito maior que a RAM real; só as regiões usadas recebem páginas físicas.

## Erros comuns
> [!warning] Cuidado
> - Confundir memória virtual com **swap** (swap é só um dos mecanismos).
> - Achar que o endereço virtual é o endereço na RAM física.
> - Dizer que cada processo "tem" 4 GiB de RAM: tem 4 GiB de **espaço de endereços**.

## Dicas de prova
> [!question] Como cai
> Listar 3 benefícios da memória virtual e comparar com cache (bloco ↔ página, miss ↔ page fault).

## Resumo
VA → PA via MMU; garante isolamento, relocação e espaço maior que a RAM; page fault é muito mais caro que miss de cache.

## Veja também

- [[Memória Virtual]]

↩ [[MOC 12 - Memória Virtual]] · Próximo: [[Paginação - Arquitetura de Computadores]]
