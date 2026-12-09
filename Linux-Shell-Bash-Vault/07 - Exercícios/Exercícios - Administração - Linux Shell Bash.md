---
titulo: "Exercícios - Administração - Linux Shell Bash"
aliases:
  - "Exercícios Administração"
tags:
  - "linuxshellbash"
  - "exercicios"
  - "administracao"
tipo: "exercicio"
nivel: "intermediario"
relacionados:
  - "[[MOC 06 - Administração]]"
  - "[[MOC 07 - Exercícios]]"
  - "[[MOC 08 - Projetos]]"
  - "[[Compressão e backup]]"
  - "[[Logs do sistema]]"
  - "[[Exercícios - Bash Avançado - Linux Shell Bash]]"
  - "[[Flashcards - Administração]]"
---

# Exercícios - Administração - Linux Shell Bash

## Objetivo
Praticar diagnóstico de disco, compressão e sincronização, agendamento, análise de logs e roteiro de diagnóstico de rede, sempre em um diretório de laboratório.

## Conceito
Revise antes: [[Discos e sistemas de arquivos]], [[Compressão e backup]], [[SSH scp e rsync]], [[Cron e systemd timers]], [[systemd e journalctl]], [[Logs do sistema]] e [[Rede]].

## Sintaxe / Exemplos comentados

### Preparação do laboratório
```bash
mkdir -p /tmp/lab-linux/ex-adm && cd /tmp/lab-linux/ex-adm || exit 1
mkdir -p dados/{pequeno,medio,grande}
dd if=/dev/zero of=dados/pequeno/a.bin bs=1M count=1 status=none
dd if=/dev/zero of=dados/medio/b.bin   bs=1M count=2 status=none
dd if=/dev/zero of=dados/grande/c.bin  bs=1M count=5 status=none
echo "texto" > dados/leia-me.txt
```
Os exercícios 3 e 4 trazem apenas consultas ou texto; nada altera o sistema.

## Armadilhas comuns
- Rodar `rsync --delete` sem simulação (`-n`) antes.
- Esquecer que `cron` usa um ambiente mínimo.
- Tirar conclusões de rede apenas com `ping` (ICMP pode estar bloqueado).

## Exercícios

### Exercício 1 — Disco e espaço (básico a intermediário)
a) Mostre o tamanho total de `dados` e o de cada subdiretório, ordenados do maior para o menor.
b) Encontre o **maior arquivo** dentro de `dados`.
c) Mostre o uso de espaço e de **inodes** do sistema de arquivos onde está `/tmp`.
d) Explique por que o `df` pode indicar disco cheio mesmo que a soma do `du` seja menor.

> [!tip]- Gabarito
> a) `du -sh dados` e `du -h --max-depth=1 dados | sort -rh` (a primeira linha é o total).
> b) `find dados -type f -printf '%s %p\n' | sort -rn | head -n 1` (GNU) ou `ls -lS dados/*/* | head -n 1`; resposta esperada: `dados/grande/c.bin` (5 MiB).
> c) `df -h /tmp` e `df -i /tmp`.
> d) Arquivos apagados que ainda estão **abertos** por processos continuam ocupando espaço; também podem faltar inodes ou haver outros pontos de montagem (use `lsof +L1` para investigar).

### Exercício 2 — tar, compressão e rsync (intermediário)
a) Crie `dados.tar.gz` **excluindo** o diretório `pequeno` e liste o conteúdo para conferir.
b) Extraia **somente** `dados/leia-me.txt` em um diretório `restaura/`.
c) Gere o `sha256` do pacote e verifique-o.
d) Sincronize `dados/` para `copia/` com `rsync -a`, mas **simule** antes. Depois altere um arquivo, repita e confirme que só ele é transferido. (Se `rsync` não estiver instalado, descreva o resultado esperado.)

