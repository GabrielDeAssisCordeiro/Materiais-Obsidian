---
titulo: "Endianness"
aliases:
  - "Little endian"
  - "Big endian"
  - "Ordem dos bytes"
tags:
  - "arquiteturadecomputadores"
  - "representacao-de-dados"
  - "memoria"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[ASCII e Unicode]]"
  - "[[Unidades de informação]]"
  - "[[MOC 05 - Linguagem de Máquina e Assembly]]"
---

# Endianness

## Definição
Ordem em que os bytes de uma palavra multi-byte são colocados em endereços consecutivos da memória.
- **Big-endian**: byte **mais significativo** no menor endereço.
- **Little-endian**: byte **menos significativo** no menor endereço.

## Como funciona
Palavra `0x12345678` armazenada a partir do endereço `0x100`:

| Endereço | 0x100 | 0x101 | 0x102 | 0x103 |
|---|---|---|---|---|
| Big-endian | 12 | 34 | 56 | 78 |
| Little-endian | 78 | 56 | 34 | 12 |

```mermaid
flowchart LR
    subgraph LE["Little-endian"]
        A0["0x100: 78"] --> A1["0x101: 56"] --> A2["0x102: 34"] --> A3["0x103: 12"]
    end
```

| Arquitetura | Ordem |
|---|---|
| x86 / x86-64 | Little |
| RISC-V | Little |
| ARM | Bi-endian (normalmente little) |
| Protocolos de rede (TCP/IP) | Big ("network byte order") |

## Exemplo resolvido
Memória em little-endian: `0x200: 2A`, `0x201: 01`, `0x202: 00`, `0x203: 00`.
Lendo uma word em `0x200`: $\text{0x0000012A} = 1\cdot256 + 42 = 298$.

Em C, `htons`/`htonl` convertem para a ordem de rede; em Python, `int.from_bytes(b, "little")`.

## Erros comuns
> [!warning] Cuidado
> - Achar que endianness afeta bits dentro do byte: afeta só a **ordem dos bytes**.
> - Ler dumps hexadecimais little-endian "de trás para frente" sem perceber.
> - Esquecer a conversão ao trocar dados entre máquinas ou ao ler arquivos binários.

## Dicas de prova
> [!question] Como cai
> Dado um dump de memória e a ordem, reconstruir o valor da palavra.

## Resumo
Big: MSB no menor endereço. Little: LSB no menor endereço. x86 e RISC-V são little-endian.

↩ [[MOC 02 - Representação de Dados]] · Próxima pasta: [[MOC 03 - Lógica Digital]]
