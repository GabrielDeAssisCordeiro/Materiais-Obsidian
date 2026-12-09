---
titulo: "Flashcards - Bash Fundamentos"
aliases:
  - "Flashcards Bash Fundamentos"
tags:
  - "linuxshellbash"
  - "flashcards"
  - "scripting"
tipo: "revisao"
nivel: "intermediario"
relacionados:
  - "[[MOC 04 - Bash Fundamentos]]"
  - "[[MOC 10 - Flashcards]]"
  - "[[Exercícios - Bash Fundamentos - Linux Shell Bash]]"
  - "[[Cheat Sheet - Bash]]"
---

# Flashcards - Bash Fundamentos

## Objetivo
Revisar variáveis, quoting, expansões, testes, laços, funções, arrays, códigos de saída e leitura de arquivos.

## Conceito
Cartões no formato `pergunta::resposta` (plugin **Spaced Repetition**). Conteúdo de origem: [[MOC 04 - Bash Fundamentos]].

## Sintaxe / Exemplos comentados

#flashcards

Qual é a forma correta de atribuir uma variável?::`x=1`, sem espaços ao redor do `=`.
Por que colocar aspas em `"$var"`?::Evita a divisão de palavras e a expansão de curingas (globbing).
Qual a diferença entre `"$@"` e `"$*"`?::`"$@"` mantém cada argumento separado; `"$*"` junta todos em uma única string.
O que é `$#`?::O número de argumentos.
O que é `$?`?::O código de saída do último comando.
O que é `$$`?::O PID do shell.
O que faz `${v:-x}`?::Usa `x` se `v` estiver vazia ou indefinida.
O que faz `${v:?msg}`?::Aborta com a mensagem se `v` estiver vazia ou indefinida.
O que fazem `${f##*/}` e `${f%/*}`?::Dão o nome do arquivo (como `basename`) e o diretório (como `dirname`).
O que faz `${f%.*}`?::Remove a última extensão.
O que dá `${#v}`?::O comprimento da string.
Quanto é `$((7/2))`?::3 (a divisão é inteira).
`{1..$n}` expande a variável?::Não: as chaves expandem antes das variáveis; use `seq 1 "$n"`.
Qual forma de substituição de comandos é preferida?::`$(cmd)`, que é aninhável e mais legível que as crases.
Qual a diferença entre `[ ]` e `[[ ]]`?::`[ ]` é um comando POSIX; `[[ ]]` é do Bash, sem divisão de palavras e com `=~` e casamento de padrões.
Por que `[ $x = a ]` quebra quando `x` está vazia?::Vira `[ = a ]`; escreva `[ "$x" = a ]`.
Quais são os operadores numéricos de `[ ]`?::`-eq -ne -lt -le -gt -ge`
Para que serve `(( ))`?::Aritmética e comparações numéricas.
O `case` usa regex ou glob?::Glob.
`A && B || C` equivale a if/else?::Não: `C` também roda se `B` falhar.
Como iterar arquivos com segurança?::`for f in *.txt; do ...; done`, usando `"$f"` entre aspas.
Por que evitar `for f in $(ls)`?::Divide por espaços e interpreta curingas.
Como ler um arquivo linha a linha?::`while IFS= read -r l; do ...; done < arquivo`
Por que usar `read -r`?::Para a barra invertida não ser tratada como escape.
O que o `return` de uma função devolve?::Apenas um código de saída (0 a 255); os dados saem pelo stdout.
Para que serve `local`?::Limita a variável ao escopo da função.
Como obter todos os elementos de um array?::`"${arr[@]}"`
Como obter o tamanho de um array?::`${#arr[@]}`
Como declarar um array associativo?::`declare -A nome` (Bash 4+).
O que significam os códigos de saída 126 e 127?::126: sem permissão de execução; 127: comando não encontrado.

## Armadilhas comuns
- Esquecer aspas em variáveis e em `"$@"`.
- Misturar recursos do Bash com `#!/bin/sh`.
- Esquecer que `$10` é `$1` seguido de `0` (use `${10}`).

## Exercícios

1. Crie um cartão sobre `shift` e outro sobre `declare -i`.
2. Reescreva o cartão de `[ ]` × `[[ ]]` como dois cartões (um para cada forma).

> [!tip]- Gabarito
> 1. Exemplo: `O que faz shift?::Descarta o primeiro parâmetro posicional e renumera os demais.` e `O que faz declare -i?::Marca a variável como inteira (avalia aritmética na atribuição).`
> 2. Um cartão sobre a portabilidade de `[ ]` e outro sobre as vantagens de `[[ ]]`.

## Veja também
- [[MOC 04 - Bash Fundamentos]]
- [[Exercícios - Bash Fundamentos - Linux Shell Bash]]
- [[Cheat Sheet - Bash]]
- [[MOC 10 - Flashcards]]
