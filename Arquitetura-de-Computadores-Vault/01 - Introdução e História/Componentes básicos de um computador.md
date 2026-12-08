---
titulo: "Componentes básicos de um computador"
aliases:
  - "Organização básica"
  - "Modelo de computador"
  - "CPU memória E/S"
tags:
  - "arquiteturadecomputadores"
  - "introducao"
  - "fundamentos"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Arquitetura de von Neumann]]"
  - "[[Gargalo de von Neumann]]"
  - "[[Arquitetura vs Organização de Computadores]]"
---

# Componentes básicos de um computador

## Definição
Um computador de propósito geral é composto por quatro blocos funcionais:
1. **Processador (CPU)** — executa instruções. Contém **unidade de controle (UC)**, **unidade lógica e aritmética (ULA)** e **registradores**.
2. **Memória principal** — guarda instruções e dados em uso.
3. **Dispositivos de entrada e saída (E/S)** — teclado, disco, rede, vídeo.
4. **Barramentos (interconexão)** — transportam **endereços**, **dados** e **sinais de controle**.

## Como funciona
```mermaid
flowchart LR
    subgraph CPU
        UC[Unidade de Controle]
        ULA[ULA]
        REG[Registradores]
        UC --- ULA
        ULA --- REG
    end
    CPU <-->|barramento de endereços| MEM[(Memória principal)]
    CPU <-->|barramento de dados| MEM
    CPU -->|barramento de controle| MEM
    CPU <--> IO[Controladores de E/S]
    IO --> DISP[Disco, rede, vídeo, USB]
```

| Barramento | Direção | Função |
|---|---|---|
| Endereços | CPU → memória/E/S | Diz **onde** ler/escrever; largura $n$ endereça $2^n$ posições |
| Dados | bidirecional | Transporta o **valor** |
| Controle | em geral CPU → dispositivos (e interrupções ao contrário) | Leitura/escrita, clock, reset, interrupção |

## Exemplo resolvido
Executar `c = a + b`, com $a$, $b$ e $c$ na memória, em uma máquina simples:

1. `LOAD R1, a` → 1 busca de instrução + 1 leitura de dado
2. `LOAD R2, b` → 1 busca + 1 leitura
3. `ADD R3, R1, R2` → 1 busca (ULA opera em registradores)
4. `STORE R3, c` → 1 busca + 1 escrita

Total de acessos à memória: instruções $= 4$; dados $= 3$; **total $= 7$ acessos**. Endereçamento: com barramento de endereços de 32 bits, o espaço é $2^{32}$ B $= 4$ GiB.

## Erros comuns
> [!warning] Cuidado
> - Dizer que a ULA "decide" qual instrução executar: quem decodifica e controla é a **UC**.
> - Confundir **registrador** (dentro da CPU, ~1 ciclo) com **memória** (fora da CPU, dezenas a centenas de ciclos).
> - Achar que a largura do barramento de dados define o espaço de endereçamento; quem define é o de **endereços**.

## Dicas de prova
> [!question] Como cai
> "Quantas posições endereça um barramento de 16 bits?" → $2^{16} = 65\,536$. "Qual a capacidade se cada posição guarda 1 byte?" → 64 KiB.

## Resumo
CPU (UC + ULA + registradores) + memória + E/S + barramentos (endereços, dados, controle). Toda computação é: buscar instrução, ler operandos, operar, escrever resultado.

↩ [[MOC 01 - Introdução e História]] · Próximo: [[Gerações de computadores]] · Aprofundar em [[MOC 06 - Processador]] e [[MOC 13 - Entrada e Saída]]
