---
titulo: "Memória compartilhada e troca de mensagens"
aliases:
  - "Shared memory"
  - "Distributed memory"
  - "Message passing"
  - "Modelo alfa-beta"
tags:
  - "arquiteturadecomputadores"
  - "paralelismo"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Multicore, SMP e NUMA]]"
  - "[[Sincronização e operações atômicas]]"
  - "[[Lei de Amdahl]]"
  - "[[TBB e OpenMP]]"
---

# Memória compartilhada e troca de mensagens

## Definição
Dois modelos de comunicação em sistemas paralelos:
- **Memória compartilhada**: threads/processos acessam um **espaço de endereçamento comum** (variáveis globais); a comunicação é implícita por leituras/escritas; exige **sincronização** e depende de coerência.
- **Memória distribuída / troca de mensagens**: cada nó tem **memória privada**; a comunicação é **explícita** (`send`/`receive`). Modelo de clusters e supercomputadores (**MPI**).

## Como funciona
| | Memória compartilhada | Troca de mensagens |
|---|---|---|
| Programação | Threads, **OpenMP**, `pthreads` | **MPI**, sockets |
| Comunicação | Implícita (loads/stores) | Explícita (mensagens) |
| Hardware | Multicore, SMP/NUMA | Clusters, redes de baixa latência |
| Escalabilidade | Dezenas–centenas de núcleos | Milhares–milhões de núcleos |
| Riscos | *Data races*, falso compartilhamento, deadlock | Deadlock de mensagens, balanceamento, latência |

**Modelo de custo de mensagem (α–β):**

$$T(n) = \alpha + \frac{n}{\beta}$$

($\alpha$ = latência de início; $\beta$ = largura de banda; $n$ = bytes.) O comprimento de meio-desempenho $n_{1/2}=\alpha\beta$ separa mensagens dominadas pela latência das dominadas pela banda.

```mermaid
flowchart LR
    subgraph SM["Memória compartilhada"]
        T1[Thread 1] --> MEM[("Memória comum")]
        T2[Thread 2] --> MEM
    end
    subgraph MP["Troca de mensagens"]
        P1["Processo 1\n(memória própria)"] -- "send / recv" --> P2["Processo 2\n(memória própria)"]
    end
```

Exemplos (OpenMP e MPI):
```c
#pragma omp parallel for reduction(+:soma)    // memória compartilhada
for (int i = 0; i < n; i++) soma += a[i];

MPI_Send(buf, n, MPI_FLOAT, destino, tag, MPI_COMM_WORLD);   // mensagens
MPI_Recv(buf, n, MPI_FLOAT, origem,  tag, MPI_COMM_WORLD, &st);
```

## Exemplo resolvido
Rede com $\alpha = 1\ \mu s$ e $\beta = 10$ GB/s:
- Mensagem de $1$ KiB: $T = 1\ \mu s + 1\,024/10^{10}\ \text{s} = 1{,}10\ \mu s$ (latência domina).
- Mensagem de $1$ MiB: $T = 1\ \mu s + 104{,}9\ \mu s \approx 105{,}9\ \mu s$ (banda domina).
- $n_{1/2} = \alpha\beta = 10^{-6}\times10^{10} = 10\,000$ B $\approx10$ KB.

**Lição:** agrupar muitas mensagens pequenas em uma grande reduz o custo total ($1\,000$ mensagens de $1$ KiB: $1{,}1$ ms; uma de $1$ MiB: $0{,}106$ ms — ≈ $10\times$ menos).

## Erros comuns
> [!warning] Cuidado
> - Compartilhar dados sem sincronização (*data race*).
> - Enviar mensagens minúsculas em excesso.
> - Achar que memória compartilhada elimina custos de comunicação: os acessos remotos/coerência ainda custam.

## Dicas de prova
> [!question] Como cai
> Comparar os modelos; calcular o custo de uma mensagem com $\alpha$ e $\beta$.

## Resumo
Compartilhada: implícita, exige sincronização; mensagens: explícita, escalável; custo $T=\alpha+n/\beta$.

## Veja também

- [[TBB e OpenMP]]

↩ [[MOC 15 - Multiprocessadores e Paralelismo]] · Próximo: [[Consistência de memória]]
