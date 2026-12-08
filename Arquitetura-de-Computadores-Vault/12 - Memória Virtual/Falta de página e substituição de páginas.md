---
titulo: "Falta de página e substituição de páginas"
aliases:
  - "Page fault"
  - "Swap"
  - "Thrashing"
  - "Conjunto de trabalho"
  - "Clock"
  - "Belady"
  - "Segmentation fault"
tags:
  - "arquiteturadecomputadores"
  - "memoria-virtual"
  - "memoria"
tipo: "conceito"
nivel: "avancado"
criado: "2026-11-22"
relacionados:
  - "[[TLB]]"
  - "[[Políticas de substituição]]"
  - "[[Exceções e interrupções no processador]]"
  - "[[Page Faults]]"
  - "[[Algoritmos de Substituição de Páginas]]"
---

# Falta de página e substituição de páginas

## Definição
**Falta de página** (*page fault*): acesso a uma página **não residente** na memória física (PTE com V=0) ou com permissão inadequada. É uma **exceção** ([[Exceções e interrupções no processador]]) tratada pelo SO.

## Como funciona
Passos de uma falta (página válida mas em disco):
1. A MMU gera a exceção; o hardware salva o PC da instrução.
2. O SO verifica se o endereço pertence ao espaço do processo; se não: **segmentation fault**.
3. Encontra um **quadro livre**; se não há, escolhe uma **vítima** (política de substituição); se estiver **suja**, escreve-a no disco.
4. Lê a página do disco/SSD para o quadro (a CPU executa outro processo).
5. Atualiza o PTE (V=1, PFN) e a TLB.
6. **Reexecuta** a instrução que falhou.

**Algoritmos de substituição:** **FIFO**; **LRU** (aproximado com bit de referência A); **Clock / segunda chance** (varre as páginas circularmente, dando nova chance se A=1); **Ótimo (Belady)** (expulsa a que será usada mais tarde — inviável, serve de referência).

**Thrashing:** quando o conjunto de trabalho (*working set*) dos processos excede a RAM, o sistema passa quase todo o tempo paginando.

```mermaid
flowchart TB
    A["Acesso a página ausente"] --> E["Exceção: page fault"] --> Q{"Quadro livre?"}
    Q -- não --> V["Escolhe vítima (suja? grava no disco)"] --> L
    Q -- sim --> L["Lê página do disco"] --> P["Atualiza PTE/TLB"] --> R["Reexecuta instrução"]
```

## Exemplo resolvido
**Custo:** $t_{mem}=100$ ns, serviço da falta em HDD $=8$ ms $=8\,000\,000$ ns, probabilidade de falta $p=10^{-6}$:

$$EAT = (1-p)\cdot100 + p\cdot 8\,000\,000 \approx 100 + 8 = 108 \text{ ns}$$

($8\%$ mais lento com **uma** falta em um milhão de acessos.) Para limitar a degradação a $10\%$: $p\le10/8\times10^{6} = 1{,}25\times10^{-6}$. Com SSD (~$100\ \mu$s): a mesma $p$ adiciona só $0{,}1$ ns.

**Substituição** — sequência `7 0 1 2 0 3 0 4 2 3 0 3 2 1 2 0 1 7 0 1` com **3 quadros**:

| Algoritmo | Faltas |
|---|---|
| FIFO | 15 |
| LRU | 12 |
| Ótimo | 9 |

**Anomalia de Belady (FIFO):** sequência `1 2 3 4 1 2 5 1 2 3 4 5` → 3 quadros: **9 faltas**; 4 quadros: **10 faltas** (mais memória, mais faltas!). LRU não sofre dessa anomalia.

## Erros comuns
> [!warning] Cuidado
> - Confundir page fault (exceção tratada pelo SO) com erro fatal; só é fatal se o acesso for ilegal.
> - Achar que mais quadros sempre reduzem faltas com FIFO (Belady).
> - Esquecer de gravar a página **suja** antes de reutilizar o quadro.
> - Esquecer de reexecutar a instrução que falhou.

## Dicas de prova
> [!question] Como cai
> Contar faltas de FIFO/LRU/Ótimo para uma sequência e número de quadros; calcular EAT com taxa de faltas.

## Resumo
Page fault: SO traz a página, possivelmente expulsando outra; custo de milissegundos exige taxa muito baixa; LRU/Clock aproximam o ótimo; evitar thrashing.

## Veja também

- [[Page Faults]]
- [[Algoritmos de Substituição de Páginas]]

↩ [[MOC 12 - Memória Virtual]] · Próximo: [[Segmentação - Arquitetura de Computadores]]
