---
titulo: "Organização de memória e interleaving"
aliases:
  - "Decodificação de endereços"
  - "Bancos de memória"
  - "Interleaving"
  - "Intercalação"
  - "Capacidade de memória"
tags:
  - "arquiteturadecomputadores"
  - "memoria"
  - "calculo"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Multiplexadores e decodificadores]]"
  - "[[SRAM e DRAM]]"
  - "[[Unidades de informação]]"
---

# Organização de memória e interleaving

## Definição
- **Espaço de endereçamento**: com $n$ bits de endereço, $2^n$ posições. Capacidade $=2^n\times$ (bytes por posição).
- **Decodificação**: bits de endereço mais significativos **selecionam o módulo/banco**; os demais endereçam dentro dele.
- **Interleaving** (intercalação): endereços consecutivos são distribuídos entre **bancos** para permitir acessos em paralelo.

## Como funciona
**Seleção de módulo:** memória de $4$ GiB feita com $4$ módulos de $1$ GiB, endereço de $32$ bits:
- bits `[31:30]` → seleção do módulo (decodificador 2:4);
- bits `[29:0]` → endereço dentro do módulo ($2^{30}$ B $=1$ GiB).

**Interleaving de ordem baixa:** com $B$ bancos, `banco = (endereço / tamanho da palavra) mod B`. Palavras consecutivas caem em bancos diferentes; vários acessos se **sobrepõem**.

```mermaid
flowchart LR
    A["Endereço"] -->|"bits baixos"| BK["Seleção de banco"] --> B0[Banco 0] & B1[Banco 1] & B2[Banco 2] & B3[Banco 3]
    A -->|"bits altos"| W["Endereço no banco"]
```

Exemplos de DDR: **canais**, **ranks**, **bancos** e **grupos de bancos** — o controlador mapeia bits do endereço físico para eles de modo a maximizar o paralelismo.

## Exemplo resolvido
Ler $8$ palavras sequenciais; cada banco leva $40$ ns por acesso e o barramento transfere uma palavra a cada $10$ ns.

- **Sem interleaving** (1 banco): $8\times40 = 320$ ns.
- **Interleaving de 4 vias:** os bancos iniciam em $0,10,20,30$ ns e entregam em $40,50,60,70$ ns; os mesmos bancos reiniciam em $40,50,60,70$ ns e entregam em $80,90,100,110$ ns → **$110$ ns** no total.

$$\text{Speedup} = \frac{320}{110} \approx 2{,}9$$

Chip DRAM de $1$ Gib organizado como $128\text{M}\times8$: $128\text{M}=2^{27}$ posições → $27$ bits de endereço (multiplexados em linha/coluna: p.ex. 14 + 10 + 3 bits de banco).

## Erros comuns
> [!warning] Cuidado
> - Usar bits **altos** para escolher o banco quando se quer intercalação (concentra acessos sequenciais em um banco só).
> - Esquecer que acessos com **passo** múltiplo do número de bancos caem sempre no mesmo banco (*conflito de banco*).
> - Confundir endereço **físico** com endereço **virtual** ([[MOC 12 - Memória Virtual]]).

## Dicas de prova
> [!question] Como cai
> Calcular capacidade a partir dos bits de endereço; dizer quais bits selecionam o banco/módulo; estimar o ganho do interleaving.

## Resumo
Capacidade $=2^n$ posições; bits altos selecionam módulo, baixos podem selecionar banco (interleaving) para paralelizar acessos.

↩ [[MOC 10 - Hierarquia de Memória]] · Próxima pasta: [[MOC 11 - Memória Cache]]
