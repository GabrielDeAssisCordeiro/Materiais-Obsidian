---
titulo: "MOC 06 - Administração"
aliases:
  - "MOC Administração"
tags:
  - "linuxshellbash"
  - "administracao"
tipo: "moc"
nivel: "intermediario"
relacionados:
  - "[[Home - Linux Shell Bash]]"
  - "[[Trilha de aprendizado - Linux Shell Bash]]"
  - "[[MOC 05 - Bash Avançado]]"
  - "[[MOC 08 - Projetos]]"
  - "[[MOC 01 - Fundamentos de Linux]]"
---

# MOC 06 - Administração

## Objetivo
Reunir as notas sobre administração de sistemas Linux e as ferramentas do dia a dia: pacotes, serviços, agendamento, discos, rede, acesso remoto, logs e backup.

## Conceito
Este módulo aplica o que foi visto em shell e scripts a tarefas reais de administração. Cada nota combina comandos de consulta (seguros) com exemplos de laboratório; operações destrutivas trazem aviso e usam `/tmp/lab-linux` ou arquivos de imagem.

## Sintaxe / Exemplos comentados

### Software e serviços
1. [[Gerenciadores de pacotes]] (`apt`, `dnf`, `pacman`)
2. [[systemd e journalctl]]
3. [[Cron e systemd timers]]

### Armazenamento e rede
4. [[Discos e sistemas de arquivos]] (`df`, `du`, `mount`, `lsblk`)
5. [[Rede]] (`ip`, `ss`, `curl`, `ping`, `dig`)
6. [[SSH scp e rsync]]

### Observabilidade e proteção de dados
7. [[Logs do sistema]]
8. [[Compressão e backup]] (`tar`, `gzip`)

> [!tip] Sugestão de uso
> Faça os experimentos em uma máquina virtual ou contêiner. Depois, junte tudo no projeto de backup e no monitor de disco em [[MOC 08 - Projetos]].

> [!question] Autoavaliação
> Dado um serviço que "não sobe", você sabe a sequência de comandos para diagnosticar? Revise [[systemd e journalctl]] e [[Logs do sistema]].

## Armadilhas comuns
- Executar comandos administrativos na máquina principal sem backup.
- Alterar configurações remotas (rede, SSH, firewall) sem manter uma sessão de segurança aberta.
- Assumir que todas as distribuições usam os mesmos comandos e caminhos ([[Distribuições Linux]]).

## Exercícios

1. Monte um plano de diagnóstico para "o site está fora do ar" citando ao menos quatro ferramentas deste módulo.
2. Quais notas ajudam a agendar um backup noturno com verificação e log?

> [!tip]- Gabarito
> 1. Exemplo: `ip -br addr` / `ping` (rede), `dig` (DNS), `curl -I` (serviço), `ss -tlpn` (porta), `systemctl status` e `journalctl -u` (serviço e logs), `df -h` (disco cheio).
> 2. [[Compressão e backup]], [[Cron e systemd timers]], [[Logs do sistema]] e [[Padrões de scripts robustos]].

## Veja também
- [[Home - Linux Shell Bash]]
- [[Trilha de aprendizado - Linux Shell Bash]]
- [[MOC 05 - Bash Avançado]]
- [[MOC 08 - Projetos]]
- [[MOC 01 - Fundamentos de Linux]]
