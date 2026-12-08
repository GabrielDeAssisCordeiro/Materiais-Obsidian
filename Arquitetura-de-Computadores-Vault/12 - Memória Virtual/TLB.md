---
titulo: "TLB"
aliases:
  - "Translation Lookaside Buffer"
  - "TLB miss"
  - "ASID"
  - "VIPT"
  - "PIPT"
  - "Alcance da TLB"
  - "EAT"
tags:
  - "arquiteturadecomputadores"
  - "memoria-virtual"
  - "desempenho"
tipo: "conceito"
nivel: "avancado"
criado: "2026-11-22"
relacionados:
  - "[[Tabelas de páginas]]"
  - "[[Cache totalmente associativa]]"
  - "[[Cache associativa por conjunto]]"
  - "[[TLB - Translation Lookaside Buffer]]"
---

# TLB

## Definição
A **TLB** (*Translation Lookaside Buffer*) é uma **cache de traduções** $VPN \to PFN$ dentro da MMU. Evita o *page walk* na maioria dos acessos.

## Como funciona
- Pequena (dezenas a poucas centenas de entradas em L1; milhares em L2) e **totalmente associativa** ou muito associativa — ver [[Cache totalmente associativa]].
- Cada entrada: VPN (tag), PFN, permissões, bits V/D/A, **ASID** (identifica o processo → evita esvaziar a TLB na troca de contexto) e bit G (global).
- **Acerto**: tradução em ~1 ciclo, em paralelo com o acesso à cache. **Falta**: *page walk* (hardware ou software); se o PTE é inválido → [[Falta de página e substituição de páginas|falta de página]].
- **Alcance da TLB** $=\text{entradas}\times\text{tamanho da página}$.
- Alterações de mapeamento exigem invalidação (`sfence.vma` em RISC-V; *TLB shootdown* em multiprocessadores).

**Tempo efetivo de acesso (EAT)** com $n$ níveis de tabela, taxa de acerto da TLB $h$:

$$EAT = h\,(t_{TLB}+t_{mem}) + (1-h)\,(t_{TLB} + n\,t_{mem} + t_{mem})$$

**Cache × TLB:**
- **PIPT**: cache indexada e etiquetada com endereço físico (traduz antes).
- **VIPT**: índice com bits do VA (que são parte do **offset**, inalterados pela tradução) e tag física → cache e TLB em paralelo. Condição para evitar aliasing: $\text{índice}+\text{offset} \le \log_2(\text{página})$, isto é, $\dfrac{\text{tamanho da cache}}{\text{vias}} \le \text{tamanho da página}$.

```mermaid
flowchart LR
    VA --> TLB{"TLB: acerto?"}
    TLB -- sim --> PA["PFN | offset"] --> CACHE[Cache] --> D[Dado]
    TLB -- não --> WALK["Page walk (n acessos)"] --> TLB
```

## Exemplo resolvido
$t_{TLB}=1$ ns, $t_{mem}=100$ ns, tabela de 2 níveis ($n=2$):

| Taxa de acerto | EAT |
|---|---|
| $99\%$ | $0{,}99\times101+0{,}01\times301 = 103{,}0$ ns |
| $90\%$ | $0{,}90\times101+0{,}10\times301 = 121{,}0$ ns |
| Sem TLB | $3\times100 = 300$ ns |

**Alcance:** 64 entradas × 4 KiB $=256$ KiB; com páginas de 2 MiB: $64\times2\text{ MiB}=128$ MiB — por isso *huge pages* ajudam bancos de dados e IA.

**VIPT:** L1 de $32$ KiB, $8$ vias: $32\text{ KiB}/8 = 4$ KiB $\le$ página de $4$ KiB ✓ (sem aliasing).

## Erros comuns
> [!warning] Cuidado
> - Esquecer o termo $t_{TLB}$ também no caso de falta.
> - Esvaziar a TLB em toda troca de contexto quando há ASID.
> - Confundir **falta de TLB** (resolvida pelo walk) com **falta de página** (exige o SO e o disco).

## Dicas de prova
> [!question] Como cai
> Calcular EAT com TLB e o alcance da TLB; justificar associatividade total.

## Resumo
TLB = cache de traduções; EAT $\approx t_{mem}$ para $h$ alto; ASID evita flush; VIPT requer $\text{cache}/\text{vias}\le\text{página}$.

## Veja também

- [[TLB - Translation Lookaside Buffer]]

↩ [[MOC 12 - Memória Virtual]] · Próximo: [[Falta de página e substituição de páginas]]
