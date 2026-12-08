---
titulo: "Laços: for, while e until"
aliases: []
tags:
  - "linuxshellbash"
  - "scripting"
tipo: "conceito"
nivel: "iniciante"
relacionados:
  - "[[if e case]]"
  - "[[read e leitura de arquivos]]"
  - "[[MOC 04 - Bash Fundamentos]]"
---

# Laços: for, while e until

## Objetivo
Repetir ações sobre listas, arquivos e condições com `for`, `while` e `until`, e controlar o fluxo com `break` e `continue`.

## Conceito
| Laço | Roda enquanto… |
|---|---|
| `for x in lista` | houver itens na lista |
| `for ((i=0; i<n; i++))` | a condição aritmética for verdadeira (Bash/Zsh/ksh; **não POSIX**) |
| `while comando` | o comando retornar sucesso (0) |
| `until comando` | o comando retornar falha (≠ 0) |

- `break [n]` sai do laço (ou de `n` níveis); `continue [n]` pula para a próxima iteração.
- O laço inteiro é um comando: pode receber redirecionamento (`done < arquivo`) ou ser parte de um pipeline.

## Sintaxe / Exemplos comentados

```bash
#!/usr/bin/env bash

# for sobre uma lista
for fruta in maçã banana uva; do
  echo "Fruta: $fruta"
done

# for sobre arquivos (globbing: seguro com espaços nos nomes)
mkdir -p /tmp/lab-linux/lacos && cd /tmp/lab-linux/lacos || exit 1
touch "um.txt" "dois.txt" "tem espaco.txt"
for f in *.txt; do
  [ -e "$f" ] || continue            # protege caso não haja correspondência
  echo "Arquivo: $f"
done

# for com intervalo
for i in {1..5}; do echo "i=$i"; done
for i in $(seq 1 3); do echo "seq=$i"; done

# for aritmético (estilo C)
for ((i = 0; i < 3; i++)); do echo "c-style: $i"; done

# for sobre os argumentos do script/função
for arg in "$@"; do echo "arg: $arg"; done
for arg; do echo "arg (forma curta): $arg"; done    # sem "in" itera sobre "$@"

# while
contador=1
while [ "$contador" -le 3 ]; do
  echo "contador=$contador"
  contador=$((contador + 1))
done

# until
n=3
until [ "$n" -eq 0 ]; do
  echo "regressiva: $n"
  n=$((n - 1))
done

# Laço infinito com saída controlada
while true; do
  read -r -p "Digite 'sair': " cmd
  [ "$cmd" = "sair" ] && break
done

# break e continue
for i in {1..10}; do
  (( i % 2 == 0 )) && continue      # pula pares
  (( i > 7 )) && break              # sai quando i > 7
  echo "ímpar: $i"
done
```

### Aguardando uma condição (polling)
```bash
tentativas=0
until [ -f /tmp/lab-linux/pronto ] || [ "$tentativas" -ge 5 ]; do
  echo "aguardando... ($tentativas)"
  sleep 1
  tentativas=$((tentativas + 1))
done
```

### Laços aninhados e `break 2`
```bash
for i in 1 2 3; do
  for j in a b c; do
    [ "$i$j" = "2b" ] && break 2    # sai dos dois laços
    echo "$i$j"
  done
done
```

> [!example] Tabuada
> ```bash
> n=7
> for i in {1..10}; do
>   printf '%d x %2d = %3d\n' "$n" "$i" $((n * i))
> done
> ```

> [!tip] Como iterar sobre linhas de arquivo
> Use `while IFS= read -r linha; do ...; done < arquivo`. Veja [[read e leitura de arquivos]]. **Não** use `for linha in $(cat arquivo)`.

## Armadilhas comuns
- **`for f in $(ls)`:** divide por espaços e interpreta globs; use `for f in *` ou `find ... -print0 | while IFS= read -r -d '' f`.
- **Glob sem correspondência:** o literal `*.txt` entra no laço; proteja com `[ -e "$f" ] || continue` ou `shopt -s nullglob`.
- **`{1..$n}`:** não expande variáveis; use `seq` ou o laço aritmético.
- **Laço em pipeline roda em subshell:** variáveis alteradas dentro são perdidas (`cmd | while ...`). Use `done < <(cmd)` (Bash) ou redirecione de arquivo.
- **`for ((...))` e `{1..5}`** não existem no POSIX `sh` / Dash.
- **Comando que lê o stdin dentro do laço** (`ssh`, `ffmpeg`, `read`) pode consumir a entrada do `while read`; use `< /dev/null` no comando ou outro descritor.
- **Laços infinitos acidentais:** esquecer de atualizar a variável da condição.

## Exercícios

1. Escreva um laço que imprima os números pares de 2 a 10.
2. Percorra todos os arquivos `.txt` de um diretório e imprima o número de linhas de cada um.
3. Qual é a diferença entre `while` e `until`?
4. Escreva um laço que espere até 5 segundos pela existência de um arquivo.

> [!tip]- Gabarito
> 1. `for ((i=2; i<=10; i+=2)); do echo "$i"; done` (ou `for i in {2..10..2}`).
> 2. `for f in *.txt; do [ -e "$f" ] || continue; echo "$f: $(wc -l < "$f")"; done`
> 3. `while` repete enquanto o comando tem sucesso; `until`, enquanto falha.
> 4. `t=0; until [ -f arq ] || [ "$t" -ge 5 ]; do sleep 1; t=$((t+1)); done`

## Veja também
- [[if e case]]
- [[read e leitura de arquivos]]
- [[Arrays - Linux Shell Bash]]
- [[Aritmética, substituição de comandos e chaves]]
- [[MOC 04 - Bash Fundamentos]]
