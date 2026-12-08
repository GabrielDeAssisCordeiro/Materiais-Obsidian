---
titulo: "Tendências e futuro da arquitetura de computadores"
aliases:
  - "Futuro da arquitetura"
  - "CXL"
  - "Processing-in-memory"
  - "CHERI"
  - "Confidential computing"
  - "Neuromórfica"
tags:
  - "arquiteturadecomputadores"
  - "arquiteturas-modernas"
tipo: "conceito"
nivel: "avancado"
criado: "2026-11-22"
relacionados:
  - "[[Fim da escala de Dennard]]"
  - "[[Arquitetura RISC-V]]"
  - "[[Chiplets e empacotamento avançado]]"
---

# Tendências e futuro da arquitetura de computadores

## Definição
Direções que moldam a próxima geração de sistemas, resultado direto dos limites vistos ao longo deste vault: potência, memória e comunicação.

## Como funciona
| Tendência | Ideia | Relação com o vault |
|---|---|---|
| **Especialização** | DSAs e NPUs para IA, vídeo, cripto | [[Aceleradores e arquiteturas de domínio específico]] |
| **Chiplets e 3D** | Escala e rendimento por empacotamento | [[Chiplets e empacotamento avançado]] |
| **CXL** (*Compute Express Link*) | Interconexão sobre PCIe com **coerência**: memória expansível, compartilhada e *pooling* | [[PCIe]], [[Coerência de cache]] |
| **PIM / near-memory** | Computar **dentro ou perto da memória** para reduzir movimento de dados | [[Gargalo de von Neumann]] |
| **Memória de alta banda** | HBM em CPUs/GPUs/aceleradores | [[Evolução da DRAM e largura de banda]] |
| **ISAs abertas** | **RISC-V**: extensões personalizadas, ecossistema aberto | [[Arquitetura RISC-V]] |
| **Segurança em hardware** | Enclaves/**computação confidencial**, *secure boot*, **capabilities** (CHERI), mitigação de canais laterais | [[Execução especulativa]] |
| **Eficiência energética** | Perf/W e carbono como métricas de primeira classe | [[Clock, potência e energia]] |
| **Paradigmas emergentes** | Neuromórfico, fotônico, quântico | [[Computação quântica em visão geral]] |

```mermaid
flowchart LR
    L["Limites: potência, memória, comunicação"] --> E[Especialização]
    L --> CH[Chiplets/3D]
    L --> M["Memória: HBM, CXL, PIM"]
    L --> S[Segurança]
    E --> F["Sistemas heterogêneos"]
    CH --> F
    M --> F
```

**Capabilities (CHERI):** ponteiros com limites e permissões verificados por hardware, que evitam classes inteiras de erros de memória (estouro de buffer).

## Exemplo resolvido
**Por que mover computação para perto dos dados?** Ler uma palavra da DRAM custa $\sim640$ pJ contra $\sim3{,}7$ pJ de uma multiplicação FP32 ($\approx173\times$, valores de ordem de grandeza). Em um laço com baixa intensidade aritmética (ex.: soma de vetores, $0{,}083$ FLOP/B), a energia é **dominada pela memória**; PIM/near-memory e caches/SRAM locais atacam exatamente esse custo.

**CXL:** servidores podem ter $2$ TB de DRAM local e acessar $+1$ TB de memória em pool pela rede CXL, a uma latência maior (dezenas a centenas de ns acima da DRAM local) — um nível **novo** da hierarquia de memória.

## Erros comuns
> [!warning] Cuidado
> - Tratar uma tendência como solução universal: cada uma tem custo (software, latência, área).
> - Confundir **CXL** com **DDR**: CXL usa a camada física do PCIe.
> - Ignorar o ecossistema de software ao avaliar um novo hardware.

## Dicas de prova
> [!question] Como cai
> Relacionar cada tendência ao limite que ela ataca (potência, memória, comunicação, segurança).

## Resumo
Futuro: especialização, chiplets/3D, memórias de alta banda, CXL/PIM, ISAs abertas e segurança em hardware — todos respondem aos limites de potência e de movimentação de dados.

↩ [[MOC 16 - Arquiteturas Modernas]] · Próxima pasta: [[MOC 17 - Projetos Práticos - Arquitetura de Computadores]]
