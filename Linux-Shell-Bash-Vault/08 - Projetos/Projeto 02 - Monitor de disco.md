---
titulo: "Projeto 02 - Monitor de disco"
aliases:
  - "Projeto 2 - Monitor de disco"
tags:
  - "linuxshellbash"
  - "discos"
tipo: "projeto"
nivel: "intermediario"
relacionados:
  - "[[Discos e sistemas de arquivos]]"
  - "[[Cron e systemd timers]]"
  - "[[MOC 08 - Projetos]]"
  - "[[Logs do sistema]]"
  - "[[Códigos de saída]]"
---

# Projeto 02 - Monitor de disco

## Objetivo
Criar um monitor que verifica o uso de disco de um ou mais caminhos, classifica o estado (OK, ALERTA, CRÍTICO) e devolve um código de saída utilizável por agendadores e sistemas de monitoramento.

## Conceito
O script usa `df -P` (saída **POSIX**, uma linha por sistema de arquivos, sem quebras) para obter o percentual de uso. O **código de saída** reflete a pior situação encontrada, no estilo de plugins de monitoramento:

| Código | Significado |
|---|---|
| `0` | Todos OK |
| `1` | Pelo menos um em ALERTA (`>= -w`) |
| `2` | Pelo menos um CRÍTICO (`>= -c`) |
| `3` | Erro de uso ou caminho inexistente |

Conceitos usados: [[Discos e sistemas de arquivos]], [[getopts]], [[Arrays - Linux Shell Bash]], [[Códigos de saída]], [[Substituição de processos]].

## Sintaxe / Exemplos comentados

### O script
Salve como `monitor_disco.sh`.

```bash
#!/usr/bin/env bash
# arquivo: monitor_disco.sh
# Verifica o uso de disco e sai com 0 (OK), 1 (alerta), 2 (crítico) ou 3 (erro).
set -euo pipefail

readonly SCRIPT_NAME=${0##*/}
WARN=80
CRIT=90

usage() {
  cat <<EOF
Uso: $SCRIPT_NAME [-w PCT] [-c PCT] [CAMINHO...]
  -w PCT   limite de alerta em % de uso (padrão: 80)
  -c PCT   limite crítico em % de uso (padrão: 90)
  Sem CAMINHO, verifica "/".
Códigos de saída: 0 OK, 1 alerta, 2 crítico, 3 erro.
EOF
}

die() { printf '%s: erro: %s\n' "$SCRIPT_NAME" "$1" >&2; exit 3; }
is_int() { [[ $1 =~ ^[0-9]+$ ]]; }

while getopts ':w:c:h' opt; do
  case $opt in
    w)  WARN=$OPTARG ;;
    c)  CRIT=$OPTARG ;;
    h)  usage; exit 0 ;;
    :)  die "a opção -$OPTARG requer um argumento" ;;
    \?) die "opção inválida: -$OPTARG" ;;
  esac
done
shift $((OPTIND - 1))

is_int "$WARN" && is_int "$CRIT" || die "os limites devem ser inteiros"
(( WARN < CRIT && CRIT <= 100 )) || die "é preciso WARN < CRIT <= 100"

caminhos=("$@")
(( ${#caminhos[@]} > 0 )) || caminhos=(/)

gib() { awk -v k="$1" 'BEGIN { printf "%.1f", k / 1048576 }'; }

pior=0
for c in "${caminhos[@]}"; do
  if [[ ! -e $c ]]; then
    printf '%-9s %s: caminho inexistente\n' "ERRO" "$c"
    (( pior < 3 )) && pior=3
    continue
  fi

  # df -P: Filesystem 1024-blocks Used Available Capacity Mounted-on
  read -r _ total _ livre pct ponto < <(df -Pk -- "$c" | awk 'NR == 2')
  pct=${pct%\%}

  if   (( pct >= CRIT )); then estado="CRITICO"; codigo=2
  elif (( pct >= WARN )); then estado="ALERTA";  codigo=1
  else                         estado="OK";      codigo=0
  fi
  (( codigo > pior )) && pior=$codigo

  printf '%-9s %-20s %3d%% usado, %s GiB livres de %s GiB (montado em %s)\n' \
    "$estado" "$c" "$pct" "$(gib "$livre")" "$(gib "$total")" "$ponto"
done

exit "$pior"
```

