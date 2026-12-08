---
titulo: "Comparação x86 ARM RISC-V"
aliases:
  - "x86 vs ARM vs RISC-V"
  - "Comparação de ISAs"
tags:
  - "arquiteturadecomputadores"
  - "isa"
  - "comparacao"
  - "riscv"
  - "x86"
  - "arm"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Arquitetura x86]]"
  - "[[Arquitetura ARM]]"
  - "[[Arquitetura RISC-V]]"
  - "[[Assembly RISC-V x86 e ARM lado a lado]]"
---

# Comparação x86 ARM RISC-V

## Definição
Quadro comparativo das três ISAs de maior relevância atual.

## Como funciona

| Característica | x86-64 | ARM (AArch64) | RISC-V (RV64I) |
|---|---|---|---|
| Filosofia | CISC | RISC | RISC |
| Origem | Intel, 1978 | Arm, 1985 (A64: 2011) | Berkeley, 2010 |
| Licença | Proprietária (Intel/AMD) | Licenciada (royalties) | Aberta |
| Tamanho da instrução | 1–15 bytes | 32 bits | 32 bits (16 com C) |
| Registradores GP | 16 | 31 (+SP, XZR) | 32 (x0 = 0) |
| Operandos aritméticos | 2 (destrutivo) | 3 | 3 |
| Operando em memória | Sim | Não (load-store) | Não (load-store) |
| Flags | Sim (RFLAGS) | Sim (NZCV) | Não |
| Modos de endereçamento | Muitos | Ricos | Só base+deslocamento |
| Endianness | Little | Bi-endian (usual: little) | Little |
| Chamada de função | `call` empilha retorno | `bl` guarda em `X30` | `jal` guarda em `ra` |
| Usos | PCs, servidores | Móveis, Macs, nuvem | Embarcados, pesquisa, IA, crescente |

## Exemplo resolvido
**C:** `if (a == b) goto L;`

| ISA | Código |
|---|---|
| RISC-V | `beq a0, a1, L` (1 instrução) |
| x86-64 | `cmp edi, esi` + `je L` (2 instruções, usa flags) |
| AArch64 | `cmp w0, w1` + `b.eq L` (2 instruções, usa flags) |

**Tamanho de código:** RISC-V 4 B; AArch64 8 B (2×4); x86-64: `cmp edi,esi` (2 B) + `je` curto (2 B) = 4 B. O x86 é denso, mas decodificação variável.

## Erros comuns
> [!warning] Cuidado
> - Concluir superioridade de uma ISA só por contar instruções.
> - Esquecer que desempenho depende da **microarquitetura** (largura de emissão, caches, predição), não só da ISA.

## Dicas de prova
> [!question] Como cai
> Comparar registradores, tamanho de instrução, operandos de memória e flags nas três ISAs.

## Resumo
x86 = denso e retrocompatível; ARM = RISC eficiente e licenciado; RISC-V = RISC aberto e minimalista.

↩ [[MOC 04 - Arquitetura do Conjunto de Instruções]] · Próxima pasta: [[MOC 05 - Linguagem de Máquina e Assembly]]
