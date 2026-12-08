---
titulo: "Computação em nuvem e datacenters"
aliases:
  - "Nuvem"
  - "Cloud computing"
  - "Datacenter"
  - "Warehouse-scale computer"
  - "IaaS"
  - "PaaS"
  - "SaaS"
  - "PUE"
  - "Latência de cauda"
tags:
  - "arquiteturadecomputadores"
  - "arquiteturas-modernas"
tipo: "conceito"
nivel: "avancado"
criado: "2026-11-22"
relacionados:
  - "[[Multicore, SMP e NUMA]]"
  - "[[Tabelas de páginas]]"
  - "[[Confiabilidade e disponibilidade]]"
  - "[[Virtualização]]"
---

# Computação em nuvem e datacenters

## Definição
**Computação em nuvem** fornece recursos (computação, armazenamento, rede) **sob demanda**, pagos por uso, a partir de **datacenters** de grande escala — os chamados *warehouse-scale computers* (WSC), que se comportam como "um computador gigante" para serviços como busca, vídeo e IA.

## Como funciona
**Modelos de serviço:** **IaaS** (máquinas virtuais e discos), **PaaS** (plataforma gerenciada), **SaaS** (software pronto).

**Arquitetura de um datacenter:** servidores em **racks**; um switch no topo do rack (*ToR*) liga a uma rede em camadas (*leaf–spine*); armazenamento distribuído; energia e refrigeração dimensionadas por **PUE**:

$$PUE=\frac{\text{potência total da instalação}}{\text{potência dos equipamentos de TI}}\ \ (\ge1)$$

**Virtualização:** um **hypervisor** divide o hardware em **máquinas virtuais (VMs)**; **contêineres** compartilham o kernel (mais leves). Suporte de hardware: extensões de virtualização (Intel VT-x, AMD-V, ARM EL2, **RISC-V extensão H**) e **tabelas de páginas aninhadas** (convidado → "físico do convidado" → físico real).

```mermaid
flowchart TB
    U["Usuário/serviço"] --> LB["Balanceador de carga"] --> S1["Servidor 1 (VMs/contêineres)"] & S2["Servidor 2"] & SN["Servidor N"]
    S1 --- SP["Rede leaf–spine"]
    SP --- ST[("Armazenamento distribuído")]
```

Ideias centrais: **elasticidade**, **tolerância a falhas por software** (réplicas, em vez de hardware caro), **escala horizontal**, **DPUs/SmartNICs** que descarregam rede e armazenamento, e **acelerados** (GPUs/TPUs) para IA.

## Exemplo resolvido
**PUE:** TI de $10$ MW e PUE $=1{,}2$ → instalação total $=12$ MW (2 MW de refrigeração e perdas). Com PUE $=1{,}6$: $16$ MW — $4$ MW a mais pelo mesmo trabalho útil.

**Disponibilidade (SLA):** $99{,}99\%$ ("quatro noves") → indisponibilidade $=0{,}0001\times525\,600\ \text{min/ano}\approx52{,}6$ min/ano; $99{,}9\%$ → $526$ min ($\approx8{,}8$ h).

**Latência de cauda:** uma requisição consulta $100$ servidores; cada um é lento (acima do p99) com probabilidade $1\%$:

$$P(\text{ao menos um lento})=1-0{,}99^{100}\approx63{,}4\%$$

A resposta final é lenta em **mais da metade** das requisições — por isso se usam requisições redundantes e *hedging*.

**Virtualização e memória:** com 4 níveis no convidado e 4 no hospedeiro, uma falta de TLB pode exigir até $(4+1)(4+1)-1=24$ acessos à memória (tradução 2D) — daí o uso de páginas grandes e TLBs maiores.

## Erros comuns
> [!warning] Cuidado
> - Achar que "nuvem" não tem hardware: são datacenters físicos.
> - Confundir **VM** (kernel próprio) com **contêiner** (kernel compartilhado).
> - Calcular disponibilidade de serviços em série como a de um único componente (as probabilidades se multiplicam).
> - Ignorar a latência de cauda ao dimensionar sistemas distribuídos.

## Dicas de prova
> [!question] Como cai
> Diferenciar IaaS/PaaS/SaaS; calcular PUE e downtime por SLA.

## Resumo
Nuvem = recursos sob demanda em WSCs; virtualização e tolerância a falhas por software; PUE mede eficiência; latência de cauda domina a escala.

## Veja também

- [[Virtualização]]

↩ [[MOC 16 - Arquiteturas Modernas]] · Próximo: [[Computação quântica em visão geral]]
