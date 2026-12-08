---
titulo: "Confiabilidade e disponibilidade"
aliases:
  - "MTTF"
  - "MTBF"
  - "MTTR"
  - "AFR"
  - "Disponibilidade"
  - "ECC"
  - "Hamming"
  - "URE"
  - "Tolerância a falhas"
tags:
  - "arquiteturadecomputadores"
  - "armazenamento"
  - "calculo"
tipo: "conceito"
nivel: "avancado"
criado: "2026-11-22"
relacionados:
  - "[[RAID]]"
  - "[[SRAM e DRAM]]"
  - "[[Álgebra booleana]]"
---

# Confiabilidade e disponibilidade

## Definição
- **MTTF** (*mean time to failure*): tempo médio até a falha. **MTTR** (*mean time to repair*): tempo médio de reparo. **MTBF** $=$ MTTF $+$ MTTR.
- **AFR**: taxa anual de falhas $\approx 8\,760\ \text{h}/\text{MTTF}$.
- **Disponibilidade**: fração do tempo em operação.

$$\text{Disponibilidade} = \frac{MTTF}{MTTF+MTTR}$$

## Como funciona
- Sistemas **em série** (todos precisam funcionar): $\text{taxa de falha} = \sum \lambda_i$ → $MTTF_{sistema} = MTTF/N$ para $N$ componentes iguais.
- **Redundância**: par espelhado (falha só se o 2º falhar durante o reparo do 1º): $MTTF_{par}\approx\dfrac{MTTF^2}{2\cdot MTTR}$ (falhas independentes).
- **Detecção/correção de erros:** **paridade** (detecta 1 bit), **CRC** (detecção em blocos), **ECC** (corrige). Código de **Hamming** SEC-DED: $r$ bits de verificação para $m$ de dados tal que $2^r\ge m+r+1$; mais 1 bit de paridade global detecta erros duplos.
- **ECC em DRAM**: palavras de 64 bits + 8 de verificação (72,64): overhead $8/64=12{,}5\%$. SSDs usam LDPC; HDDs, Reed-Solomon/LDPC.
- Escopo: o **URE** (erro de leitura não recuperável) é uma taxa por bit lido.

```mermaid
flowchart LR
    F[Falha] --> D["Detecção (paridade, CRC)"] --> C["Correção (ECC, RAID)"] --> R["Reparo (MTTR)"]
```

## Exemplo resolvido
**AFR:** MTTF $=10^{6}$ h → $8\,760/10^{6} = 0{,}876\%$ ao ano.

**Matriz sem redundância:** $100$ discos (MTTF $10^{6}$ h cada): $MTTF_{matriz}=10^{4}$ h $\approx 417$ dias — uma falha a cada ~14 meses.

**Disponibilidade:** MTTF $=10^{6}$ h, MTTR $=24$ h: $A = 10^{6}/(10^{6}+24) = 0{,}999976$ → indisponível $\approx 12{,}6$ min/ano.

**Par espelhado:** $MTTF_{par}\approx\dfrac{(10^{6})^2}{2\times24}\approx2{,}1\times10^{10}$ h $\approx 2{,}4$ milhões de anos (modelo idealizado; na prática, falhas correlacionadas e URE pesam).

**Hamming:** para 8 bits de dados: $2^4=16\ge8+4+1=13$ → $r=4$; para 64 bits: $2^7=128\ge64+7+1=72$ → $r=7$, $+1$ de paridade global = **8** (por isso 72,64).

## Erros comuns
> [!warning] Cuidado
> - Interpretar MTTF de 1 milhão de horas como vida útil de 114 anos (é taxa média sobre uma **população**).
> - Esquecer que falhas de componentes reais são correlacionadas (mesmo lote, temperatura, energia).
> - Confundir detecção (paridade) com correção (ECC).

## Dicas de prova
> [!question] Como cai
> Calcular MTTF de uma matriz, disponibilidade e bits de verificação de Hamming.

## Resumo
$A=MTTF/(MTTF+MTTR)$; redundância eleva o MTTF; ECC e RAID corrigem erros; não confie em MTTF como vida útil individual.

↩ [[MOC 14 - Armazenamento]] · Próxima pasta: [[MOC 15 - Multiprocessadores e Paralelismo]]
