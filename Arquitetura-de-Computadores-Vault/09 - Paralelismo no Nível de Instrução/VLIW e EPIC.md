---
titulo: "VLIW e EPIC"
aliases:
  - "VLIW"
  - "EPIC"
  - "Itanium"
  - "Very Long Instruction Word"
  - "Escalonamento estático"
tags:
  - "arquiteturadecomputadores"
  - "ilp"
tipo: "conceito"
nivel: "avancado"
criado: "2026-11-22"
relacionados:
  - "[[Processadores superescalares]]"
  - "[[Tamanho e codificação de instruções]]"
  - "[[ILP e dependências]]"
---

# VLIW e EPIC

## Definição
- **VLIW** (*Very Long Instruction Word*): cada instrução longa (**pacote/bundle**) contém várias operações independentes, uma por unidade funcional. **O compilador** descobre e agenda o paralelismo (escalonamento **estático**); o hardware apenas executa.
- **EPIC** (*Explicitly Parallel Instruction Computing*): evolução do conceito usada pela Intel/HP no **Itanium** (2001), com predicação e especulação explícitas.

## Como funciona
```mermaid
flowchart LR
    CMP["Compilador: encontra ILP\ne monta pacotes"] --> PK["Pacote: [ALU | ALU | MEM | BR]"] --> HW["Hardware simples:\nsem escalonamento dinâmico"]
```

| | Superescalar OoO | VLIW |
|---|---|---|
| Quem agenda | Hardware (dinâmico) | Compilador (estático) |
| Hardware | Complexo, energia alta | Simples |
| Compatibilidade binária | Boa (mesma ISA, microarq. diferente) | Frágil (depende de latências/largura) |
| Código | Compacto | Pode ter muitos **NOPs** |
| Pontos fortes | Código geral, cache imprevisível | DSPs, cargas regulares (laços) |

Exemplos reais: DSPs (TI C6000), processadores Hexagon (Qualcomm), Itanium; o Transmeta Crusoe traduzia x86 para VLIW por software.

## Exemplo resolvido
Pacote com 4 *slots* (ALU, ALU, MEM, BR); 10 operações úteis agendadas em 4 pacotes:

| Pacote | ALU | ALU | MEM | BR |
|---|---|---|---|---|
| 1 | `add` | `and` | `lw` | NOP |
| 2 | `sub` | `or` | `lw` | NOP |
| 3 | `xor` | NOP | `sw` | NOP |
| 4 | NOP | NOP | NOP | `beq` |

- 10 operações em 4 ciclos → $IPC = 10/4 = 2{,}5$ operações/ciclo.
- Ocupação dos slots: $10/16 = 62{,}5\%$; **6 NOPs**.
- Tamanho do código: $4\times16 = 64$ B contra $10\times4 = 40$ B de um código escalar de 32 bits → $+60\%$.

## Erros comuns
> [!warning] Cuidado
> - Achar que VLIW elimina a complexidade: ela passa para o **compilador**.
> - Esquecer o impacto de latências variáveis (**faltas de cache**) que o compilador não prevê.
> - Confundir pacote VLIW (várias operações) com instrução CISC (uma instrução complexa).

## Dicas de prova
> [!question] Como cai
> Comparar VLIW × superescalar em quem agenda, complexidade de hardware e compatibilidade.

## Resumo
VLIW/EPIC: o compilador monta pacotes paralelos; hardware simples, mas dependente do compilador e com código inchado.

↩ [[MOC 09 - Paralelismo no Nível de Instrução]] · Próximo: [[Multithreading e SMT]]
