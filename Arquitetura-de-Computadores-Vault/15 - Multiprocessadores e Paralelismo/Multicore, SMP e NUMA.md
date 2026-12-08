---
titulo: "Multicore, SMP e NUMA"
aliases:
  - "Multicore"
  - "SMP"
  - "NUMA"
  - "UMA"
  - "Chiplets"
  - "big.LITTLE"
  - "Núcleos heterogêneos"
tags:
  - "arquiteturadecomputadores"
  - "paralelismo"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Limites do ILP e regra de Pollack]]"
  - "[[Coerência de cache]]"
  - "[[Memória compartilhada e troca de mensagens]]"
---

# Multicore, SMP e NUMA

## Definição
- **Multicore**: vários núcleos de processamento no **mesmo chip** (popularizados em PCs a partir de ~2005 devido ao [[Fim da escala de Dennard|fim da escala de Dennard]]).
- **SMP** (*symmetric multiprocessing*): processadores idênticos com **acesso uniforme** (UMA) à memória compartilhada, sob um único SO.
- **NUMA** (*non-uniform memory access*): cada nó (soquete/chiplet) tem **memória local**; acessar a memória de outro nó é mais lento.

## Como funciona
Organização típica: núcleos com **L1/L2 privadas**, **L3 compartilhada**, interconexão (anel, malha, *crossbar*) e controladores de memória; a [[Coerência de cache|coerência]] mantém as caches consistentes.

```mermaid
flowchart LR
    subgraph N0["Nó 0 (soquete)"]
        C0["Núcleos + L3"] --- M0[(Memória local)]
    end
    subgraph N1["Nó 1 (soquete)"]
        C1["Núcleos + L3"] --- M1[(Memória local)]
    end
    C0 <-->|interconexão| C1
```

- **Chiplets**: vários dies pequenos em um pacote (melhor rendimento de fabricação), com NUMA interno.
- **Núcleos heterogêneos** (big.LITTLE, híbridos P/E): núcleos grandes para desempenho e pequenos para eficiência energética.
- **Escalonador do SO** deve considerar **afinidade** de threads a núcleos e **política de colocação de páginas** (*first-touch*, *interleave*).

## Exemplo resolvido
Servidor de 2 soquetes; latência local $80$ ns, remota $140$ ns. Se $25\%$ dos acessos à DRAM são remotos:

$$t_{médio} = 0{,}75\times80+0{,}25\times140 = 95\ \text{ns}$$

Se a aplicação conseguir $100\%$ de acessos locais (afinidade e *first-touch*): $80$ ns → **$16\%$ menos** latência média ($95\to80$).

**Efeito da área** (regra de Pollack): $4$ núcleos pequenos podem entregar mais vazão que $1$ núcleo grande de mesma área em cargas paralelas ([[Limites do ILP e regra de Pollack]]).

## Erros comuns
> [!warning] Cuidado
> - Supor que todos os núcleos acessam toda a memória com a mesma latência (NUMA).
> - Ignorar a afinidade: migração de threads entre nós perde dados da cache e da memória local.
> - Esperar speedup linear no número de núcleos ([[Lei de Amdahl]]).

## Dicas de prova
> [!question] Como cai
> Diferenciar UMA × NUMA; calcular a latência média com fração de acessos remotos.

## Resumo
Multicore = vários núcleos por chip; SMP/UMA = latência uniforme; NUMA = memória local rápida e remota lenta; afinidade importa.

↩ [[MOC 15 - Multiprocessadores e Paralelismo]] · Próximo: [[Memória compartilhada e troca de mensagens]]
