---
titulo: "ROM e memória flash"
aliases:
  - "ROM"
  - "PROM"
  - "EPROM"
  - "EEPROM"
  - "Flash NAND"
  - "Flash NOR"
  - "Memória não volátil"
  - "Firmware"
tags:
  - "arquiteturadecomputadores"
  - "memoria"
  - "armazenamento"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[SRAM e DRAM]]"
  - "[[MOC 14 - Armazenamento]]"
  - "[[Organização de memória e interleaving]]"
---

# ROM e memória flash

## Definição
Memórias **não voláteis** mantêm o conteúdo sem energia. Famílias:
- **ROM**: programada na fabricação.
- **PROM**: programável uma vez.
- **EPROM**: apagável por luz ultravioleta.
- **EEPROM**: apagável eletricamente (byte a byte).
- **Flash**: EEPROM com apagamento por **blocos**; base de pen drives, SSDs e firmware.

## Como funciona
**Flash** usa transistores de *porta flutuante*: a carga armazenada altera a tensão de limiar.
- **NOR**: acesso aleatório rápido a palavras; permite **executar código no lugar** (XIP); usada em firmware/BIOS.
- **NAND**: células em série, mais densa e barata; acesso por **páginas** (ex.: 4–16 KiB); usada em SSDs, cartões e smartphones.

Regras de operação da NAND:
- **Ler e programar** por página; **apagar** por **bloco** (muitas páginas).
- Só se pode programar uma página **vazia** (apagada); para atualizar, escreve-se em outra página e invalida-se a antiga (*out-of-place*) → **coleta de lixo** e **nivelamento de desgaste** (*wear leveling*) na controladora.
- **Desgaste**: cada bloco suporta um número limitado de ciclos de programação/apagamento (P/E).

| Bits por célula | Níveis de tensão | Nome | Resistência relativa |
|---|---|---|---|
| 1 | 2 | SLC | Maior (~dezenas de milhares de ciclos) |
| 2 | 4 | MLC | Média |
| 3 | 8 | TLC | Menor (~milhares) |
| 4 | 16 | QLC | Menor ainda (~centenas a ~mil) |

(Ordens de grandeza; variam por fabricante e geração.)

```mermaid
flowchart LR
    W["Escrita lógica"] --> FTL["FTL (controladora)"] --> P["Página livre"] 
    FTL --> GC["Coleta de lixo / wear leveling"]
```

## Exemplo resolvido
Página de $4$ KiB; bloco de $256$ páginas $=1$ MiB. Atualizar $4$ KiB de um arquivo:
1. Escreve-se a nova versão em uma página livre.
2. Marca-se a antiga como inválida.
3. Quando o bloco acumula páginas inválidas, a **GC** copia as válidas para outro bloco e apaga o bloco inteiro ($1$ MiB).

Se $50\%$ das páginas do bloco ainda forem válidas, apagar libera $128$ páginas ao custo de copiar $128$ — **amplificação de escrita** (*write amplification*) $>1$.

**Níveis:** TLC distingue $2^3 = 8$ níveis por célula; mais níveis = mais capacidade por célula, porém mais lento e com menos ciclos de vida.

## Erros comuns
> [!warning] Cuidado
> - Achar que flash tem acesso por byte como RAM (NAND é por página/bloco).
> - Esquecer que **ROM/flash** não são "só leitura" no mesmo sentido: flash pode ser regravada, com limite.
> - Confundir NAND (armazenamento) com NOR (código executável).

## Dicas de prova
> [!question] Como cai
> Diferenciar NOR × NAND e explicar por que SSDs precisam de FTL, GC e wear leveling.

## Resumo
Flash: não volátil, apaga por bloco, escreve por página, desgasta; NAND para armazenamento, NOR para firmware.

↩ [[MOC 10 - Hierarquia de Memória]] · Próximo: [[Organização de memória e interleaving]]