### Usar
```bash
chmod +x monitor_disco.sh
./monitor_disco.sh                       # verifica "/"
./monitor_disco.sh / /tmp /home          # vários caminhos
./monitor_disco.sh -w 50 -c 70 /tmp      # limites personalizados
echo "código: $?"

./monitor_disco.sh -w 1 -c 99 /          # força ALERTA para testar (código 1)
./monitor_disco.sh -w 0 -c 1 /           # força CRÍTICO (código 2)
./monitor_disco.sh /nao/existe           # erro (código 3)
```

### Integração com o agendador
```bash
# Registra em log somente quando não está tudo OK
./monitor_disco.sh -w 80 -c 90 / /var >/tmp/lab-linux/disco.out || \
  logger -t monitor_disco -p user.warning "disco em estado anormal: $(tr '\n' ';' < /tmp/lab-linux/disco.out)"
```
Em [[Cron e systemd timers]]:
```cron
*/15 * * * * /home/ana/bin/monitor_disco.sh -w 80 -c 90 / /var >> /home/ana/disco.log 2>&1
```

### Gerando um teste de verdade (arquivo de lastro)
```bash
mkdir -p /tmp/lab-linux/projeto2
fallocate -l 100M /tmp/lab-linux/projeto2/lastro.bin 2>/dev/null || \
  dd if=/dev/zero of=/tmp/lab-linux/projeto2/lastro.bin bs=1M count=100 status=none
./monitor_disco.sh /tmp/lab-linux/projeto2
rm -f /tmp/lab-linux/projeto2/lastro.bin
```

> [!tip] Extensões sugeridas
> - Verificar também **inodes** (`df -Pi`).
> - Listar os 5 maiores diretórios quando CRÍTICO (`du -xh --max-depth=2 | sort -rh | head`).
> - Enviar a notificação por e-mail (`mail`) ou webhook com `curl` ([[Rede]]).
> - Saída em JSON (`-j`) para ferramentas de monitoramento.

## Armadilhas comuns
- **Parsear `df` sem `-P`:** linhas longas (nomes de dispositivos) quebram em duas e desalinham colunas.
- **Pontos de montagem com espaços:** `read` coloca o restante da linha na última variável (`ponto`), por isso ela vem por último.
- **Pseudo-sistemas de arquivos** (`tmpfs`, `devtmpfs`) aparecem em `df` sem argumentos; ao passar caminhos explícitos o problema não ocorre.
- **`df` mostra o espaço do sistema de arquivos**, não o de um diretório (use `du` para isso).
- **Percentual de `df`** arredonda para cima; `99%` pode significar ainda alguns MiB livres.
- **`(( pior < 3 )) && pior=3`** com `set -e`: um `&&` com teste falso no meio da lista **não** dispara `-e`, mas o último comando da função/script pode retornar 1; por isso o script termina com `exit "$pior"`.

## Exercícios

1. Adicione a opção `-i` para também reportar o uso de inodes.
2. Faça o script imprimir apenas os problemas quando receber `-q`.
3. Como o script se comportaria se `-w 90 -c 80` fosse informado? Onde isso é tratado?
4. Adapte-o para ler a lista de caminhos de um arquivo (um por linha) com `-f ARQUIVO`.

> [!tip]- Gabarito
> 1. Use `df -Pi -- "$c" | awk 'NR == 2'` e extraia a coluna `IUse%` (5ª) da mesma forma que o percentual de blocos.
> 2. Com `QUIET=1`, só chame o `printf` quando `codigo > 0`.
> 3. Seria rejeitado: a verificação `(( WARN < CRIT && CRIT <= 100 ))` chama `die` com código 3.
> 4. `f) mapfile -t caminhos < "$OPTARG" ;;` e, após `shift`, só use `caminhos=("$@")` se o arquivo não foi informado.

## Veja também
- [[Discos e sistemas de arquivos]]
- [[Cron e systemd timers]]
- [[Logs do sistema]]
- [[Códigos de saída]]
- [[MOC 08 - Projetos]]
