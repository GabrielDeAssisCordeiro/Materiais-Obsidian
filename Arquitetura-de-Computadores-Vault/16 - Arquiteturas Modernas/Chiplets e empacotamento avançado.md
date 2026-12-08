---
titulo: "Chiplets e empacotamento avançado"
aliases:
  - "Chiplet"
  - "2.5D"
  - "3D stacking"
  - "Interposer"
  - "TSV"
  - "UCIe"
  - "Rendimento de fabricação"
tags:
  - "arquiteturadecomputadores"
  - "arquiteturas-modernas"
  - "calculo"
tipo: "conceito"
nivel: "avancado"
criado: "2026-11-22"
relacionados:
  - "[[Sistemas em um chip - SoC]]"
  - "[[Evolução da DRAM e largura de banda]]"
  - "[[Multicore, SMP e NUMA]]"
---

# Chiplets e empacotamento avançado

## Definição
**Chiplets** dividem um processador em **vários dies menores** (*chiplets*) montados no mesmo pacote. O **empacotamento avançado** os conecta com alta densidade: **2.5D** (interposer de silício; ex.: HBM ao lado de uma GPU) e **3D** (dies empilhados com **TSVs** e *hybrid bonding*).

## Como funciona
Motivos:
1. **Rendimento (*yield*)**: dies menores têm menos defeitos.
2. **Mistura de tecnologias**: núcleos em processo de ponta; E/S e memória em processos mais baratos.
3. **Reuso** e escala: o mesmo chiplet em vários produtos.
4. **Reticle limit**: um die tem tamanho máximo.

Modelo de rendimento (Poisson): $Y = e^{-A\,D_0}$, com área $A$ (cm²) e densidade de defeitos $D_0$ (defeitos/cm²).

Desafios: **latência e energia** da comunicação entre chiplets (maiores que dentro do die; NUMA interno), empacotamento mais caro, teste, e **padrões de interconexão** (por exemplo, **UCIe**).

```mermaid
flowchart LR
    subgraph PKG["Pacote"]
        C1["Chiplet CPU"] --- IOD["Chiplet de E/S + memória"] --- C2["Chiplet CPU"]
        IOD --- HBM[("HBM empilhada")]
    end
```

## Exemplo resolvido
$D_0=0{,}1$ defeitos/cm²; área total de silício $=600$ mm² $=6$ cm².

- **Monolítico (600 mm²):** $Y=e^{-0{,}6}\approx0{,}549$ → silício fabricado por produto bom: $600/0{,}549\approx1\,093$ mm².
- **4 chiplets de 150 mm²:** $Y=e^{-0{,}15}\approx0{,}861$ cada → $4\times150/0{,}861\approx697$ mm².

Economia de silício: $1-697/1\,093\approx36\%$ (antes de somar o custo do empacotamento e do teste).

**3D:** empilhar uma SRAM extra sobre o die do processador aumenta a cache L3 sem aumentar a área planar (ex.: processadores com cache empilhada).

## Erros comuns
> [!warning] Cuidado
> - Achar que chiplets são sempre mais baratos: o empacotamento e o teste pesam.
> - Ignorar a latência entre chiplets (efeito NUMA).
> - Confundir **chiplet** (die dentro do pacote) com **núcleo**.

## Dicas de prova
> [!question] Como cai
> Calcular rendimento com $Y=e^{-AD_0}$ e comparar monolítico × chiplets.

## Resumo
Chiplets elevam o rendimento e permitem misturar processos; 2.5D/3D dão banda alta (HBM, caches empilhadas); custo: latência e empacotamento.

↩ [[MOC 16 - Arquiteturas Modernas]] · Próximo: [[Aceleradores e arquiteturas de domínio específico]]
