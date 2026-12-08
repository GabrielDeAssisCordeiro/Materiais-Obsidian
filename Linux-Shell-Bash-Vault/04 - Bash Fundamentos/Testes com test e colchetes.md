---
titulo: "Testes com test, [ ] e [[ ]]"
aliases: []
tags:
  - "linuxshellbash"
  - "scripting"
tipo: "conceito"
nivel: "iniciante"
relacionados:
  - "[[if e case]]"
  - "[[Aspas e quoting]]"
  - "[[MOC 04 - Bash Fundamentos]]"
---

# Testes com test, [ ] e [[ ]]

## Objetivo
Escrever condições corretas com `test`, `[ ]`, `[[ ]]` e `(( ))`, conhecendo as diferenças de portabilidade.

## Conceito
Condições em scripts são **comandos** cujo **código de saída** decide o fluxo (`0` = verdadeiro, ≠ 0 = falso). Há quatro ferramentas principais:

| Forma | Natureza | Portabilidade |
|---|---|---|
| `test expr` / `[ expr ]` | Comando (builtin; também existe `/usr/bin/[`) | POSIX |
| `[[ expr ]]` | Palavra-chave do shell, com sintaxe própria | Bash, Zsh, ksh (**não** POSIX) |
| `(( expr ))` | Aritmética | Bash, Zsh, ksh |
| qualquer comando | `if grep -q x arq` | Universal |

> [!warning] `[` é um comando
> `[ -f "$f" ]` precisa de **espaços** depois de `[` e antes de `]`, pois `[` é um programa e `]` é seu último argumento. `[-f "$f"]` gera "command not found".

### Testes de arquivo
| Teste | Verdadeiro se… |
|---|---|
| `-e f` | existe |
| `-f f` | é arquivo regular |
| `-d f` | é diretório |
| `-L f` | é link simbólico |
| `-r`, `-w`, `-x f` | tem permissão de leitura/escrita/execução |
| `-s f` | existe e **não** está vazio |
| `f1 -nt f2` / `-ot` | mais novo / mais antigo (Bash) |

### Testes de texto
| Teste | Verdadeiro se… |
|---|---|
| `-z s` | `s` é vazia |
| `-n s` | `s` **não** é vazia |
| `a = b` | iguais (POSIX; no `[[ ]]` aceita também `==`) |
| `a != b` | diferentes |
| `[[ a < b ]]` | ordem lexicográfica (em `[ ]`, `<` exige escape `\<`) |

### Testes numéricos (em `[ ]`)
`-eq` (=), `-ne` (≠), `-lt` (<), `-le` (≤), `-gt` (>), `-ge` (≥).

### Recursos exclusivos do `[[ ]]`
- **Sem divisão de palavras nem globbing** nas variáveis (menos aspas necessárias).
- **Casamento de padrões:** `[[ $x == a* ]]`.
- **Regex:** `[[ $x =~ ^[0-9]+$ ]]`; os grupos ficam em `BASH_REMATCH`.
- **Operadores lógicos internos:** `&&`, `||`, `!`, parênteses.

## Sintaxe / Exemplos comentados

```bash
#!/usr/bin/env bash
arq=/etc/passwd
n=7
nome="Ana"

[ -f "$arq" ]   && echo "é arquivo"
[ -d /tmp ]     && echo "/tmp é diretório"
[ -z "$vazia" ] && echo "variável vazia/indefinida"
[ -n "$nome" ]  && echo "nome preenchido"

[ "$nome" = "Ana" ] && echo "é Ana"            # POSIX: um "="
[ "$n" -gt 5 ]  && echo "n > 5"
[ "$n" -ge 1 ] && [ "$n" -le 10 ] && echo "n entre 1 e 10"   # E lógico com dois testes

# [[ ]]
[[ $nome == A* ]]        && echo "começa com A"        # glob
[[ $nome == "A*" ]]      || echo "literal, não casa"
[[ $n =~ ^[0-9]+$ ]]     && echo "n é inteiro"         # regex
[[ -f $arq && -r $arq ]] && echo "arquivo legível"     # && dentro dos colchetes
[[ $nome == Ana || $nome == Bia ]] && echo "ana ou bia"

# Capturando grupos da regex
if [[ "2026-11-18" =~ ^([0-9]{4})-([0-9]{2})-([0-9]{2})$ ]]; then
  echo "ano=${BASH_REMATCH[1]} mês=${BASH_REMATCH[2]} dia=${BASH_REMATCH[3]}"
fi

# Aritmética
(( n > 5 )) && echo "n > 5"
(( n % 2 == 0 )) || echo "n é ímpar"

# Negação
[ ! -e /tmp/nao-existe ] && echo "não existe"
```

> [!example] Validando entrada
> ```bash
> read -r -p "Idade: " idade
> if [[ ! $idade =~ ^[0-9]+$ ]]; then
>   echo "erro: informe um número" >&2
>   exit 1
> fi
> ```

## Armadilhas comuns
- **Variável sem aspas em `[ ]`:** `[ $x = a ]` com `x` vazio vira `[ = a ]` (erro: "unary operator expected"). Use `[ "$x" = a ]` ou `[[ $x = a ]]`.
- **`==` em `[ ]`** funciona no Bash, mas não é POSIX; use `=`.
- **`-eq` para texto e `=` para números:** `[ 10 = 10.0 ]` compara texto; para números use `-eq` ou `(( ))`.
- **`-a` e `-o` dentro de `[ ]`:** ambíguos e obsoletos; use `[ a ] && [ b ]`.
- **`<` e `>` em `[ ]`** são redirecionamentos se não escapados; no `[[ ]]` comparam texto. Para números use `-lt`/`-gt` ou `(( ))`.
- **`[[ ]]` em `#!/bin/sh`** falha em Dash.
- **Aspas no lado direito de `=~`** transformam a regex em texto literal; guarde a regex em uma variável.
- **`[ -n $x ]` sem aspas** é sempre verdadeiro quando `x` está vazia (vira `[ -n ]`).

## Exercícios

1. Escreva um teste que verifique se `/etc/hosts` existe e é legível.
2. Verifique se uma variável contém apenas dígitos.
3. Por que `[ $x = "a" ]` falha quando `x` está vazia?
4. Qual é a diferença entre `[ "$a" -eq "$b" ]` e `[ "$a" = "$b" ]`?

> [!tip]- Gabarito
> 1. `[[ -f /etc/hosts && -r /etc/hosts ]]` (ou `[ -f ... ] && [ -r ... ]`).
> 2. `[[ $v =~ ^[0-9]+$ ]]`.
> 3. Sem aspas, o teste vira `[ = a ]`; use `[ "$x" = a ]`.
> 4. O primeiro compara **números**; o segundo compara **texto**.

## Veja também
- [[if e case]]
- [[Aspas e quoting]]
- [[Códigos de saída]]
- [[Expressões regulares BRE e ERE]]
- [[MOC 04 - Bash Fundamentos]]
