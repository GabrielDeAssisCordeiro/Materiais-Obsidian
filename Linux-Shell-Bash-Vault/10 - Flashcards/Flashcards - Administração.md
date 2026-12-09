---
titulo: "Flashcards - Administração"
aliases:
  - "Flashcards Administração"
tags:
  - "linuxshellbash"
  - "flashcards"
  - "administracao"
tipo: "revisao"
nivel: "intermediario"
relacionados:
  - "[[MOC 06 - Administração]]"
  - "[[MOC 10 - Flashcards]]"
  - "[[Exercícios - Administração - Linux Shell Bash]]"
  - "[[Projeto 01 - Script de backup]]"
---

# Flashcards - Administração

## Objetivo
Revisar pacotes, `systemd`, agendamento, discos, rede, SSH, logs, compressão e backup.

## Conceito
Cartões no formato `pergunta::resposta` (plugin **Spaced Repetition**). Conteúdo de origem: [[MOC 06 - Administração]].

## Sintaxe / Exemplos comentados

#flashcards

Qual a diferença entre `apt update` e `apt upgrade`?::`update` atualiza o índice de pacotes; `upgrade` instala as versões novas dos pacotes já instalados.
Como instalar um pacote no Fedora e no Arch?::`dnf install pkg` e `pacman -S pkg`.
Como descobrir qual pacote Debian instalou um arquivo?::`dpkg -S /caminho/do/arquivo`
Por que evitar `pacman -Sy pacote` no Arch?::Gera uma atualização parcial que pode quebrar dependências; use `pacman -Syu`.
Como habilitar e iniciar um serviço de uma vez?::`systemctl enable --now nome`
Como acompanhar em tempo real os logs de uma unidade?::`journalctl -u nome -f`
Como ver só os erros do boot atual?::`journalctl -b -p err`
Onde ficam as unidades de serviço criadas pelo administrador?::`/etc/systemd/system/`
O que fazer depois de criar ou editar uma unidade systemd?::`systemctl daemon-reload`
O que significa `*/5 * * * *` no cron?::Executar a cada 5 minutos.
Quais são os cinco campos do cron?::Minuto, hora, dia do mês, mês e dia da semana.
Por que um script funciona no terminal e falha no cron?::O cron usa um ambiente mínimo (`PATH` e variáveis); use caminhos absolutos e defina o `PATH`.
O que significa o `%` em uma linha de crontab?::Tem significado especial; escape como `\%` (por exemplo, em `date +\%F`).
Qual diretiva faz um timer recuperar uma execução perdida?::`Persistent=true`
Qual a diferença entre `df` e `du`?::`df` mostra o espaço por sistema de arquivos; `du` mostra o espaço usado por arquivos e diretórios.
O que mostra `df -i`?::O uso de inodes.
O que mostra `lsblk -f`?::Dispositivos com tipo de sistema de arquivos, LABEL e UUID.
Por que usar UUID no `/etc/fstab`?::Os nomes `/dev/sdX` podem mudar entre inicializações.
Como testar o `fstab` sem reiniciar?::`sudo mount -a`
Quais comandos substituem `ifconfig`, `route` e `netstat`?::`ip addr`, `ip route` e `ss`.
Como listar portas em escuta com o processo dono?::`sudo ss -tulpn`
O que faz `curl -f`?::Retorna erro (código diferente de zero) em respostas HTTP de erro.
Como fazer uma consulta DNS curta?::`dig +short nome`
Como gerar um par de chaves SSH moderno?::`ssh-keygen -t ed25519`
Qual chave vai para o servidor?::A pública (`.pub`), em `~/.ssh/authorized_keys`.
Qual é a opção de porta do `scp` e do `ssh`?::`scp -P` (maiúsculo) e `ssh -p` (minúsculo).
O que muda com a barra final no `rsync`?::`origem/` copia o conteúdo; `origem` copia o próprio diretório.
Como simular um `rsync` antes de executar?::Com `-n` (`--dry-run`).
Quais os comandos `tar` para criar, listar e extrair um `.tar.gz`?::`tar -czf`, `tar -tzf` e `tar -xzf`.
Como verificar a integridade de um backup?::`sha256sum -c arquivo.sha256`, `gzip -t`, `tar -tzf` e, principalmente, um teste de restauração.
Para que serve o `logger`?::Enviar mensagens ao syslog/journal, por exemplo `logger -t etiqueta "mensagem"`.

## Armadilhas comuns
- Executar `rsync --delete` ou `mkfs` sem conferir o alvo.
- Esquecer o ambiente mínimo do cron.
- Concluir que "não há rede" só porque o `ping` falhou (ICMP pode estar bloqueado).

## Exercícios

1. Escreva um cartão sobre `journalctl --vacuum-time`.
2. Escreva um cartão sobre a regra de backup 3-2-1.

> [!tip]- Gabarito
> 1. Exemplo: `O que faz journalctl --vacuum-time=2weeks?::Remove entradas do journal mais antigas que duas semanas.`
> 2. Exemplo: `O que é a regra 3-2-1?::Três cópias, em duas mídias diferentes, com uma delas fora do local.`

## Veja também
- [[MOC 06 - Administração]]
- [[Exercícios - Administração - Linux Shell Bash]]
- [[Projeto 01 - Script de backup]]
- [[MOC 10 - Flashcards]]
