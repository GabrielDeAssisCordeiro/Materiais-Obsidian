---
titulo: "SIMD e processamento vetorial"
aliases:
  - "SIMD"
  - "AVX"
  - "SVE"
  - "RVV"
  - "Processadores vetoriais"
tags:
  - "arquiteturadecomputadores"
  - "paralelismo"
  - "riscv"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Taxonomia de Flynn]]"
  - "[[GPUs]]"
  - "[[Desempenho paralelo e modelo Roofline]]"
  - "[[09 - Otimização, SIMD e Performance]]"
  - "[[SIMD e Vetorização - Cpp]]"
  - "[[SIMD e vetorização]]"
---

# SIMD e processamento vetorial

## Definição
**SIMD** (*Single Instruction, Multiple Data*): uma instrução opera sobre **vários elementos** armazenados em um registrador largo. É paralelismo de **dados** dentro de um núcleo.

## Como funciona
| ISA | Largura dos registradores | `float` por operação |
|---|---|---|
| x86 SSE | 128 bits | 4 |
| x86 AVX / AVX2 | 256 bits | 8 |
| x86 AVX-512 | 512 bits | 16 |
| ARM NEON | 128 bits | 4 |
| ARM SVE/SVE2, RISC-V **RVV** | **variável** (agnóstico ao comprimento) | depende da implementação |

- **Vetorização**: o compilador (ou o programador, com *intrinsics*) transforma laços em operações vetoriais.
- **Condições** para vetorizar: iterações **independentes**, acessos **contíguos** (ou *gather/scatter*), poucos desvios; usa-se **máscaras** para condições.
- **Cauda do laço**: elementos restantes ($n \bmod w$).
- **Vetores de comprimento variável** (RVV): `vsetvli` define quantos elementos processar por iteração, e o mesmo código roda em hardware com larguras diferentes.

**RVV — soma de vetores `c = a + b` (`float`):**
```asm
vadd:                          # a0 = n, a1 = &a, a2 = &b, a3 = &c
    vsetvli t0, a0, e32, m1, ta, ma   # t0 = elementos nesta iteração
    vle32.v  v0, (a1)
    vle32.v  v1, (a2)
    vfadd.vv v2, v0, v1
    vse32.v  v2, (a3)
    slli     t1, t0, 2         # bytes processados
    add      a1, a1, t1
    add      a2, a2, t1
    add      a3, a3, t1
    sub      a0, a0, t0
    bnez     a0, vadd
    ret
```

```mermaid
flowchart LR
    A["a0 a1 a2 a3 a4 a5 a6 a7"] --> ADD["vfadd (1 instrução, 8 somas)"]
    B["b0 b1 b2 b3 b4 b5 b6 b7"] --> ADD --> C["c0 ... c7"]
```

## Exemplo resolvido
Somar $1\,024$ `float`s: escalar → $1\,024$ somas; AVX2 (8 vias) → $128$ instruções vetoriais ($8\times$ no ideal). **Mas** `c[i]=a[i]+b[i]` move $3\times4=12$ B por elemento e faz $1$ FLOP: intensidade aritmética $=1/12\approx0{,}083$ FLOP/B. Com DRAM de $51{,}2$ GB/s: $51{,}2/12 \approx 4{,}27$ GFLOP/s — **limitado pela memória**; SIMD mais largo **não** ajuda. Já um laço com muita aritmética por dado (ex.: polinômio de grau alto) aproveita todo o SIMD.

**Cauda:** $n=1\,030$ em 8 vias: $128$ vetores $+\ 6$ elementos restantes (escalares ou com máscara).

## Erros comuns
> [!warning] Cuidado
> - Vetorizar laços com dependência entre iterações (`a[i]=a[i-1]+...`).
> - Dados não alinhados/não contíguos reduzem o ganho.
> - Esquecer que AVX-512 pode reduzir o clock em alguns processadores.
> - Achar que SIMD acelera códigos limitados por memória.

## Dicas de prova
> [!question] Como cai
> Calcular o número de instruções vetoriais; dizer por que um laço não é vetorizável.

## Resumo
SIMD processa $w$ elementos por instrução; exige independência e contiguidade; ganho limitado por memória (ver [[Desempenho paralelo e modelo Roofline]]).

## Veja também

- [[09 - Otimização, SIMD e Performance]]
- [[SIMD e Vetorização - Cpp]]
- [[SIMD e vetorização]]

↩ [[MOC 15 - Multiprocessadores e Paralelismo]] · Próximo: [[GPUs]]
