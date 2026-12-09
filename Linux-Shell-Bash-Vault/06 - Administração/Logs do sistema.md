---
titulo: "Logs do sistema"
aliases: []
tags:
  - "linuxshellbash"
  - "administracao"
  - "logs"
tipo: "conceito"
nivel: "intermediario"
relacionados:
  - "[[systemd e journalctl]]"
  - "[[grep - Linux Shell Bash]]"
  - "[[MOC 06 - Administração]]"
  - "[[awk - Linux Shell Bash]]"
  - "[[Cron e systemd timers]]"
  - "[[Discos e sistemas de arquivos]]"
  - "[[journalctl]]"
  - "[[dmesg]]"
---

# Logs do sistema

## Objetivo
Localizar, ler e analisar os logs do sistema, entender a rotação com `logrotate` e registrar mensagens a partir de scripts com `logger`.

## Conceito
Logs registram o que acontece no sistema e nos serviços. Há duas fontes principais:

1. **journald** (systemd): armazenamento binário, consultado com `journalctl` ([[systemd e journalctl]]).
2. **Arquivos de texto** em `/var/log` (escritos por `rsyslog` ou diretamente pelos serviços).

| Arquivo | Conteúdo | Distro |
|---|---|---|
| `/var/log/syslog` | Mensagens gerais | Debian/Ubuntu (se rsyslog instalado) |
| `/var/log/messages` | Mensagens gerais | Fedora/RHEL (se rsyslog) |
| `/var/log/auth.log` | Autenticação, `sudo`, SSH | Debian/Ubuntu |
| `/var/log/secure` | Autenticação | Fedora/RHEL |
| `/var/log/kern.log`, `dmesg` | Kernel | Variam |
| `/var/log/dpkg.log`, `/var/log/apt/` | Instalações de pacotes | Debian/Ubuntu |
| `/var/log/nginx/`, `/var/log/apache2/` | Servidores web | — |
| `/var/log/wtmp`, `/var/log/btmp` | Logins (binários; use `last`, `lastb`) | Todas |

Em sistemas modernos (Arch, instalações mínimas), pode não haver `/var/log/syslog`: use `journalctl`.

### Níveis de severidade (syslog)
`0 emerg`, `1 alert`, `2 crit`, `3 err`, `4 warning`, `5 notice`, `6 info`, `7 debug`.

## Sintaxe / Exemplos comentados

### Lendo logs
```bash
ls -lh /var/log | head                       # o que existe
sudo tail -n 50 /var/log/syslog              # últimas linhas (Debian/Ubuntu)
sudo tail -F /var/log/auth.log               # acompanha, resistente à rotação
sudo less +G /var/log/syslog                 # abre no fim
journalctl -p warning -b                     # avisos e piores do boot atual
journalctl -u ssh --since today
dmesg --ctime | tail                         # kernel (pode exigir sudo)
dmesg -T -l err,warn                         # só erros e avisos, com data legível
last -n 10                                   # últimos logins
lastb -n 10 2>/dev/null                      # logins falhos (exige root)
who                                          # quem está logado agora
```
Usuários comuns podem não ter permissão para ler vários logs; veja [[sudo e privilégios]] e os grupos `adm` e `systemd-journal`.

### Analisando com ferramentas de texto
Combine com [[grep - Linux Shell Bash]], [[awk - Linux Shell Bash]] e [[cut sort e uniq]]:
```bash
mkdir -p /tmp/lab-linux/logs && cd /tmp/lab-linux/logs || exit 1
cat > auth.log <<'EOF'
Nov 18 10:00:01 srv sshd[101]: Failed password for root from 203.0.113.5 port 4022 ssh2
Nov 18 10:00:03 srv sshd[101]: Failed password for root from 203.0.113.5 port 4022 ssh2
Nov 18 10:01:10 srv sshd[102]: Accepted publickey for ana from 198.51.100.7 port 5511 ssh2
Nov 18 10:02:00 srv sshd[103]: Failed password for invalid user admin from 203.0.113.9 port 6000 ssh2
Nov 18 10:03:00 srv sudo: ana : TTY=pts/0 ; PWD=/home/ana ; USER=root ; COMMAND=/usr/bin/apt update
EOF

grep -c 'Failed password' auth.log                               # total de falhas
grep 'Failed password' auth.log | grep -oE 'from [0-9.]+' | sort | uniq -c | sort -rn   # IPs atacantes
awk '/Accepted/ {print $9, $11}' auth.log                        # usuário e IP dos acessos aceitos
grep 'sudo:' auth.log | grep -oE 'COMMAND=.*'                    # comandos executados via sudo
awk '{print $1, $2, substr($3,1,2)":00"}' auth.log | sort | uniq -c   # eventos por hora
```
(Os endereços usados são de documentação; não correspondem a hosts reais.)

