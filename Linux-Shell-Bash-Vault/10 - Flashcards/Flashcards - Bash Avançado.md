---
titulo: "Flashcards - Bash Avançado"
aliases:
  - "Flashcards Bash Avançado"
tags:
  - "linuxshellbash"
  - "flashcards"
  - "scripting"
tipo: "revisao"
nivel: "avancado"
relacionados:
  - "[[MOC 05 - Bash Avançado]]"
  - "[[MOC 10 - Flashcards]]"
  - "[[Exercícios - Bash Avançado - Linux Shell Bash]]"
  - "[[Cheat Sheet - Bash]]"
---

# Flashcards - Bash Avançado

## Objetivo
Revisar argumentos, `getopts`, here-docs, subshells, `trap`, modo estrito, depuração, portabilidade e segurança.

## Conceito
Cartões no formato `pergunta::resposta` (plugin **Spaced Repetition**). Conteúdo de origem: [[MOC 05 - Bash Avançado]].

## Sintaxe / Exemplos comentados

#flashcards

O que faz `shift`?::Descarta o primeiro parâmetro posicional e renumera os demais.
O que marca o argumento `--`?::O fim das opções: o que vem depois é argumento, mesmo que comece com `-`.
O que significa o `:` inicial em `getopts ':ab:'`?::Modo silencioso: o script trata os erros em vez do shell.
O que significa `b:` em `getopts`?::A opção `-b` exige um argumento, disponível em `OPTARG`.
O que fazer depois do laço `getopts`?::`shift $((OPTIND - 1))`
O `getopts` suporta opções longas (`--long`)?::Não.
Qual a diferença entre `<<'EOF'` e `<<EOF`?::Com aspas o texto é literal; sem aspas há expansão de variáveis e comandos.
O que faz `<<-EOF`?::Remove TABs (não espaços) do início das linhas do here-doc.
O que é `<<<`?::Here-string: envia uma string ao stdin (Bash e Zsh; não é POSIX).
O que faz `<(cmd)`?::Substituição de processos: a saída do comando vira um "arquivo" para leitura.
Por que `cmd | while read ...` perde as variáveis?::O laço roda em um subshell.
Como evitar isso?::`while read ...; done < <(cmd)` ou `shopt -s lastpipe` em scripts.
Qual a diferença entre `( )` e `{ }`?::`( )` cria um subshell; `{ }` apenas agrupa no shell atual.
Qual a diferença entre `$$` e `$BASHPID`?::`$$` é o PID do shell original; `$BASHPID` é o PID do processo atual (muda em subshells).
O que faz `trap '...' EXIT`?::Executa o comando quando o script termina por qualquer saída normal.
Por que usar aspas simples no comando do `trap`?::Para expandir as variáveis só quando o trap disparar, não na definição.
Qual sinal não pode ser capturado?::SIGKILL (e SIGSTOP).
O que representam os códigos 130 e 143?::128+2 (SIGINT) e 128+15 (SIGTERM).
O que faz `set -e`?::Encerra no primeiro comando simples com status diferente de zero, com várias exceções.
O que faz `set -u`?::Trata variável indefinida como erro.
O que faz `set -o pipefail`?::Faz o pipeline falhar se qualquer etapa falhar.
Em que casos o `set -e` não age?::Em condições de `if`/`while`, em listas `&&`/`||` (exceto a última parte) e em funções chamadas em contexto condicional.
Por que `local x=$(cmd)` é problemático?::O status do `local` mascara o de `cmd`; declare e atribua em linhas separadas.
O que faz `set -x`?::Mostra cada comando depois de expandido (rastreamento).
Qual ferramenta faz análise estática de scripts shell?::ShellCheck (`shellcheck`).
Qual shebang é mais portátil para Bash?::`#!/usr/bin/env bash`
O que o Bash 3.2 do macOS não tem?::Arrays associativos, `mapfile` e `${v^^}`.
Como criar um arquivo temporário de forma segura?::`mktemp` (ou `mktemp -d`), removendo-o com `trap` na saída.
Como evitar duas execuções simultâneas de um script?::Com `flock` (ou `mkdir` atômico).
Por que evitar `eval`?::Ele executa texto como código, o que abre espaço para injeção de comandos.

## Armadilhas comuns
- Tratar `set -euo pipefail` como garantia total.
- Usar aspas duplas no `trap` e expandir variáveis cedo demais.
- Esquecer `shift $((OPTIND - 1))`.

## Exercícios

1. Escreva um cartão sobre `PS4` e outro sobre `BASH_COMMAND`.
2. Escreva um cartão que compare `exit` e `return`.

> [!tip]- Gabarito
> 1. Exemplo: `Para que serve PS4?::É o prefixo das linhas do xtrace (set -x); pode incluir arquivo, linha e função.` e `O que é BASH_COMMAND?::O comando em execução; útil em traps como ERR.`
> 2. `O que difere exit de return?::exit encerra o script; return encerra apenas a função (ou o arquivo carregado com source).`

## Veja também
- [[MOC 05 - Bash Avançado]]
- [[Exercícios - Bash Avançado - Linux Shell Bash]]
- [[Cheat Sheet - Bash]]
- [[MOC 10 - Flashcards]]
