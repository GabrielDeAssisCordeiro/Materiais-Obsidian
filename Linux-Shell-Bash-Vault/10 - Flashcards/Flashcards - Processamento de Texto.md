---
titulo: "Flashcards - Processamento de Texto"
aliases:
  - "Flashcards Processamento de Texto"
tags:
  - "linuxshellbash"
  - "flashcards"
  - "texto"
tipo: "revisao"
nivel: "intermediario"
relacionados:
  - "[[MOC 03 - Processamento de Texto]]"
  - "[[MOC 10 - Flashcards]]"
  - "[[Exercícios - Processamento de Texto - Linux Shell Bash]]"
  - "[[Cheat Sheet - grep, sed e awk]]"
---

# Flashcards - Processamento de Texto

## Objetivo
Revisar `cut`, `sort`, `uniq`, `tr`, `wc`, `tee`, `grep`, regex, `sed`, `awk`, `find` e `xargs`.

## Conceito
Cartões no formato `pergunta::resposta` (plugin **Spaced Repetition**). Conteúdo de origem: [[MOC 03 - Processamento de Texto]].

## Sintaxe / Exemplos comentados

#flashcards

O que faz `cut -d: -f1,7 /etc/passwd`?::Mostra os campos 1 e 7, usando `:` como delimitador.
Por que usar `sort` antes de `uniq`?::O `uniq` só remove duplicatas adjacentes.
Qual é o pipeline clássico de ranking de frequências?::`sort | uniq -c | sort -rn`
Como ordenar numericamente pelo terceiro campo de um CSV?::`sort -t, -k3,3n`
O que ordena `sort -h`?::Tamanhos legíveis, como 1K, 2M e 3G.
O que faz `tr -d '\r'`?::Remove retornos de carro (converte finais de linha CRLF em LF).
Qual a diferença entre `wc -l < arq` e `wc -l arq`?::O primeiro imprime apenas o número; o segundo inclui o nome do arquivo.
O que faz `tail -n +2`?::Imprime a partir da linha 2 (pula o cabeçalho).
Qual a vantagem de `tail -F` sobre `tail -f`?::Reabre o arquivo depois de uma rotação de logs.
Qual é o dialeto de regex padrão do `grep`?::BRE; use `-E` para ERE, `-F` para texto fixo e `-P` para PCRE (GNU).
Qual é o código de saída do `grep` quando nada casa?::1 (2 em caso de erro).
O que faz `grep -o`?::Imprime apenas o trecho que casou.
O que faz `grep -v`?::Inverte a seleção: mostra as linhas que não casam.
O que `grep -c` conta?::Linhas que casam (não ocorrências).
Em BRE, o `+` é um operador?::Não, é literal; use `\+` (GNU) ou `grep -E`.
O que significa `.*` em uma regex?::Zero ou mais de qualquer caractere (guloso).
O que faz `sed 's/a/b/g'`?::Substitui todas as ocorrências de `a` por `b` em cada linha.
O que faz `sed -n '2,3p'`?::Imprime apenas as linhas 2 e 3.
O que faz `sed -i.bak`?::Edita o arquivo no lugar guardando um backup `.bak` (GNU; no BSD é `-i .bak`).
Como remover linhas vazias com `sed`?::`sed '/^$/d'`
O que imprime `awk '{print $NF}'`?::O último campo de cada linha.
O que são `NR` e `NF` no awk?::`NR` é o número da linha lida; `NF` é o número de campos da linha.
O que faz `awk -F: '$3>=1000{print $1}' /etc/passwd`?::Lista os usuários com UID maior ou igual a 1000.
O padrão de `find -name` precisa de aspas?::Sim, para o shell não expandi-lo antes do `find`.
Qual a diferença entre `find -exec cmd {} +` e `-exec cmd {} \;`?::O `+` agrupa vários arquivos por execução; o `\;` executa uma vez por arquivo.
Para que serve `find ... -print0 | xargs -0`?::Passar nomes separados por byte nulo, o que é seguro com espaços e quebras de linha.
Como evitar que `ps aux | grep sshd` mostre o próprio grep?::`grep '[s]shd'` ou `pgrep -a sshd`.

## Armadilhas comuns
- Esquecer o cabeçalho em CSV (use `tail -n +2` ou `NR > 1`).
- Usar `uniq` sem ordenar antes.
- Esquecer as aspas simples nos padrões.

## Exercícios

1. Escreva um cartão sobre `grep -r --include`.
2. Crie um cartão cuja pergunta seja uma tarefa ("Como contar linhas únicas de um arquivo?").

> [!tip]- Gabarito
> 1. Exemplo: `Como buscar recursivamente só em arquivos .sh?::grep -r --include='*.sh' padrão dir`.
> 2. Exemplo: `Como contar linhas únicas de um arquivo?::sort -u arquivo | wc -l`.

## Veja também
- [[MOC 03 - Processamento de Texto]]
- [[Exercícios - Processamento de Texto - Linux Shell Bash]]
- [[Cheat Sheet - grep, sed e awk]]
- [[MOC 10 - Flashcards]]
