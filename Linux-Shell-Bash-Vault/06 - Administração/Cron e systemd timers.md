---
titulo: "Cron e systemd timers"
aliases: []
tags:
  - "linuxshellbash"
  - "administracao"
tipo: "conceito"
nivel: "intermediario"
relacionados:
  - "[[systemd e journalctl]]"
  - "[[Compressão e backup]]"
  - "[[MOC 06 - Administração]]"
  - "[[Padrões de scripts robustos]]"
  - "[[Logs do sistema]]"
  - "[[cron]]"
---

# Cron e systemd timers

## Objetivo
Agendar a execução de scripts com `cron` (`crontab`), `at` e *timers* do systemd, evitando os problemas típicos de ambiente.

## Conceito
- **cron:** daemon que executa comandos periodicamente. Cada usuário tem sua **crontab** (`crontab -e`); o sistema tem `/etc/crontab` e `/etc/cron.d/`.
- **systemd timers:** unidades `.timer` que ativam uma `.service`; oferecem logs no journal, dependências, execução de tarefas perdidas (`Persistent=`) e atrasos aleatórios.
- **at:** executa **uma vez** em um horário futuro (`at`/`atd`, pacote separado).

### Formato da crontab
```text
┌───────── minuto (0–59)
│ ┌─────── hora (0–23)
│ │ ┌───── dia do mês (1–31)
│ │ │ ┌─── mês (1–12)
│ │ │ │ ┌─ dia da semana (0–7; 0 e 7 = domingo)
│ │ │ │ │
* * * * *  comando
```

| Símbolo | Significado |
|---|---|
| `*` | Qualquer valor |
| `,` | Lista (`1,15`) |
| `-` | Intervalo (`1-5`) |
| `/` | Passo (`*/10`: a cada 10) |
| `@daily`, `@hourly`, `@weekly`, `@reboot` | Atalhos (suportados na maioria dos crons, como cronie e Vixie cron) |

Em `/etc/crontab` e `/etc/cron.d/*`, há um **sexto campo**: o usuário que executa o comando.

> [!warning] Dia do mês × dia da semana
> Se **ambos** forem especificados (não `*`), o cron executa quando **qualquer um** casar (OU, não E).

## Sintaxe / Exemplos comentados

### Gerenciando a crontab
```bash
crontab -l                    # lista a crontab do usuário
crontab -e                    # edita (abre o editor definido em $EDITOR/$VISUAL)
crontab -r                    # REMOVE toda a crontab (sem confirmação!)
crontab -l > /tmp/lab-linux/crontab.bak   # faça backup antes de alterar
sudo crontab -u ana -l        # crontab de outro usuário
```
> [!warning] `crontab -r` e `crontab -` 
> `-r` apaga tudo sem perguntar, e fica ao lado de `-e` no teclado. `crontab arquivo` e `crontab -` também **substituem** toda a crontab. Mantenha uma cópia.

### Exemplos de linhas
```cron
# Variáveis para todas as linhas abaixo
SHELL=/bin/bash
PATH=/usr/local/bin:/usr/bin:/bin
MAILTO=""

*/5 * * * *   /home/ana/bin/monitor.sh                 # a cada 5 minutos
0 2 * * *     /home/ana/bin/backup.sh                  # todo dia às 02:00
30 8 * * 1-5  /home/ana/bin/relatorio.sh               # dias úteis às 08:30
0 0 1 * *     /home/ana/bin/mensal.sh                  # dia 1 de cada mês, meia-noite
@reboot       /home/ana/bin/ao_ligar.sh                # na inicialização
0 3 * * 0     /home/ana/bin/limpeza.sh >> /home/ana/logs/limpeza.log 2>&1
```
Em crontab, o caractere `%` tem significado especial (vira nova linha); escape-o como `\%` (por exemplo, em `date +\%F`).

### Boas práticas para scripts agendados
```bash
#!/usr/bin/env bash
# O cron roda com ambiente mínimo: sem seu PATH, sem aliases, sem seus perfis.
set -euo pipefail
PATH=/usr/local/bin:/usr/bin:/bin
export PATH

LOG=/tmp/lab-linux/tarefa.log
exec >>"$LOG" 2>&1                      # tudo vai para o log

echo "[$(date '+%F %T')] início"
# ... trabalho ...
echo "[$(date '+%F %T')] fim"
```
Evite execuções sobrepostas com `flock`:
```cron
*/5 * * * * flock -n /tmp/monitor.lock /home/ana/bin/monitor.sh
```

