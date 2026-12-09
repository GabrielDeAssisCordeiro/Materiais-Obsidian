---
titulo: "Exercícios - Terminal e Shell - Linux Shell Bash"
aliases:
  - "Exercícios Terminal e Shell"
tags:
  - "linuxshellbash"
  - "exercicios"
  - "terminal"
tipo: "exercicio"
nivel: "iniciante"
relacionados:
  - "[[MOC 02 - Terminal e Shell]]"
  - "[[MOC 07 - Exercícios]]"
  - "[[Exercícios - Processamento de Texto - Linux Shell Bash]]"
  - "[[Exercícios - Fundamentos Linux - Linux Shell Bash]]"
  - "[[Flashcards - Terminal e Shell]]"
---

# Exercícios - Terminal e Shell - Linux Shell Bash

## Objetivo
Praticar navegação, globbing, redirecionamento, pipes e configuração do ambiente do shell.

## Conceito
Revise antes: [[Navegação e manipulação de arquivos]], [[Globbing]], [[Redirecionamento]], [[Pipes - Linux Shell Bash]], [[Variáveis de ambiente]], [[PATH e execução de comandos]], [[Aliases - Linux Shell Bash]] e [[Histórico e atalhos]].

## Sintaxe / Exemplos comentados

### Preparação do laboratório
```bash
mkdir -p /tmp/lab-linux/ex-term && cd /tmp/lab-linux/ex-term || exit 1
touch a1.txt a2.txt a10.txt b1.log C1.TXT .oculto
ls -A
```

## Armadilhas comuns
- Esquecer aspas em padrões passados a `find` e `grep`.
- Confundir a ordem em `2>&1 > arquivo`.
- Testar `rm` com curingas fora do diretório de laboratório.

## Exercícios

### Exercício 1 — Navegação e manipulação (básico)
a) Crie, com **um** comando, a estrutura `proj/src`, `proj/docs` e `proj/tests`.
b) Crie `proj/docs/leia-me.txt`, copie `proj` para `proj-bkp` preservando atributos e renomeie `proj-bkp` para `proj-copia`.
c) Entre em `proj/src` usando caminho **relativo** e volte ao diretório anterior com um atalho do `cd`.
d) Remova `proj-copia` com confirmação a cada item.

> [!tip]- Gabarito
> a) `mkdir -p proj/{src,docs,tests}`
> b) `touch proj/docs/leia-me.txt && cp -a proj proj-bkp && mv proj-bkp proj-copia`
> c) `cd proj/src` e depois `cd -`.
> d) `rm -ri proj-copia` (confirme com `y`).

### Exercício 2 — Globbing (básico a intermediário)
Usando os arquivos do laboratório (`a1.txt a2.txt a10.txt b1.log C1.TXT .oculto`):
a) Liste somente `a1.txt` e `a2.txt` (um caractere entre `a` e `.txt`).
b) Liste os arquivos cujo nome **não** começa com `a`.
c) Liste os arquivos ocultos (sem `.` e `..`).
d) Com `extglob`, mostre tudo **exceto** os `.txt` (considere só nomes em minúsculas).

> [!tip]- Gabarito
> a) `ls a?.txt`
> b) `ls [!a]*` (mostra `b1.log` e `C1.TXT`).
> c) `ls -d .[!.]*` (ou `ls -A | grep '^\.'`).
> d) `shopt -s extglob; ls !(*.txt)` (sem `.oculto`, que o glob não inclui; `C1.TXT` aparece porque a extensão é maiúscula).

### Exercício 3 — Redirecionamento e pipes (intermediário)
a) Execute `ls /etc /nao-existe` guardando a saída normal em `ok.txt` e o erro em `erro.txt`.
b) Guarde **ambos** no mesmo arquivo `tudo.txt` de forma portátil (que funcione em `sh`).
c) Explique a diferença entre `cmd > f 2>&1` e `cmd 2>&1 > f`.
d) Conte quantos itens há em `/etc` e, ao mesmo tempo, grave a lista em `lista.txt`, usando um único pipeline.

> [!tip]- Gabarito
> a) `ls /etc /nao-existe > ok.txt 2> erro.txt`
> b) `ls /etc /nao-existe > tudo.txt 2>&1`
> c) No primeiro, stdout e stderr vão para `f`. No segundo, o stderr é ligado ao destino **atual** do stdout (a tela) e só depois o stdout vai para `f`; o erro continua na tela.
> d) `ls /etc | tee lista.txt | wc -l`

### Exercício 4 — Ambiente, PATH e produtividade (intermediário)
a) Defina `CURSO=Linux`, prove que um `bash -c` **não** a enxerga e, depois de exportá-la, que enxerga.
b) Crie o script `/tmp/lab-linux/ex-term/bin/ola` (imprime "Olá!"), torne-o executável e faça-o rodar de **qualquer** diretório nesta sessão.
c) Crie um alias `ll` e uma função `mkcd` (cria o diretório e entra nele).
d) Reexecute o último comando com `sudo` na frente (sem redigitar) e explique como buscar no histórico um comando com a palavra `tar`.

> [!tip]- Gabarito
> a) `CURSO=Linux; bash -c 'echo "[$CURSO]"'` → `[]`; `export CURSO; bash -c 'echo "[$CURSO]"'` → `[Linux]`.
> b) `mkdir -p bin && printf '#!/usr/bin/env bash\necho "Olá!"\n' > bin/ola && chmod +x bin/ola && export PATH="$PWD/bin:$PATH"` e depois `cd / && ola`.
> c) `alias ll='ls -lh'` e `mkcd() { mkdir -p -- "$1" && cd -- "$1"; }`.
> d) `sudo !!`; busca com `Ctrl+R` digitando `tar` ou `history | grep tar`.

## Veja também
- [[MOC 02 - Terminal e Shell]]
- [[Exercícios - Fundamentos Linux - Linux Shell Bash]]
- [[Exercícios - Processamento de Texto - Linux Shell Bash]]
- [[Flashcards - Terminal e Shell]]
- [[MOC 07 - Exercícios]]
