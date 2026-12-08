---
titulo: "Desempenho de entrada e saída"
aliases:
  - "IOPS"
  - "Latência de E/S"
  - "Vazão de E/S"
  - "Amdahl e E/S"
  - "Profundidade de fila"
tags:
  - "arquiteturadecomputadores"
  - "entrada-saida"
  - "desempenho"
  - "calculo"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Lei de Amdahl]]"
  - "[[DMA]]"
  - "[[MOC 14 - Armazenamento]]"
---

# Desempenho de entrada e saída

## Definição
Métricas de E/S:
- **Latência**: tempo de uma operação (ms, µs).
- **Vazão (*throughput*)**: dados por segundo (MB/s).
- **IOPS**: operações de E/S por segundo.
- **Profundidade de fila** (QD): operações simultâneas em andamento.

## Como funciona
Relações:

$$\text{Vazão} = \text{IOPS}\times\text{tamanho da operação}$$

**Lei de Little** (regime estável): $\text{IOPS} = \dfrac{\text{QD}}{\text{latência}}$ (enquanto o dispositivo tiver paralelismo).

**Amdahl e E/S:** acelerar só a CPU não acelera o tempo de E/S ([[Lei de Amdahl]]): o tempo de E/S vira o gargalo.

```mermaid
flowchart LR
    T["Tempo total"] --> CPU["Tempo de CPU\n(melhora com processador mais rápido)"]
    T --> IO["Tempo de E/S\n(não melhora)"]
```

Estratégias: **DMA**, **filas profundas**, **cache de disco** (page cache), *prefetch*, escrita atrasada (*write-back*), múltiplos dispositivos em paralelo (RAID — ver [[MOC 14 - Armazenamento]]).

## Exemplo resolvido
**1) Amdahl:** programa de $100$ s: $90$ s de CPU e $10$ s de E/S.
- CPU $10\times$ mais rápida: $9+10 = 19$ s → speedup $100/19 = 5{,}26$.
- Mais $10\times$ (total $100\times$): $0{,}9+10 = 10{,}9$ s → $100/10{,}9 = 9{,}17$. O limite é $100/10 = 10$.

**2) IOPS e fila (SSD NVMe, latência $100\ \mu s$):**
- QD $=1$: $1/100\ \mu s = 10\,000$ IOPS.
- QD $=32$ (dispositivo com paralelismo): $\approx 320\,000$ IOPS → com blocos de $4$ KiB: $320\,000\times4\,096 \approx 1{,}31$ GB/s.

**3) Latência × vazão:** um disco que lê sequencialmente a $200$ MB/s leva $10$ ms para a 1ª leitura aleatória (seek + rotação); ler 4 KiB aleatórios dá apenas $\approx 4\ \text{KiB}/10\ \text{ms}= 0{,}4$ MB/s.

## Erros comuns
> [!warning] Cuidado
> - Confundir **vazão** com **IOPS**: depende do tamanho da operação.
> - Medir com QD $=1$ e concluir que o dispositivo é lento (SSDs precisam de filas).
> - Ignorar caches do SO: medir leituras repetidas mede a RAM.

## Dicas de prova
> [!question] Como cai
> Calcular IOPS, vazão ou tempo total após acelerar a CPU (Amdahl).

## Resumo
Vazão $=\text{IOPS}\times\text{tamanho}$; $\text{IOPS}=\text{QD}/\text{latência}$; acelerar a CPU não reduz o tempo de E/S.

↩ [[MOC 13 - Entrada e Saída]] · Próxima pasta: [[MOC 14 - Armazenamento]]
