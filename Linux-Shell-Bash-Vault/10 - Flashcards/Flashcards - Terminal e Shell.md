---
titulo: "Flashcards - Terminal e Shell"
aliases:
  - "Flashcards Terminal e Shell"
tags:
  - "linuxshellbash"
  - "flashcards"
  - "terminal"
tipo: "revisao"
nivel: "iniciante"
relacionados:
  - "[[MOC 02 - Terminal e Shell]]"
  - "[[MOC 10 - Flashcards]]"
  - "[[Exercícios - Terminal e Shell - Linux Shell Bash]]"
  - "[[Cheat Sheet - Atalhos]]"
---

# Flashcards - Terminal e Shell

## Objetivo
Revisar terminal, shells, globbing, redirecionamento, pipes, variáveis de ambiente, `PATH`, aliases e histórico.

## Conceito
Cartões no formato `pergunta::resposta` (plugin **Spaced Repetition**). Conteúdo de origem: [[MOC 02 - Terminal e Shell]].

## Sintaxe / Exemplos comentados

#flashcards

Qual a diferença entre terminal e shell?::O terminal exibe o texto e envia as teclas; o shell interpreta e executa os comandos.
O que o shell faz com `*.txt` antes de executar `ls *.txt`?::Expande o padrão para a lista de arquivos; o `ls` recebe os nomes já expandidos.
`$SHELL` mostra o shell em uso?::Não: mostra o shell de login. Para o shell atual use `ps -p $$ -o comm=`.
Para onde costuma apontar `/bin/sh` em Debian e Ubuntu?::Para o Dash.
Qual comando diz se um nome é alias, builtin, função ou programa?::`type nome`
Qual é a forma portátil de testar se um comando existe em scripts?::`command -v nome`
Onde está a documentação do formato do arquivo `/etc/fstab`?::`man 5 fstab`
Como obter a ajuda de um builtin do Bash?::`help comando`
Qual curinga casa exatamente um caractere?::`?`
O que `[!a]*` casa?::Nomes que não começam com `a`.
O `*` casa arquivos ocultos?::Não, a menos que `shopt -s dotglob` esteja ativo.
O que faz `shopt -s nullglob`?::Padrões sem correspondência viram lista vazia, em vez de ficarem literais.
O que são os descritores 0, 1 e 2?::stdin, stdout e stderr.
Qual a diferença entre `cmd > f 2>&1` e `cmd 2>&1 > f`?::No primeiro, stdout e stderr vão para `f`; no segundo, o stderr vai para onde o stdout apontava antes (a tela).
Qual operador anexa a saída a um arquivo?::`>>`
Como descartar as mensagens de erro de um comando?::`2>/dev/null`
Qual atalho do Bash redireciona stdout e stderr para o mesmo arquivo?::`&>` (Bash e Zsh; não é POSIX).
O que faz o operador `|`?::Liga o stdout de um comando ao stdin do próximo.
Para que serve o `tee`?::Copia o stdin para o stdout e para um ou mais arquivos.
Qual a diferença entre variável de shell e variável de ambiente?::A de ambiente foi exportada com `export` e é herdada pelos processos filhos.
Onde colocar `export PATH=...` e onde colocar aliases?::`PATH` em `~/.profile`; aliases em `~/.bashrc`.
Por que nunca incluir `.` no `PATH`?::Um executável malicioso no diretório atual poderia substituir comandos comuns.
Um alias aceita argumentos posicionais (`$1`)?::Não; para isso use uma função.
O que faz `sudo !!`?::Repete o último comando com `sudo` na frente.
Qual atalho busca no histórico de trás para frente?::`Ctrl+R`
Como executar um comando ignorando um alias?::`\comando` ou `command comando`.
Como recarregar o `~/.bashrc` sem abrir outro terminal?::`source ~/.bashrc`

## Armadilhas comuns
- Confundir globbing com expressões regulares (`*` significa coisas diferentes).
- Esquecer que a ordem dos redirecionamentos importa.
- Achar que `export` persiste depois de fechar o terminal.

## Exercícios

1. Crie dois cartões sobre `history` (um sobre `!!` e outro sobre `HISTCONTROL`).
2. Qual cartão acima você erra mais? Escreva uma versão com um exemplo concreto.

> [!tip]- Gabarito
> 1. Exemplo: `O que faz !!?::Repete o último comando.` e `O que faz HISTCONTROL=ignoreboth?::Ignora duplicatas e comandos iniciados por espaço.`
> 2. Resposta pessoal; exemplos concretos ajudam a memorizar.

## Veja também
- [[MOC 02 - Terminal e Shell]]
- [[Exercícios - Terminal e Shell - Linux Shell Bash]]
- [[Cheat Sheet - Atalhos]]
- [[MOC 10 - Flashcards]]
