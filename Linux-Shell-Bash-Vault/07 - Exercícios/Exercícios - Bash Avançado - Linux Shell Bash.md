---
titulo: "Exercícios - Bash Avançado - Linux Shell Bash"
aliases:
  - "Exercícios Bash Avançado"
tags:
  - "linuxshellbash"
  - "exercicios"
  - "scripting"
tipo: "exercicio"
nivel: "avancado"
relacionados:
  - "[[MOC 05 - Bash Avançado]]"
  - "[[MOC 07 - Exercícios]]"
  - "[[Exercícios - Administração - Linux Shell Bash]]"
  - "[[Padrões de scripts robustos]]"
  - "[[Exercícios - Bash Fundamentos - Linux Shell Bash]]"
  - "[[Flashcards - Bash Avançado]]"
---

# Exercícios - Bash Avançado - Linux Shell Bash

## Objetivo
Praticar `getopts`, `trap`, here-docs, substituição de processos, subshells, modo estrito e revisão de scripts com problemas.

## Conceito
Revise antes: [[Parâmetros posicionais e shift]], [[getopts]], [[Here-docs e here-strings]], [[Substituição de processos]], [[Subshells e escopo]], [[trap e limpeza]], [[set -euo pipefail]], [[Depuração de scripts]], [[shellcheck]] e [[Padrões de scripts robustos]].

## Sintaxe / Exemplos comentados

### Preparação do laboratório
```bash
mkdir -p /tmp/lab-linux/ex-avancado && cd /tmp/lab-linux/ex-avancado || exit 1
```

## Armadilhas comuns
- Confiar em `set -e` sem conhecer as exceções.
- Esquecer `shift $((OPTIND - 1))` após o `getopts`.
- Usar aspas duplas em `trap` e expandir variáveis cedo demais.

## Exercícios

### Exercício 1 — getopts (intermediário)
Escreva `lista.sh` com as opções `-a` (inclui ocultos), `-l` (formato longo) e `-d DIR` (diretório; padrão `.`), com ajuda `-h`, erro para opção inválida (código 64) e validação de que `DIR` existe (código 66).

> [!tip]- Gabarito
> ```bash
> #!/usr/bin/env bash
> set -euo pipefail
> usage() { echo "uso: ${0##*/} [-a] [-l] [-d DIR] [-h]"; }
> opcoes=() ; dir=.
> while getopts ':ald:h' o; do
>   case $o in
>     a) opcoes+=(-A) ;;
>     l) opcoes+=(-l) ;;
>     d) dir=$OPTARG ;;
>     h) usage; exit 0 ;;
>     :) echo "falta o valor de -$OPTARG" >&2; exit 64 ;;
>     \?) echo "opção inválida: -$OPTARG" >&2; usage >&2; exit 64 ;;
>   esac
> done
> shift $((OPTIND - 1))
> [[ -d $dir ]] || { echo "diretório inexistente: $dir" >&2; exit 66; }
> ls "${opcoes[@]+"${opcoes[@]}"}" -- "$dir"
> ```
> Teste: `./lista.sh -al -d /tmp`, `./lista.sh -x` (64) e `./lista.sh -d /nao` (66).

### Exercício 2 — trap e limpeza (intermediário)
Escreva `temp.sh` que crie um diretório temporário com `mktemp -d`, imprima o caminho, grave um arquivo nele, espere 30 segundos e **sempre** remova o diretório ao sair (fim normal, `Ctrl+C` ou `kill`). Em seguida, confirme que o diretório sumiu.

> [!tip]- Gabarito
> ```bash
> #!/usr/bin/env bash
> set -euo pipefail
> tmpdir=$(mktemp -d)
> cleanup() { rm -rf -- "$tmpdir"; echo "limpeza feita" >&2; }
> trap cleanup EXIT
> trap 'exit 130' INT
> trap 'exit 143' TERM
>
> echo "temporário: $tmpdir"
> echo dados > "$tmpdir/arquivo.txt"
> sleep 30
> ```
> Teste: execute, pressione `Ctrl+C` e confira com `ls` (o caminho impresso não deve mais existir). Em outro terminal, `kill <PID>` produz o mesmo resultado. Um `kill -9` **não** executa a limpeza.

