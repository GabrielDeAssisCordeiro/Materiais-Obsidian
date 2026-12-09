---
titulo: "Exercícios - Bash Fundamentos - Linux Shell Bash"
aliases:
  - "Exercícios Bash Fundamentos"
tags:
  - "linuxshellbash"
  - "exercicios"
  - "scripting"
tipo: "exercicio"
nivel: "intermediario"
relacionados:
  - "[[MOC 04 - Bash Fundamentos]]"
  - "[[MOC 07 - Exercícios]]"
  - "[[Exercícios - Bash Avançado - Linux Shell Bash]]"
  - "[[Exercícios - Processamento de Texto - Linux Shell Bash]]"
  - "[[Flashcards - Bash Fundamentos]]"
---

# Exercícios - Bash Fundamentos - Linux Shell Bash

## Objetivo
Praticar variáveis, quoting, expansões, testes, laços, funções, arrays e leitura de entrada em scripts Bash.

## Conceito
Revise antes: [[Variáveis - Linux Shell Bash]], [[Aspas e quoting]], [[Expansão de parâmetros]], [[Aritmética, substituição de comandos e chaves]], [[Testes com test e colchetes]], [[if e case]], [[Laços for while e until]], [[Funções - Linux Shell Bash]], [[Arrays - Linux Shell Bash]] e [[read e leitura de arquivos]].

## Sintaxe / Exemplos comentados

### Preparação do laboratório
```bash
mkdir -p /tmp/lab-linux/ex-bash && cd /tmp/lab-linux/ex-bash || exit 1
printf 'primeira\n  segunda com espaços  \nterceira\n' > entrada.txt
```
Escreva cada solução em um arquivo `.sh` com shebang `#!/usr/bin/env bash`, torne-o executável e execute com `./arquivo.sh`.

## Armadilhas comuns
- Esquecer aspas em `"$var"` e `"$@"`.
- Espaços ao redor do `=` em atribuições.
- Usar `[ ]` com variáveis não protegidas por aspas.

## Exercícios

### Exercício 1 — Variáveis, quoting e expansões (básico)
Dado `p="/var/log/nginx/access.log.gz"`:
a) Extraia o nome do arquivo, o diretório, a última extensão e o caminho **sem** a última extensão, usando apenas expansão de parâmetros.
b) Imprima o valor de `$usuario` ou `visitante` se estiver vazia ou indefinida.
c) Explique o erro de `arq="meu arquivo.txt"; ls -l $arq` e corrija.
d) Imprima o dobro de 21 e a data de hoje em `AAAA-MM-DD` usando aritmética e substituição de comandos.

> [!tip]- Gabarito
> a) `${p##*/}` → `access.log.gz`; `${p%/*}` → `/var/log/nginx`; `${p##*.}` → `gz`; `${p%.*}` → `/var/log/nginx/access.log`.
> b) `echo "${usuario:-visitante}"`
> c) Sem aspas, o valor é dividido em duas palavras (`meu` e `arquivo.txt`). Correto: `ls -l "$arq"`.
> d) `echo $((21 * 2))` e `echo "$(date +%F)"`.

### Exercício 2 — Testes, if e case (básico a intermediário)
Escreva `classifica.sh` que receba **um** argumento e:
a) Se faltar o argumento, mostre o uso em stderr e saia com código 64.
b) Diga se o argumento é um arquivo, um diretório ou "outra coisa" (inexistente).
c) Se for um número inteiro (mesmo que não seja um caminho), diga se é par ou ímpar.
d) Use `case` para classificar a extensão (`txt|md` → texto; `jpg|png` → imagem; outra → desconhecida).

> [!tip]- Gabarito
> ```bash
> #!/usr/bin/env bash
> (( $# == 1 )) || { echo "uso: $0 ARGUMENTO" >&2; exit 64; }
> arg=$1
>
> if   [[ -f $arg ]]; then echo "arquivo"
> elif [[ -d $arg ]]; then echo "diretório"
> else                     echo "outra coisa"
> fi
>
> if [[ $arg =~ ^-?[0-9]+$ ]]; then
>   (( arg % 2 == 0 )) && echo "par" || echo "ímpar"
> fi
>
> case "${arg##*.}" in
>   txt|md)  echo "texto" ;;
>   jpg|png) echo "imagem" ;;
>   *)       echo "desconhecida" ;;
> esac
> ```
> Observação: sem ponto no nome, `${arg##*.}` devolve o próprio nome e cai no caso `*`.

### Exercício 3 — Laços e aritmética (intermediário)
a) Some os inteiros de 1 a 100 com um laço.
b) Imprima de 1 a 15 trocando múltiplos de 3 por `Fizz`, de 5 por `Buzz` e de ambos por `FizzBuzz`.
c) Calcule o fatorial de 10 com um laço.
d) Para cada arquivo `.txt` do diretório atual, imprima `nome: N linhas`, protegendo o caso em que não existem arquivos.

> [!tip]- Gabarito
> a) `soma=0; for i in {1..100}; do soma=$((soma + i)); done; echo "$soma"` → 5050.
> b)
> ```bash
> for i in {1..15}; do
>   if   (( i % 15 == 0 )); then echo FizzBuzz
>   elif (( i % 3  == 0 )); then echo Fizz
>   elif (( i % 5  == 0 )); then echo Buzz
>   else echo "$i"
>   fi
> done
> ```
> c) `f=1; for ((i = 2; i <= 10; i++)); do f=$((f * i)); done; echo "$f"` → 3628800.
> d) `shopt -s nullglob; for f in *.txt; do echo "$f: $(wc -l < "$f") linhas"; done`

### Exercício 4 — Funções, arrays e leitura (intermediário a avançado)
a) Escreva `maximo()` que receba números e imprima o maior.
b) Conte as ocorrências de cada palavra da lista `a b a c a b` com um array associativo.
c) Leia `entrada.txt` linha a linha **preservando** os espaços das pontas e imprima cada uma entre colchetes.
d) Carregue as linhas de `entrada.txt` em um array e imprima quantas são e a segunda delas.

> [!tip]- Gabarito
> a)
> ```bash
> maximo() {
>   local m=$1 x
>   shift
>   for x in "$@"; do
>     (( x > m )) && m=$x
>   done
>   echo "$m"
> }
> maximo 3 9 2    # 9
> ```
> b)
> ```bash
> declare -A c
> for w in a b a c a b; do c[$w]=$(( ${c[$w]:-0} + 1 )); done
> for k in "${!c[@]}"; do echo "$k ${c[$k]}"; done | sort    # a 3, b 2, c 1
> ```
> c) `while IFS= read -r l; do echo "[$l]"; done < entrada.txt`
> d) `mapfile -t linhas < entrada.txt; echo "${#linhas[@]}"; echo "${linhas[1]}"` → 3 e `  segunda com espaços  `.

## Veja também
- [[MOC 04 - Bash Fundamentos]]
- [[Exercícios - Processamento de Texto - Linux Shell Bash]]
- [[Exercícios - Bash Avançado - Linux Shell Bash]]
- [[Flashcards - Bash Fundamentos]]
- [[MOC 07 - Exercícios]]