### Escrevendo logs a partir de scripts
```bash
logger "Backup iniciado"                              # vai ao syslog/journal
logger -t meubackup -p user.info "Backup concluído"   # etiqueta (-t) e prioridade (-p)
logger -t meubackup -p user.err "Falha ao copiar"
journalctl -t meubackup -n 5                          # consulta pela etiqueta

# Função de log em scripts
log() { logger -t "${0##*/}" -- "$*"; printf '[%s] %s\n' "$(date +%T)" "$*" >&2; }
log "iniciando"
```

### Rotação de logs (logrotate)
O `logrotate` roda diariamente (via cron ou timer) e usa `/etc/logrotate.conf` e `/etc/logrotate.d/*`. Exemplo de arquivo `/etc/logrotate.d/meuapp`:
```text
/var/log/meuapp/*.log {
    weekly
    rotate 8
    compress
    delaycompress
    missingok
    notifempty
    create 0640 meuapp adm
    sharedscripts
    postrotate
        systemctl reload meuapp >/dev/null 2>&1 || true
    endscript
}
```
```bash
sudo logrotate -d /etc/logrotate.d/meuapp     # -d: simulação (debug), não altera nada
sudo logrotate -f /etc/logrotate.d/meuapp     # força a rotação agora
cat /var/lib/logrotate/status 2>/dev/null | head   # estado (o caminho varia)
```

| Diretiva | Função |
|---|---|
| `daily/weekly/monthly`, `size 100M` | Quando rotacionar |
| `rotate N` | Quantas cópias manter |
| `compress`, `delaycompress` | Compactar (a mais recente fica sem compactar) |
| `missingok`, `notifempty` | Tolerar ausência / ignorar vazios |
| `copytruncate` | Copia e trunca (para apps que não reabrem o arquivo; pode perder linhas) |
| `postrotate … endscript` | Comando após a rotação (ex.: reabrir o log) |

### Limitando o journal
```bash
journalctl --disk-usage
sudo journalctl --vacuum-size=500M            # mantém no máximo 500 MiB
sudo journalctl --vacuum-time=30d
# Permanente: SystemMaxUse=500M em /etc/systemd/journald.conf
```

> [!tip] Boas práticas de logging em scripts
> - Envie mensagens de log ao **stderr** ou ao `logger`, e dados úteis ao stdout.
> - Inclua **data/hora** e um **identificador** do script.
> - Não registre **segredos** (senhas, tokens).
> - Use níveis (`info`, `warn`, `err`) para facilitar o filtro.

## Armadilhas comuns
- **Procurar `/var/log/syslog` em sistemas só com journald:** use `journalctl`.
- **Permissão negada:** muitos logs só são legíveis por root ou pelo grupo `adm`.
- **`tail -f` após a rotação** perde o arquivo: use `tail -F`.
- **Logs gigantes enchendo o disco** por ausência de rotação (veja [[Discos e sistemas de arquivos]]).
- **`copytruncate`** pode perder entradas durante a cópia; prefira o app reabrir o arquivo.
- **Fuso horário misto** dificulta correlacionar eventos; prefira UTC em servidores.
- **Análise de logs de segurança sem contexto:** muitas falhas de login são ruído da internet; use `fail2ban` ou firewall conforme necessário.
- **Segredos em logs** (URLs com token, comandos com senha) são um vazamento comum.

## Exercícios

1. Como acompanhar em tempo real o log de autenticação, mesmo com rotação?
2. Conte quantas tentativas de login falharam por IP no `auth.log` do laboratório.
3. Como enviar uma mensagem com etiqueta `meuscript` ao journal e depois consultá-la?
4. Qual comando simula uma rotação de logs sem alterar nada?

> [!tip]- Gabarito
> 1. `sudo tail -F /var/log/auth.log` (ou `journalctl -u ssh -f`).
> 2. `grep 'Failed password' auth.log | grep -oE 'from [0-9.]+' | sort | uniq -c | sort -rn`
> 3. `logger -t meuscript "olá"` e `journalctl -t meuscript -n 5`.
> 4. `sudo logrotate -d /etc/logrotate.d/arquivo`.

## Veja também
- [[systemd e journalctl]]
- [[grep - Linux Shell Bash]]
- [[awk - Linux Shell Bash]]
- [[Cron e systemd timers]]
- [[Discos e sistemas de arquivos]]
- [[MOC 06 - Administração]]
- [[journalctl]]
- [[dmesg]]
