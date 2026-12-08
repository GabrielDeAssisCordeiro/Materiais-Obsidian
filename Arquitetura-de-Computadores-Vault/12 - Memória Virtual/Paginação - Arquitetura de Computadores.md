---
titulo: "Paginação - Arquitetura de Computadores"
aliases:
  - "Paging"
  - "Página"
  - "Quadro de página"
  - "VPN"
  - "PFN"
  - "Fragmentação interna"
tags:
  - "arquiteturadecomputadores"
  - "memoria-virtual"
  - "calculo"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Tabelas de páginas]]"
  - "[[TLB]]"
  - "[[Conceito de memória virtual]]"
  - "[[Paginação]]"
---

# Paginação - Arquitetura de Computadores

## Definição
Divide o espaço **virtual** em blocos de tamanho fixo — **páginas** — e a memória **física** em **quadros** (*frames*) do mesmo tamanho (comum: $4$ KiB). Cada página é mapeada a **qualquer** quadro.

## Como funciona
Endereço virtual $=$ **VPN** (número da página virtual) $|$ **offset**.

$$\text{offset} = \log_2(\text{tamanho da página}),\qquad \text{VPN} = \left\lfloor \frac{VA}{\text{tamanho da página}}\right\rfloor$$

A **tabela de páginas** mapeia $VPN \to PFN$ (número do quadro físico); o offset **não muda**:

$$PA = PFN \times \text{tamanho da página} + \text{offset}$$

```mermaid
flowchart LR
    VA["VA: VPN | offset"] --> TP["Tabela de páginas\nVPN → PFN"] --> PA["PA: PFN | offset"]
```

Não há fragmentação externa; há **fragmentação interna** (sobra na última página). Tamanhos maiores: menos entradas e melhor alcance de TLB, mas mais desperdício e mais transferência por falta ("huge pages": 2 MiB, 1 GiB).

## Exemplo resolvido
VA de $32$ bits, páginas de $4$ KiB:
- offset $=12$ bits; VPN $=20$ bits → $2^{20}=1\,048\,576$ páginas.
- Tabela **linear** com PTE de $4$ B: $2^{20}\times4 = 4$ MiB **por processo**.
- RAM de $1$ GiB: PA de $30$ bits → PFN de $18$ bits.

**Tradução:** VA `0x00403A7C`: VPN $=\text{0x00403A7C}\gg12 = \text{0x403}$; offset $=\text{0xA7C}$. Se a tabela diz $VPN\ \text{0x403}\to PFN\ \text{0x1F2}$:

$$PA = \text{0x1F2}\times\text{0x1000}+\text{0xA7C} = \text{0x1F2A7C}$$

**Fragmentação interna:** processo de $10\,001$ B com páginas de $4\,096$ B → $\lceil 10\,001/4\,096\rceil = 3$ páginas $=12\,288$ B; desperdício $=2\,287$ B. Em média, meia página por região alocada.

## Erros comuns
> [!warning] Cuidado
> - Traduzir o offset (ele passa inalterado).
> - Confundir **página** (virtual) com **quadro** (físico).
> - Esquecer que a tabela linear de 4 MiB por processo é grande demais → multinível.

## Dicas de prova
> [!question] Como cai
> Dado VA, tamanho de página e tabela, calcular VPN, offset e PA; calcular tamanho da tabela.

## Resumo
VA = VPN | offset; PA = PFN | offset; páginas e quadros de mesmo tamanho; sem fragmentação externa.

## Veja também

- [[Paginação]]

↩ [[MOC 12 - Memória Virtual]] · Próximo: [[Tabelas de páginas]]
