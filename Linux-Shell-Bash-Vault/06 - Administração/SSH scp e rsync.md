---
titulo: "SSH, scp e rsync"
aliases: []
tags:
  - "linuxshellbash"
  - "administracao"
  - "rede"
tipo: "conceito"
nivel: "intermediario"
relacionados:
  - "[[Rede]]"
  - "[[Compressão e backup]]"
  - "[[MOC 06 - Administração]]"
  - "[[Cron e systemd timers]]"
  - "[[Segurança em scripts]]"
  - "[[Permissões de arquivos - Linux Shell Bash]]"
---

# SSH, scp e rsync

## Objetivo
Acessar máquinas remotas com SSH (chaves, `~/.ssh/config`), copiar arquivos com `scp` e sincronizar diretórios com `rsync`.

## Conceito
- **SSH** (*Secure Shell*) fornece acesso remoto criptografado (porta **22** por padrão). O cliente é `ssh`; o servidor é o daemon `sshd` (pacote `openssh-server`).
- **Autenticação por chave pública:** você mantém a **chave privada** (`~/.ssh/id_ed25519`) e coloca a **pública** (`.pub`) em `~/.ssh/authorized_keys` do servidor. É mais segura e prática que senhas.
- **`scp`:** cópia simples sobre SSH. O OpenSSH moderno usa o protocolo SFTP internamente; para novos usos, `rsync` ou `sftp` são mais flexíveis.
- **`rsync`:** sincroniza arquivos transferindo **apenas as diferenças**, preservando permissões e datas; ideal para backups e *deploys*.

```text
cliente ──ssh (porta 22, criptografado)──▶ servidor (sshd)
      chave privada (fica com você)         authorized_keys (chaves públicas autorizadas)
```

## Sintaxe / Exemplos comentados

Use hosts e usuários **reais seus** no lugar de `servidor.exemplo.com`; os exemplos abaixo são modelos.

### Conectando
```bash
ssh ana@servidor.exemplo.com                 # login interativo
ssh -p 2222 ana@servidor.exemplo.com         # porta diferente
ssh ana@servidor.exemplo.com 'uptime'        # executa um comando e volta
ssh ana@servidor.exemplo.com 'df -h /' | tail -n 1
ssh -i ~/.ssh/outra_chave ana@servidor       # chave específica
ssh -v ana@servidor                          # depuração (-vv, -vvv: mais detalhes)
```
Na **primeira conexão**, o cliente mostra a *fingerprint* do servidor; confirme-a por um canal confiável e ela é salva em `~/.ssh/known_hosts`. Se mudar depois, o SSH avisa ("REMOTE HOST IDENTIFICATION HAS CHANGED"): investigue antes de remover a entrada (`ssh-keygen -R host`).

### Chaves
```bash
ssh-keygen -t ed25519 -C "ana@notebook"      # gera o par de chaves (use uma senha/passphrase)
ls -l ~/.ssh                                 # id_ed25519 (privada) e id_ed25519.pub (pública)
ssh-copy-id ana@servidor.exemplo.com         # instala a pública no servidor
chmod 700 ~/.ssh && chmod 600 ~/.ssh/id_ed25519 ~/.ssh/authorized_keys   # permissões exigidas
eval "$(ssh-agent -s)" && ssh-add ~/.ssh/id_ed25519   # agente: digita a passphrase uma vez
ssh-add -l                                   # chaves carregadas no agente
```
> [!warning] Nunca compartilhe a chave privada
> A chave privada (`id_ed25519`, sem `.pub`) é a sua identidade. Não a envie, não a coloque em repositórios e proteja-a com *passphrase*. Se vazar, remova a pública correspondente dos `authorized_keys` e gere outra.

### ~/.ssh/config
```text
Host web
    HostName servidor.exemplo.com
    User ana
    Port 22
    IdentityFile ~/.ssh/id_ed25519
    ServerAliveInterval 30

Host *.interno
    User deploy
    ProxyJump bastiao.exemplo.com
```
```bash
chmod 600 ~/.ssh/config
ssh web                                      # usa o apelido
scp arquivo.txt web:/tmp/                    # o apelido vale também no scp e rsync
```

### scp
```bash
scp arquivo.txt ana@servidor:/tmp/                  # envia para o servidor
scp ana@servidor:/var/log/syslog ./                 # baixa do servidor
scp -r pasta/ ana@servidor:/tmp/                    # diretório (recursivo)
scp -P 2222 arquivo.txt ana@servidor:/tmp/          # porta: -P maiúsculo (no ssh é -p minúsculo)
scp servidor1:/tmp/a.txt servidor2:/tmp/            # entre dois servidores
```

### rsync
```bash
mkdir -p /tmp/lab-linux/rs/origem /tmp/lab-linux/rs/destino
echo a > /tmp/lab-linux/rs/origem/a.txt
echo b > /tmp/lab-linux/rs/origem/b.txt

rsync -av /tmp/lab-linux/rs/origem/ /tmp/lab-linux/rs/destino/    # local → local
rsync -avn /tmp/lab-linux/rs/origem/ /tmp/lab-linux/rs/destino/   # -n: simulação (dry-run)
rsync -avh --progress origem/ ana@servidor:/backup/origem/       # para o servidor via SSH
rsync -avz ana@servidor:/var/www/ ./site/                         # do servidor; -z comprime na transferência
rsync -av --delete origem/ destino/                               # espelha: remove no destino o que não existe na origem
rsync -av --exclude='*.tmp' --exclude='.git/' origem/ destino/
rsync -av -e 'ssh -p 2222' origem/ ana@servidor:/backup/
rsync -av --backup --backup-dir=../antigos --suffix=.old origem/ destino/   # guarda versões substituídas
```

