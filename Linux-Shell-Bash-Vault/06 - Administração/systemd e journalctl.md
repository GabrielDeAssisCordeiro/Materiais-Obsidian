---
titulo: "systemd e journalctl"
aliases: []
tags:
  - "linuxshellbash"
  - "administracao"
  - "logs"
tipo: "conceito"
nivel: "intermediario"
relacionados:
  - "[[Cron e systemd timers]]"
  - "[[Logs do sistema]]"
  - "[[MOC 06 - Administração]]"
  - "[[Processos e ps]]"
  - "[[Sinais e kill]]"
  - "[[Gerenciadores de pacotes]]"
  - "[[Init e systemd]]"
  - "[[systemctl]]"
  - "[[journalctl]]"
---

# systemd e journalctl

## Objetivo
Gerenciar serviços com `systemctl`, criar uma unidade de serviço simples e consultar logs com `journalctl`.

## Conceito
O **systemd** é o gerenciador de sistema e serviços (PID 1) na maioria das distribuições (Debian, Ubuntu, Fedora, RHEL, Arch, openSUSE). Ele inicia o sistema, supervisiona serviços, monta sistemas de arquivos e agenda tarefas. Alpine (OpenRC) e algumas outras distribuições **não** usam systemd; contêineres normalmente também não têm systemd como PID 1.

Ele trabalha com **unidades** (*units*):

| Tipo | Sufixo | Função |
|---|---|---|
| Serviço | `.service` | Processo/daemon |
| Timer | `.timer` | Agendamento ([[Cron e systemd timers]]) |
| Socket | `.socket` | Ativação por socket |
| Montagem | `.mount` | Ponto de montagem |
| Alvo | `.target` | Grupo de unidades (ex.: `multi-user.target`) |

Locais das unidades (ordem de precedência crescente): `/usr/lib/systemd/system/` (pacotes) → `/etc/systemd/system/` (administrador) → `/run/systemd/system/`. **Não edite** arquivos de pacotes; use *overrides*.

O **journald** coleta logs de serviços, do kernel e do sistema em formato binário estruturado, consultado com `journalctl`. Veja também [[Logs do sistema]].

## Sintaxe / Exemplos comentados

### Gerenciando serviços
```bash
systemctl status ssh                     # estado, PID, últimos logs (o nome varia: ssh ou sshd)
sudo systemctl start nome.service        # inicia agora
sudo systemctl stop nome.service         # para agora
sudo systemctl restart nome.service      # para e inicia
sudo systemctl reload nome.service       # recarrega configuração, se o serviço suportar
sudo systemctl enable nome.service       # inicia automaticamente no boot
sudo systemctl enable --now nome.service # habilita e inicia
sudo systemctl disable nome.service
sudo systemctl mask nome.service         # impede qualquer início (até manual)

systemctl is-active nome.service         # active/inactive (código de saída 0 se ativo)
systemctl is-enabled nome.service
systemctl list-units --type=service --state=running
systemctl list-unit-files --type=service | head
systemctl --failed                       # unidades que falharam
systemctl cat nome.service               # mostra o arquivo de unidade efetivo
```

`systemctl` sem `sudo` funciona para consultas; ações que alteram o sistema pedem privilégios. Para serviços do **seu** usuário, use `systemctl --user`.

### Criando um serviço simples
```bash
# Script de exemplo (laboratório)
mkdir -p /tmp/lab-linux/svc
cat > /tmp/lab-linux/svc/relogio.sh <<'EOF'
#!/usr/bin/env bash
while true; do
  date +%T
  sleep 5
done
EOF
chmod +x /tmp/lab-linux/svc/relogio.sh
```

Unidade de **usuário** (não exige root e não afeta o sistema):
```bash
mkdir -p ~/.config/systemd/user
cat > ~/.config/systemd/user/relogio.service <<'EOF'
[Unit]
Description=Relógio de laboratório
After=default.target

[Service]
Type=simple
ExecStart=/tmp/lab-linux/svc/relogio.sh
Restart=on-failure
RestartSec=3

[Install]
WantedBy=default.target
EOF

systemctl --user daemon-reload           # relê as unidades
systemctl --user start relogio.service
systemctl --user status relogio.service
journalctl --user -u relogio.service -n 5
systemctl --user stop relogio.service
```
Para serviços do sistema, o arquivo vai em `/etc/systemd/system/` e usa-se `sudo systemctl daemon-reload`. Use caminhos **absolutos** em `ExecStart`.

Seções e diretivas frequentes:

