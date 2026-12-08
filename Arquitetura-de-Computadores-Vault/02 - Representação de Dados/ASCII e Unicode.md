---
titulo: "ASCII e Unicode"
aliases:
  - "ASCII"
  - "UTF-16"
tags:
  - "arquiteturadecomputadores"
  - "representacao-de-dados"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Endianness]]"
  - "[[Sistemas de numeração]]"
  - "[[Operações bit a bit e deslocamentos]]"
  - "[[Unicode e Codificações]]"
---

# ASCII e Unicode

## Definição
- **ASCII**: código de 7 bits (128 símbolos) para o alfabeto inglês, dígitos, pontuação e controle.
- **Unicode**: catálogo universal que atribui um **ponto de código** (`U+XXXX`) a cada caractere.
- **UTF-8 / UTF-16 / UTF-32**: codificações que armazenam pontos de código em bytes.

## Como funciona
Alguns códigos ASCII:

| Caractere | Dec | Hex |
|---|---|---|
| `0` | 48 | 0x30 |
| `A` | 65 | 0x41 |
| `a` | 97 | 0x61 |
| espaço | 32 | 0x20 |
| `\n` | 10 | 0x0A |

Maiúscula ↔ minúscula difere em 1 bit (bit 5, valor 32): `'a' = 'A' | 0x20`; `'A' = 'a' & ~0x20`.

**UTF-8** (tamanho variável, compatível com ASCII):

| Faixa de ponto de código | Bytes | Padrão |
|---|---|---|
| U+0000 – U+007F | 1 | `0xxxxxxx` |
| U+0080 – U+07FF | 2 | `110xxxxx 10xxxxxx` |
| U+0800 – U+FFFF | 3 | `1110xxxx 10xxxxxx 10xxxxxx` |
| U+10000 – U+10FFFF | 4 | `11110xxx 10xxxxxx 10xxxxxx 10xxxxxx` |

## Exemplo resolvido
**Codificar `é` (U+00E9) em UTF-8.**
$\text{0xE9} = 1110\,1001_2$ → faixa de 2 bytes: `110`+`00011` e `10`+`101001` → `11000011 10101001` = **`C3 A9`** ✓.

Outros: `€` (U+20AC) → `E2 82 AC` (3 bytes); `😀` (U+1F600) → `F0 9F 98 80` (4 bytes).

**Dígito → valor:** `'7' - '0' = 55 - 48 = 7`.

## Erros comuns
> [!warning] Cuidado
> - Confundir caractere com byte: em UTF-8, `len("é")` = 1 caractere, mas 2 bytes.
> - Ler arquivo UTF-8 como Latin-1: aparece "Ã©" em vez de "é" (*mojibake*).
> - UTF-16 depende de [[Endianness]] (BOM `FEFF` indica a ordem).

## Dicas de prova
> [!question] Como cai
> "Quantos bytes ocupa a string `"ação"` em UTF-8?" → `a`(1) + `ç`(2) + `ã`(2) + `o`(1) = **6 bytes**.

## Resumo
ASCII = 7 bits; Unicode = pontos de código; UTF-8 = 1 a 4 bytes, compatível com ASCII e sem problema de endianness.

## Veja também

- [[Unicode e Codificações]]

↩ [[MOC 02 - Representação de Dados]] · Próximo: [[Endianness]]