### Exercício 3 — here-docs, substituição de processos e subshells (avançado)
a) Gere `app.env` com um here-doc **sem** expansão (literal) contendo `CAMINHO=$HOME/app`, e outro arquivo `info.txt` com um here-doc **com** expansão que mostre seu usuário.
b) Use substituição de processos para listar as linhas **comuns** a duas listas desordenadas.
c) Preveja a saída (sem executar) e depois confira:
```bash
x=1; ( x=2 ); echo "A:$x"
{ x=3; }; echo "B:$x"
n=0; printf 'a\nb\n' | while read -r _; do n=$((n+1)); done; echo "C:$n"
n=0; while read -r _; do n=$((n+1)); done < <(printf 'a\nb\n'); echo "D:$n"
```

> [!tip]- Gabarito
> a)
> ```bash
> cat > app.env <<'EOF'
> CAMINHO=$HOME/app
> EOF
> cat > info.txt <<EOF
> Usuário: $(whoami)
> EOF
> ```
> `app.env` guarda o texto `$HOME` literalmente; `info.txt` guarda o nome real do usuário.
> b) `comm -12 <(printf '%s\n' c a b | sort) <(printf '%s\n' b c d | sort)` → `b` e `c`.
> c) `A:1`, `B:3`, `C:0` (o `while` do pipeline roda em subshell no Bash padrão), `D:2` (o laço roda no shell atual).

### Exercício 4 — Modo estrito e revisão de código (avançado)
a) Preveja o que cada trecho imprime com `set -e`, `set -u` ou `pipefail` e depois execute em `bash -c`:
```bash
bash -c 'set -e; false || echo x; echo y'
bash -c 'set -e; f() { false; echo dentro; }; if f; then echo ok; fi'
bash -c 'set -u; echo "${nao_definida:-padrao}"'
bash -c 'set -o pipefail; false | true; echo $?'
```
b) Corrija o script abaixo (shebang, aspas, tratamento de erro do `cd`, laço sobre arquivos e proteção do `rm`):
```bash
#!/bin/sh
dir=$1
cd $dir
for f in $(ls *.txt); do
  [[ -f $f ]] && echo $f
done
rm -rf $dir/tmp/*
```

> [!tip]- Gabarito
> a) `x` e `y` (o `false` faz parte de uma lista `||`, então não dispara o `-e`); `dentro` e `ok` (dentro de `if f`, o `-e` fica suspenso na função); `padrao`; `1` (o `pipefail` propaga a falha do primeiro comando).
> b) Uma versão corrigida:
> ```bash
> #!/usr/bin/env bash
> set -euo pipefail
> dir=${1:?uso: $0 DIRETÓRIO}
> cd -- "$dir" || exit 1
> shopt -s nullglob
> for f in *.txt; do
>   [[ -f $f ]] && echo "$f"
> done
> rm -rf -- ./tmp/*
> ```
> Pontos corrigidos: shebang `bash` (por causa do `[[ ]]`), `${1:?}` para exigir o argumento, `cd -- "$dir" || exit 1`, laço com glob em vez de `$(ls)`, aspas em `"$f"` e `rm` **relativo ao diretório atual** (já dentro de `$dir`). No original, o `rm -rf $dir/tmp/*` rodava **depois** do `cd`, então um `dir` relativo apontaria para o lugar errado. O `shellcheck` aponta vários desses problemas.

## Veja também
- [[MOC 05 - Bash Avançado]]
- [[Padrões de scripts robustos]]
- [[Exercícios - Bash Fundamentos - Linux Shell Bash]]
- [[Exercícios - Administração - Linux Shell Bash]]
- [[Flashcards - Bash Avançado]]
- [[MOC 07 - Exercícios]]