> [!tip]- Gabarito
> a) `tar -czf dados.tar.gz --exclude='dados/pequeno' dados && tar -tzf dados.tar.gz` (não deve listar `pequeno`).
> b) `mkdir -p restaura && tar -xzf dados.tar.gz -C restaura dados/leia-me.txt`
> c) `sha256sum dados.tar.gz > dados.tar.gz.sha256 && sha256sum -c dados.tar.gz.sha256`
> d) `rsync -avn dados/ copia/` (simulação), `rsync -av dados/ copia/` (real); depois `echo mais >> dados/leia-me.txt; rsync -av dados/ copia/` lista apenas `leia-me.txt`. A **barra final** em `dados/` copia o conteúdo, não o diretório.

### Exercício 3 — Agendamento (intermediário)
a) Escreva as linhas de crontab para: (1) a cada 10 minutos, das 8h às 18h, de segunda a sexta; (2) todo dia 1 às 03:00; (3) todo domingo às 02:30; (4) uma vez, ao iniciar o sistema.
b) Interprete: `*/15 9-17 * * 1-5`.
c) Escreva o `OnCalendar` equivalente a "dias úteis às 08:30" e diga como validar a expressão.
d) Cite duas razões pelas quais um script funciona no terminal e falha no cron.

> [!tip]- Gabarito
> a) (1) `*/10 8-18 * * 1-5 comando`; (2) `0 3 1 * * comando`; (3) `30 2 * * 0 comando`; (4) `@reboot comando`.
> b) A cada 15 minutos, entre 9h e 17h45 (última execução 17:45), de segunda a sexta.
> c) `OnCalendar=Mon..Fri *-*-* 08:30:00`; valide com `systemd-analyze calendar "Mon..Fri *-*-* 08:30:00"`.
> d) `PATH` e variáveis de ambiente mínimos (sem aliases nem arquivos de perfil) e caminhos relativos ou dependência de diretório atual; também `%` sem escape e falta de redirecionamento de saída.

### Exercício 4 — Logs e rede (intermediário a avançado)
Crie o log de teste:
```bash
cat > auth.log <<'EOF'
Nov 18 10:00:01 srv sshd[101]: Failed password for root from 203.0.113.5 port 4022 ssh2
Nov 18 10:00:03 srv sshd[101]: Failed password for root from 203.0.113.5 port 4022 ssh2
Nov 18 10:01:10 srv sshd[102]: Accepted publickey for ana from 198.51.100.7 port 5511 ssh2
Nov 18 10:02:00 srv sshd[103]: Failed password for invalid user admin from 203.0.113.9 port 6000 ssh2
EOF
```
a) Conte as falhas de login por IP, da maior para a menor.
b) Liste usuário e IP dos acessos **aceitos**.
c) Escreva a sequência de comandos (da camada mais baixa para a mais alta) para diagnosticar "não consigo abrir um site".
d) Como enviar uma mensagem com a etiqueta `meuscript` ao journal e consultá-la?

> [!tip]- Gabarito
> a) `grep 'Failed password' auth.log | grep -oE 'from [0-9.]+' | sort | uniq -c | sort -rn` → `203.0.113.5` (2), `203.0.113.9` (1).
> b) `awk '/Accepted/ {print $9, $11}' auth.log` → `ana 198.51.100.7`.
> c) `ip -br addr` (tenho IP?), `ip route` (rota padrão?), `ping -c 2 <gateway>`, `ping -c 2 1.1.1.1` (internet por IP), `dig +short exemplo.com` (DNS), `curl -sS -o /dev/null -w '%{http_code}\n' https://exemplo.com` (serviço).
> d) `logger -t meuscript "olá"` e `journalctl -t meuscript -n 5`.

## Veja também
- [[MOC 06 - Administração]]
- [[Compressão e backup]]
- [[Logs do sistema]]
- [[Exercícios - Bash Avançado - Linux Shell Bash]]
- [[Flashcards - Administração]]
- [[MOC 07 - Exercícios]]
