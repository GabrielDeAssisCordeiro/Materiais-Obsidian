---
titulo: "Exercícios - Fundamentos Linux - Linux Shell Bash"
aliases:
  - "Exercícios Fundamentos Linux"
tags:
  - "linuxshellbash"
  - "exercicios"
  - "fundamentos"
tipo: "exercicio"
nivel: "iniciante"
relacionados:
  - "[[MOC 01 - Fundamentos de Linux]]"
  - "[[MOC 07 - Exercícios]]"
  - "[[Exercícios - Terminal e Shell - Linux Shell Bash]]"
  - "[[Flashcards - Fundamentos Linux]]"
---

# Exercícios - Fundamentos Linux - Linux Shell Bash

## Objetivo
Praticar hierarquia de diretórios, tipos de arquivo, permissões, usuários e processos, em dificuldade crescente.

## Conceito
Revise antes: [[Hierarquia de diretórios FHS]], [[Tudo é arquivo]], [[Permissões de arquivos - Linux Shell Bash]], [[Usuários e grupos]], [[sudo e privilégios]], [[Processos e ps]], [[Sinais e kill]] e [[Controle de jobs]].

## Sintaxe / Exemplos comentados

### Preparação do laboratório
```bash
mkdir -p /tmp/lab-linux/ex-fund && cd /tmp/lab-linux/ex-fund || exit 1
pwd
```
Tente resolver **sem olhar o gabarito**. Todos os comandos usam o diretório de laboratório ou apenas consultam o sistema.

## Armadilhas comuns
- Ler o gabarito antes de tentar: o aprendizado está no erro e na correção.
- Executar `chmod -R`/`chown -R` fora do laboratório.
- Esquecer que algumas ações (ler `/etc/shadow`, `chown`) exigem privilégios.

## Exercícios

### Exercício 1 — Hierarquia e tipos de arquivo (básico)
a) Em qual diretório ficam, normalmente, os arquivos de configuração do sistema? E os logs? E o diretório pessoal do superusuário?
b) Qual é o tipo (primeiro caractere de `ls -l`) de `/dev/null`, de `/etc/hostname` e de `/etc`?
c) Descubra se `/bin` é um link simbólico no seu sistema e para onde aponta.
d) Mostre o tamanho, o dono e o número de inode de `/etc/hostname` com um único comando.

> [!tip]- Gabarito
> a) `/etc`, `/var/log` e `/root`.
> b) `/dev/null`: `c` (dispositivo de caracteres); `/etc/hostname`: `-` (arquivo regular); `/etc`: `d` (diretório). Confira com `ls -ld /dev/null /etc/hostname /etc`.
> c) `ls -ld /bin` (ou `readlink -f /bin`). Em sistemas com usrmerge, aponta para `usr/bin`.
> d) `stat -c 'tamanho=%s dono=%U inode=%i' /etc/hostname` (GNU) ou apenas `stat /etc/hostname`.

### Exercício 2 — Permissões (básico a intermediário)
No laboratório, crie `nota.txt`, `rodar.sh` e o diretório `pasta`:
```bash
cd /tmp/lab-linux/ex-fund && touch nota.txt rodar.sh && mkdir -p pasta
```
a) Deixe `nota.txt` com `rw-r-----` usando notação **octal**.
b) Dê permissão de execução apenas ao **dono** de `rodar.sh`, em notação **simbólica**.
c) Com `umask 027`, que permissões terão um arquivo e um diretório novos? Verifique criando-os (em um subshell, para não alterar sua sessão).
d) Faça `pasta` de modo que o **grupo** possa entrar nela e acessar arquivos cujo nome conheça, mas **não** listar o conteúdo.

> [!tip]- Gabarito
> a) `chmod 640 nota.txt`
> b) `chmod u+x rodar.sh`
> c) Arquivo `640` (rw-r-----), diretório `750` (rwxr-x---). Verificação: `( umask 027; touch f; mkdir d; ls -ld f d )`.
> d) `chmod 710 pasta` (dono `rwx`, grupo `--x`, outros nada). Sem `r` o grupo não lista; com `x` consegue atravessar.

### Exercício 3 — Usuários, grupos e sudo (intermediário)
a) Mostre seu UID, GID principal e a lista de grupos, cada um com um comando próprio.
b) Liste os nomes de usuários de `/etc/passwd` cujo shell termina em `bash`.
c) Liste os usuários com UID maior ou igual a 1000.
d) Explique por que `sudo echo "x" > /etc/teste.conf` falha com "permissão negada" e escreva a forma correta.

> [!tip]- Gabarito
> a) `id -u`, `id -g` e `id -Gn` (ou `groups`).
> b) `awk -F: '$7 ~ /bash$/ {print $1}' /etc/passwd`
> c) `awk -F: '$3 >= 1000 {print $1}' /etc/passwd` (em muitos sistemas, `nobody` tem UID 65534 e também aparece; filtre se quiser).
> d) O redirecionamento `>` é feito pelo **seu** shell, sem privilégios, antes do `sudo` agir. Correto: `echo "x" | sudo tee /etc/teste.conf >/dev/null`.

### Exercício 4 — Processos, jobs e sinais (intermediário)
a) Inicie dois `sleep 300` em segundo plano e liste os jobs.
b) Guarde o PID do último em uma variável e confirme que o processo existe **sem** afetá-lo.
c) Pause esse processo com um sinal e mostre seu estado (coluna `STAT`). Depois retome-o.
d) Encerre todos os `sleep 300` com **um** comando e confirme que não restou nenhum.

> [!tip]- Gabarito
> a) `sleep 300 & sleep 300 &` e `jobs -l`.
> b) `pid=$!` (logo após o segundo `&`) e `kill -0 "$pid" && echo vivo`.
> c) `kill -STOP "$pid"; ps -o pid,stat,cmd -p "$pid"` (estado `T`); retome com `kill -CONT "$pid"`.
> d) `pkill -f 'sleep 300'` e depois `pgrep -a sleep || echo "nenhum"`.

## Veja também
- [[MOC 01 - Fundamentos de Linux]]
- [[Exercícios - Terminal e Shell - Linux Shell Bash]]
- [[Flashcards - Fundamentos Linux]]
- [[MOC 07 - Exercícios]]