### Testando o agendamento
```bash
# Teste o script com ambiente limpo, como o cron faria
env -i HOME="$HOME" PATH=/usr/bin:/bin SHELL=/bin/sh /bin/sh -c '/caminho/do/script.sh'

# Vendo o cron trabalhar
journalctl -u cron -u crond --since "10 min ago"     # o nome varia: cron (Debian/Ubuntu) ou crond (Fedora)
grep CRON /var/log/syslog | tail                      # Debian/Ubuntu sem journal persistente
```

### at (execução única)
```bash
echo "date >> /tmp/lab-linux/at.log" | at now + 2 minutes
atq                                  # fila
atrm 3                               # remove o job 3
```
Exige o pacote `at` e o serviço `atd`.

### systemd timers
Serviço a ser executado (`~/.config/systemd/user/backup.service`):
```ini
[Unit]
Description=Backup de laboratório

[Service]
Type=oneshot
ExecStart=/home/ana/bin/backup.sh
```
Timer (`~/.config/systemd/user/backup.timer`):
```ini
[Unit]
Description=Executa o backup todo dia às 02:00

[Timer]
OnCalendar=*-*-* 02:00:00
Persistent=true
RandomizedDelaySec=5min

[Install]
WantedBy=timers.target
```
Ativação:
```bash
systemctl --user daemon-reload
systemctl --user enable --now backup.timer
systemctl --user list-timers --all
journalctl --user -u backup.service -n 20

systemd-analyze calendar "Mon..Fri *-*-* 08:30"    # valida e mostra a próxima execução
systemctl --user start backup.service               # execução manual para teste
```
Formatos úteis de `OnCalendar`: `daily`, `weekly`, `hourly`, `*-*-* 02:00:00`, `Mon..Fri 08:30`. Para intervalos relativos: `OnBootSec=10min` e `OnUnitActiveSec=1h`. Para timers de sistema, use `/etc/systemd/system/` e `sudo systemctl`.

### cron × timers
| | cron | systemd timer |
|---|---|---|
| Disponibilidade | Praticamente universal | Apenas com systemd |
| Logs | E-mail/arquivos (manual) | journal (`journalctl -u`) |
| Tarefas perdidas (máquina desligada) | `anacron` (separado) | `Persistent=true` |
| Dependências e limites de recursos | Não | Sim |
| Simplicidade | Uma linha | Dois arquivos |

## Armadilhas comuns
- **`PATH` mínimo e ambiente vazio:** o script funciona no terminal e falha no cron; use caminhos absolutos e defina `PATH`.
- **Sem saída redirecionada:** o cron tenta enviar e-mail (e pode descartar silenciosamente); redirecione para um arquivo de log.
- **`%` sem escape** em `date +%F` quebra a linha.
- **Falta de nova linha no fim da crontab:** algumas implementações ignoram a última linha.
- **Fuso horário e horário de verão:** tarefas em horários "inexistentes" podem não rodar ou rodar duas vezes; prefira UTC em servidores.
- **Sobreposição de execuções:** use `flock`.
- **`crontab -r` acidental.**
- **Esquecer a Persistent em timers** em máquinas que desligam.
- **Timers não funcionam sem `enable`** e sem `daemon-reload` após editar.

## Exercícios

1. Escreva a linha de crontab que roda `/home/ana/bin/backup.sh` todo domingo às 03:15.
2. O que significa `*/15 9-17 * * 1-5`?
3. Por que um script que funciona no terminal pode falhar no cron?
4. Qual diretiva faz um timer executar uma tarefa perdida durante o desligamento?

> [!tip]- Gabarito
> 1. `15 3 * * 0 /home/ana/bin/backup.sh`
> 2. A cada 15 minutos, entre 9h e 17h59, de segunda a sexta.
> 3. O cron usa um ambiente mínimo (`PATH`, variáveis, sem aliases/perfis); use caminhos absolutos e defina o ambiente.
> 4. `Persistent=true`.

## Veja também
- [[systemd e journalctl]]
- [[Compressão e backup]]
- [[Padrões de scripts robustos]]
- [[Logs do sistema]]
- [[MOC 06 - Administração]]
- [[cron]]
