---
titulo: "Microprogramação"
aliases:
  - "Microcódigo"
  - "Microprogramado"
  - "Hardwired"
  - "Control store"
tags:
  - "arquiteturadecomputadores"
  - "processador"
tipo: "conceito"
nivel: "avancado"
criado: "2026-11-22"
relacionados:
  - "[[Unidade de controle e sinais de controle]]"
  - "[[Processador multiciclo]]"
  - "[[CISC vs RISC]]"
  - "[[Arquitetura x86]]"
---

# Microprogramação

## Definição
Técnica de implementar a unidade de controle como um **programa de microinstruções** armazenado em uma memória rápida (**control store**, ROM ou RAM). Cada instrução da ISA é interpretada por uma sequência de **microinstruções**, e cada uma ativa um conjunto de sinais de controle. Introduzida por **Maurice Wilkes (1951)**.

## Como funciona
- **Microinstrução**: palavra de controle (ex.: 40 bits) com campos de sinais e **endereço do próximo** µ-passo.
- **µPC** (micro-contador) e **sequenciador**: escolhem a próxima microinstrução; um **despacho** por opcode salta para o micro-programa da instrução.
- **Horizontal**: um bit por sinal de controle (palavras largas, mais paralelismo). **Vertical**: campos codificados (palavras curtas, decodificador extra).

| | Hardwired (cabeado) | Microprogramado |
|---|---|---|
| Velocidade | Maior | Menor |
| Flexibilidade | Baixa | Alta (corrige/estende por microcódigo) |
| Projeto | Difícil p/ ISA complexa | Sistemático |
| Uso | RISC | CISC; instruções raras e complexas do x86 |

```mermaid
flowchart LR
    IR[Opcode] --> DISP[Despacho] --> UPC[µPC] --> CS[("Control store")] --> MIR["Microinstrução"] --> SIG[Sinais de controle]
    MIR -->|próximo endereço / condição| UPC
```

Micro-programa (estilo multiciclo) de `add rd, rs1, rs2`:

| µ-passo | Microoperação |
|---|---|
| µ0 | `IR ← MEM[PC]` |
| µ1 | `PC ← PC + 4` |
| µ2 | decodifica → despacha por opcode |
| µ3 | `A ← Reg[rs1]; B ← Reg[rs2]` |
| µ4 | `ALUOut ← A + B` |
| µ5 | `Reg[rd] ← ALUOut`; vai para µ0 |

## Exemplo resolvido
**Tamanho do control store:** 256 microinstruções × 40 bits $= 10\,240$ bits $= 1\,280$ B $= 1{,}25$ KiB.

**Custo de uma instrução complexa:** a instrução `rep movsb` do x86 pode ser tratada por um laço de microcódigo: se cada iteração gasta 3 µ-passos e copia 1 byte, copiar 100 bytes custa $\approx 300$ µ-passos (CPUs modernas otimizam com caminhos dedicados).

**Atualização de microcódigo:** fabricantes distribuem *patches* de microcódigo (via BIOS/SO) para corrigir erros ou mitigar vulnerabilidades sem trocar o chip.

## Erros comuns
> [!warning] Cuidado
> - Confundir **microinstrução** (controle interno) com **instrução** (ISA).
> - Dizer que CPUs RISC modernas usam microcódigo para tudo: o núcleo comum é cabeado; o microcódigo cobre casos raros.
> - Achar que microcódigo é visível ao programador: pertence à microarquitetura.

## Dicas de prova
> [!question] Como cai
> Vantagens/desvantagens de microprogramado × cabeado; calcular o tamanho do control store.

## Resumo
Controle como "programa dentro do processador": flexível e sistemático, porém mais lento; usado em CISC para instruções complexas.

↩ [[MOC 06 - Processador]] · Próximo: [[Exceções e interrupções no processador]]
