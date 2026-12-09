---
titulo: "Flashcards - Fundamentos Linux"
aliases:
  - "Flashcards Fundamentos Linux"
tags:
  - "linuxshellbash"
  - "flashcards"
  - "fundamentos"
tipo: "revisao"
nivel: "iniciante"
relacionados:
  - "[[MOC 01 - Fundamentos de Linux]]"
  - "[[MOC 10 - Flashcards]]"
  - "[[Exercícios - Fundamentos Linux - Linux Shell Bash]]"
  - "[[Cheat Sheet - Permissões]]"
---

# Flashcards - Fundamentos Linux

## Objetivo
Revisar com repetição espaçada os conceitos de história, estrutura do sistema, usuários, permissões e processos.

## Conceito
Cartões no formato `pergunta::resposta`, compatíveis com o plugin comunitário **Spaced Repetition**. Conteúdo de origem: [[MOC 01 - Fundamentos de Linux]].

## Sintaxe / Exemplos comentados

#flashcards

Quem criou o kernel Linux e em que ano foi anunciado?::Linus Torvalds, em 1991.
Linux é um sistema operacional completo ou um kernel?::Tecnicamente é o kernel; o sistema completo é kernel + userland (uma distribuição).
O que é uma distribuição Linux?::Kernel + ferramentas de userland + gerenciador de pacotes + configurações padrão e repositórios.
Qual arquivo identifica a distribuição em uso?::`/etc/os-release`
Qual comando mostra a versão do kernel em execução?::`uname -r`
O que significa FHS?::Filesystem Hierarchy Standard: o padrão de organização dos diretórios.
Onde ficam as configurações do sistema?::`/etc`
Onde ficam os logs tradicionais?::`/var/log`
Qual é o diretório pessoal do superusuário?::`/root`
O que é `/proc`?::Sistema de arquivos virtual com informações de processos e do kernel.
Em um sistema com usrmerge, o que é `/bin`?::Um link simbólico para `/usr/bin`.
O que significa "tudo é arquivo" no Unix?::Muitos recursos (dispositivos, pipes, sockets, dados do kernel) são acessados pela mesma interface de arquivos.
Que tipo de arquivo é indicado por `c` no início de `ls -l`?::Dispositivo de caracteres (por exemplo, `/dev/null`).
Qual a diferença entre hard link e link simbólico?::Hard link é outro nome para o mesmo inode (no mesmo sistema de arquivos); o symlink guarda um caminho e pode ficar quebrado.
Qual é o UID do root?::0
Onde ficam os hashes das senhas?::`/etc/shadow`, legível apenas pelo root.
Como adicionar um usuário a um grupo sem remover os grupos atuais?::`usermod -aG grupo usuario`
Qual é a notação octal de `rwxr-x---`?::750
Quais permissões têm arquivos e diretórios novos com `umask 022`?::Arquivos 644 e diretórios 755.
O que o bit `x` faz em um diretório?::Permite entrar nele e acessar os itens pelo nome.
Para que serve o sticky bit em `/tmp`?::Só o dono do arquivo (ou do diretório) pode removê-lo.
Por que `sudo echo x > /etc/arq` falha?::O redirecionamento é feito pelo shell sem privilégios; use `echo x | sudo tee /etc/arq`.
Qual sinal o `kill` envia por padrão?::SIGTERM (15).
Qual sinal não pode ser capturado nem ignorado, além do SIGSTOP?::SIGKILL (9).
Qual atalho envia SIGINT e qual envia SIGTSTP?::`Ctrl+C` e `Ctrl+Z`, respectivamente.
Como retomar em segundo plano um job pausado?::`bg` (ou `bg %n`).
Qual estado de processo indica um zumbi?::`Z`: o processo terminou, mas o pai ainda não coletou o status.
Como testar se um PID existe sem afetá-lo?::`kill -0 PID`

## Armadilhas comuns
- Decorar a resposta sem entender o motivo: se errar, releia a nota de origem.
- Cartões longos demais: prefira uma ideia por cartão.
- Esquecer a diferença entre *kernel*, *distribuição* e *shell*.

## Exercícios

1. Escreva dois cartões novos sobre permissões especiais (`setuid` e `setgid`).
2. Reescreva o cartão sobre hard link e symlink em dois cartões menores.

> [!tip]- Gabarito
> 1. Exemplo: `O que faz o bit setuid?::Executa o arquivo com os privilégios do dono.` e `O que faz o setgid em um diretório?::Novos arquivos herdam o grupo do diretório.`
> 2. Um cartão para "o que é hard link" (mesmo inode) e outro para "o que é symlink" (guarda um caminho, pode quebrar).

## Veja também
- [[MOC 01 - Fundamentos de Linux]]
- [[Exercícios - Fundamentos Linux - Linux Shell Bash]]
- [[Cheat Sheet - Permissões]]
- [[MOC 10 - Flashcards]]