| Diretiva | Função |
|---|---|
| `Type=simple/forking/oneshot/notify` | Como o systemd considera o serviço "iniciado" |
| `ExecStart=`, `ExecStop=`, `ExecReload=` | Comandos |
| `Restart=on-failure/always` | Política de reinício |
| `User=`, `Group=` | Executa como outro usuário |
| `WorkingDirectory=`, `Environment=`, `EnvironmentFile=` | Contexto de execução |
| `After=`, `Requires=`, `Wants=` | Ordem e dependências |
| `WantedBy=multi-user.target` | Com `enable`, inicia no boot |
| `ProtectSystem=`, `PrivateTmp=`, `NoNewPrivileges=` | Endurecimento de segurança |

### Alterando um serviço sem editar o original
```bash
sudo systemctl edit nome.service         # cria um override em /etc/systemd/system/nome.service.d/
```

### journalctl
```bash
journalctl                               # todo o journal (paginado)
journalctl -n 50                         # últimas 50 entradas
journalctl -f                            # acompanha em tempo real
journalctl -u ssh.service                # de uma unidade
journalctl -u ssh -f                     # acompanha uma unidade
journalctl -b                            # desde o boot atual
journalctl -b -1                         # boot anterior (se o journal for persistente)
journalctl --since "1 hour ago"
journalctl --since "2026-11-18 09:00" --until "2026-11-18 10:00"
journalctl -p err                        # prioridade "err" ou pior (err, crit, alert, emerg)
journalctl -k                            # mensagens do kernel (como dmesg)
journalctl -o json-pretty -n 1           # saída estruturada
journalctl --disk-usage                  # espaço usado
sudo journalctl --vacuum-time=2weeks     # remove entradas antigas
journalctl _PID=1234                     # filtro por campo
```

Para persistir o journal entre reinicializações, crie `/var/log/journal` (`sudo mkdir -p /var/log/journal`) ou defina `Storage=persistent` em `/etc/systemd/journald.conf`; muitas distribuições já o fazem.

### Alvos e inicialização
```bash
systemctl get-default                    # alvo padrão (graphical.target ou multi-user.target)
systemd-analyze                          # tempo de boot
systemd-analyze blame | head             # unidades mais lentas
```

> [!example] Diagnóstico de um serviço que não inicia
> ```bash
> systemctl status nome.service           # veja a mensagem de erro
> journalctl -u nome.service -b -e        # -e vai para o fim do log
> systemctl cat nome.service              # confira ExecStart, User, caminhos
> systemd-analyze verify /etc/systemd/system/nome.service
> ```

## Armadilhas comuns
- **Esquecer `daemon-reload`** após criar ou editar uma unidade.
- **`enable` ≠ `start`:** `enable` só configura o início no boot; use `enable --now`.
- **Caminhos relativos e variáveis de shell em `ExecStart`:** não há shell; `$HOME`, `|`, `>` e `*` não funcionam como no terminal. Para isso, use `ExecStart=/bin/sh -c '...'` com cuidado.
- **`PATH` mínimo** em serviços: use caminhos absolutos.
- **`Type=forking` mal configurado** faz o systemd matar o processo; prefira programas que ficam em primeiro plano com `Type=simple`.
- **Editar arquivos em `/usr/lib/systemd/system`:** são sobrescritos por atualizações; use `systemctl edit`.
- **Journal volátil:** sem `/var/log/journal`, os logs somem ao reiniciar.
- **Acesso ao journal:** usuários comuns precisam estar nos grupos `systemd-journal` ou `adm` para ler tudo.
- **Contêineres e WSL antigos** podem não rodar systemd.

## Exercícios

1. Como saber se o serviço `ssh` está ativo e habilitado no boot?
2. Veja as últimas 20 linhas de log de uma unidade e depois acompanhe-as em tempo real.
3. O que significa `systemctl enable --now`?
4. Como listar apenas os erros do boot atual?

> [!tip]- Gabarito
> 1. `systemctl is-active ssh` e `systemctl is-enabled ssh` (o nome pode ser `sshd`).
> 2. `journalctl -u nome -n 20` e depois `journalctl -u nome -f`.
> 3. Habilita a unidade para o boot e a inicia imediatamente.
> 4. `journalctl -b -p err`.

## Veja também
- [[Cron e systemd timers]]
- [[Logs do sistema]]
- [[Processos e ps]]
- [[Sinais e kill]]
- [[Gerenciadores de pacotes]]
- [[MOC 06 - Administração]]
- [[Init e systemd]]
- [[systemctl]]
- [[journalctl]]