Opções-chave:

| Opção | Efeito |
|---|---|
| `-a` | Modo arquivo: recursivo, preserva permissões, datas, links, dono, grupo (equivale a `-rlptgoD`) |
| `-v`, `-h`, `--progress` | Detalhes, tamanhos legíveis, progresso |
| `-n` / `--dry-run` | Simula |
| `--delete` | Remove no destino o que não existe na origem (**destrutivo**) |
| `-z` | Compressão durante a transferência |
| `-c` | Compara por checksum (mais lento) |
| `--exclude`, `--include` | Filtros |
| `--partial`, `--append-verify` | Retomar transferências grandes |
| `-e` | Comando remoto (ex.: SSH com opções) |
| `--link-dest=DIR` | Backups incrementais com hard links |

> [!warning] A barra final muda tudo
> `rsync -a origem/ destino/` copia o **conteúdo** de `origem` para `destino`. `rsync -a origem destino/` copia o **diretório** `origem` para dentro de `destino` (`destino/origem`). Combine isso com `--delete` e você pode apagar dados no lugar errado: **sempre simule com `-n` antes**.

### Backup incremental com hard links
```bash
hoje=$(date +%F)
rsync -a --delete --link-dest=/backup/ultimo /dados/ "/backup/$hoje/"
ln -sfn "/backup/$hoje" /backup/ultimo
```
Cada backup parece completo, mas arquivos inalterados são hard links ao anterior, economizando espaço.

### Túneis (port forwarding)
```bash
ssh -L 8080:localhost:80 ana@servidor        # local: acesse http://localhost:8080 → porta 80 do servidor
ssh -N -f -L 5433:db.interno:5432 ana@bastiao   # -N sem shell, -f em segundo plano
ssh -D 1080 ana@servidor                     # proxy SOCKS dinâmico
```

### Endurecimento básico do servidor (referência)
Em `/etc/ssh/sshd_config` (edite com cuidado e **mantenha uma sessão aberta** ao testar):
```text
PermitRootLogin no
PasswordAuthentication no        # só chaves (após confirmar que sua chave funciona!)
PubkeyAuthentication yes
```
```bash
sudo sshd -t                       # valida a configuração
sudo systemctl reload ssh          # (ou sshd); veja [[systemd e journalctl]]
```

> [!example] Backup remoto agendado
> Combine `rsync` com [[Cron e systemd timers]]: uma linha de cron como `0 2 * * * rsync -a --delete /dados/ web:/backup/dados/ >> ~/rsync.log 2>&1`, usando chave SSH **sem** passphrase restrita por `command=` em `authorized_keys`, ou um agente adequado.

## Armadilhas comuns
- **Permissões frouxas em `~/.ssh`** ou na chave privada: o SSH recusa a chave ("UNPROTECTED PRIVATE KEY FILE").
- **`scp -P` × `ssh -p`:** a letra da porta é diferente.
- **Barra final no `rsync`** e `--delete` sem simulação.
- **`StrictHostKeyChecking=no`** em scripts desativa uma proteção contra interceptação; prefira registrar a chave do host (`ssh-keyscan` com verificação).
- **Comandos remotos e aspas:** `ssh host "ls $VAR"` expande `$VAR` **localmente**; use aspas simples para expandir no servidor.
- **`ssh` dentro de laço `while read`:** consome o stdin; use `ssh -n`.
- **Sessões que "congelam":** use `ServerAliveInterval` ou o escape `~.`.
- **Bloquear-se do servidor** ao desativar senhas antes de testar a chave.
- **Copiar para locais como `/etc`** exige privilégios no destino.

## Exercícios

1. Gere um par de chaves Ed25519 e explique qual arquivo vai para o servidor.
2. Qual é a diferença entre `rsync -a a/ b/` e `rsync -a a b/`?
3. Como simular uma sincronização com `--delete` antes de executá-la?
4. Escreva uma entrada de `~/.ssh/config` para o apelido `web`.

> [!tip]- Gabarito
> 1. `ssh-keygen -t ed25519`; a chave **pública** (`.pub`) vai para `~/.ssh/authorized_keys` do servidor.
> 2. O primeiro copia o conteúdo de `a` para `b`; o segundo cria `b/a`.
> 3. Adicione `-n` (ou `--dry-run`): `rsync -avn --delete a/ b/`.
> 4. `Host web` / `HostName servidor.exemplo.com` / `User ana` / `IdentityFile ~/.ssh/id_ed25519`.

## Veja também
- [[Rede]]
- [[Compressão e backup]]
- [[Cron e systemd timers]]
- [[Segurança em scripts]]
- [[Permissões de arquivos - Linux Shell Bash]]
- [[MOC 06 - Administração]]
