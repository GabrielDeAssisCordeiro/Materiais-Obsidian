---
titulo: "Projeto 01 - Script de backup"
aliases:
  - "Projeto 1 - Script de backup"
tags:
  - "linuxshellbash"
  - "backup"
tipo: "projeto"
nivel: "intermediario"
relacionados:
  - "[[Compressão e backup]]"
  - "[[Padrões de scripts robustos]]"
  - "[[MOC 08 - Projetos]]"
  - "[[SSH scp e rsync]]"
  - "[[getopts]]"
---

# Projeto 01 - Script de backup

## Objetivo
Construir um script de backup que compacta um diretório em `.tar.gz` com data e hora, verifica o resultado, gera um checksum, impede execuções simultâneas e remove backups antigos.

## Conceito
O projeto reúne conceitos de várias notas:

| Requisito | Técnica | Nota |
|---|---|---|
| Opções `-n`, `-k`, `-x` | `getopts` | [[getopts]] |
| Falhar cedo | Validação e `set -euo pipefail` | [[set -euo pipefail]] |
| Arquivo íntegro | Temporário + `tar -t` + `mv` atômico | [[Padrões de scripts robustos]] |
| Sem sobreposição | `flock` | [[Cron e systemd timers]] |
| Limpeza | `trap ... EXIT` | [[trap e limpeza]] |
| Rotação | `find -mtime` | [[find]] |
| Integridade | `sha256sum` | [[Compressão e backup]] |

**Requisitos funcionais**
1. `backup.sh [-n] [-k DIAS] [-x PADRÃO]... ORIGEM DESTINO`
2. Nome do arquivo: `backup-<nome-da-origem>-AAAAMMDD-HHMMSS.tar.gz`
3. Modo `-n` (simulação) que não grava nem apaga nada
4. Códigos de saída: `0` sucesso, `64` uso incorreto, `66` origem inexistente, `69` dependência ausente, `75` já em execução

## Sintaxe / Exemplos comentados

### Passo 1: ambiente de teste
```bash
mkdir -p /tmp/lab-linux/projeto1/{dados/docs,dados/src,destino}
cd /tmp/lab-linux/projeto1 || exit 1
echo "relatório" > dados/docs/relatorio.txt
echo "echo oi"   > dados/src/oi.sh
echo "cache"     > dados/src/cache.tmp
```

### Passo 2: o script
Salve como `backup.sh` e torne-o executável (`chmod +x backup.sh`).

```bash
#!/usr/bin/env bash
# arquivo: backup.sh
# Backup de um diretório em .tar.gz com verificação, checksum e rotação.
set -euo pipefail

readonly SCRIPT_NAME=${0##*/}
DRY_RUN=0
KEEP_DAYS=7
EXCLUDES=()

usage() {
  cat <<EOF
Uso: $SCRIPT_NAME [-n] [-k DIAS] [-x PADRÃO]... ORIGEM DESTINO
  -n         simulação (não grava nem apaga nada)
  -k DIAS    mantém os backups dos últimos DIAS dias (padrão: 7)
  -x PADRÃO  exclui o que casar com o padrão (repetível), ex.: -x '*.tmp'
  -h         esta ajuda
EOF
}

log() { printf '[%s] %s\n' "$(date '+%F %T')" "$*" >&2; }
die() { log "erro: $1"; exit "${2:-1}"; }

while getopts ':nk:x:h' opt; do
  case $opt in
    n)  DRY_RUN=1 ;;
    k)  KEEP_DAYS=$OPTARG ;;
    x)  EXCLUDES+=("--exclude=$OPTARG") ;;
    h)  usage; exit 0 ;;
    :)  die "a opção -$OPTARG requer um argumento" 64 ;;
    \?) die "opção inválida: -$OPTARG" 64 ;;
  esac
done
shift $((OPTIND - 1))
(( $# == 2 )) || { usage >&2; exit 64; }

ORIGEM=${1%/}
DESTINO=$2

[[ -n $ORIGEM ]]                || die "origem inválida" 64
[[ $KEEP_DAYS =~ ^[0-9]+$ ]]    || die "DIAS deve ser um inteiro" 64
[[ -d $ORIGEM ]]                || die "origem inexistente: $ORIGEM" 66
for dep in tar sha256sum find; do
  command -v "$dep" >/dev/null 2>&1 || die "dependência ausente: $dep" 69
done

base=$(basename -- "$ORIGEM")
nome="backup-${base}-$(date +%Y%m%d-%H%M%S).tar.gz"

if (( DRY_RUN )); then
  log "[simulação] criaria $DESTINO/$nome"
else
  mkdir -p -- "$DESTINO"
  # Bloqueio: impede duas execuções simultâneas no mesmo destino
  if command -v flock >/dev/null 2>&1; then
    exec 9>"$DESTINO/.backup.lock"
    flock -n 9 || die "outra execução em andamento" 75
  fi

  tmp=$(mktemp "$DESTINO/.tmp.XXXXXX")
  trap 'rm -f -- "$tmp"' EXIT

  log "compactando $ORIGEM"
  tar -czf "$tmp" "${EXCLUDES[@]+"${EXCLUDES[@]}"}" \
      -C "$(dirname -- "$ORIGEM")" -- "$base"
  tar -tzf "$tmp" >/dev/null                 # confere se o arquivo é legível
  chmod 640 "$tmp"
  mv -- "$tmp" "$DESTINO/$nome"              # publicação atômica (mesmo sistema de arquivos)
  ( cd "$DESTINO" && sha256sum "$nome" > "$nome.sha256" )
  log "backup criado: $DESTINO/$nome"
fi

# Rotação: backups desta origem mais antigos que KEEP_DAYS dias
if [[ -d $DESTINO ]]; then
  while IFS= read -r -d '' velho; do
    if (( DRY_RUN )); then
      log "[simulação] removeria $velho"
    else
      rm -f -- "$velho"
      log "removido (antigo): $velho"
    fi
  done < <(find "$DESTINO" -maxdepth 1 -type f \
             \( -name "backup-${base}-*.tar.gz" -o -name "backup-${base}-*.tar.gz.sha256" \) \
             -mtime +"$KEEP_DAYS" -print0)
fi
```

### Passo 3: usar e conferir
```bash
./backup.sh -n -x '*.tmp' dados destino          # simulação
./backup.sh -x '*.tmp' dados destino             # backup real, excluindo *.tmp
ls -l destino
sha256sum -c destino/*.sha256                    # verifica a integridade (precisa estar na pasta: veja abaixo)
( cd destino && sha256sum -c ./*.sha256 )        # forma correta
tar -tzf destino/backup-dados-*.tar.gz           # lista o conteúdo (não deve ter cache.tmp)
```

### Passo 4: testar a restauração
```bash
mkdir -p restaurado
tar -xzf destino/backup-dados-*.tar.gz -C restaurado
diff -r dados restaurado/dados --exclude='*.tmp' && echo "restauração idêntica"
```

### Passo 5: testar a rotação
```bash
touch -d '10 days ago' destino/backup-dados-20000101-000000.tar.gz
./backup.sh -n -k 7 dados destino               # deve listar o arquivo antigo para remoção
./backup.sh -k 7 dados destino                  # remove de fato
```

### Passo 6: agendar
Com [[Cron e systemd timers]]:
```cron
0 2 * * * /home/ana/bin/backup.sh -k 14 -x '*.tmp' /home/ana/dados /mnt/backup >> /home/ana/backup.log 2>&1
```

> [!tip] Extensões sugeridas
> - Copiar o resultado para outro host com `rsync` ([[SSH scp e rsync]]).
> - Opção `-c zst` para escolher o compressor.
> - Mensagem para o journal com `logger` ([[Logs do sistema]]).
> - Manter também um backup mensal (rotação em camadas).

## Armadilhas comuns
- **Backup dentro da própria origem** (destino sob `ORIGEM`): o `tar` tentará incluir o arquivo em construção.
- **`mv` entre sistemas de arquivos diferentes** não é atômico: mantenha o temporário **dentro do destino** (como no script).
- **Rotação sem simulação:** sempre teste com `-n` antes de configurar o agendamento.
- **Backup sem teste de restauração** é apenas esperança.
- **Dados em uso** (bancos de dados) exigem ferramentas de *dump* próprias.
- **`-mtime +7`** significa "mais de 7 dias completos", ou seja, 8 dias ou mais.

## Exercícios

1. Adicione a opção `-q` (silencioso) que suprime os logs de informação, mantendo os erros.
2. Faça o script recusar um `DESTINO` que esteja dentro de `ORIGEM`.
3. Altere a rotação para manter os **N** backups mais recentes (em vez de uma idade em dias).
4. Acrescente a opção `-r HOST:CAMINHO` que envia o backup com `rsync` após criá-lo.

> [!tip]- Gabarito
> 1. Em `getopts ':nk:x:qh'` trate `q) QUIET=1 ;;` e altere `log()` para só imprimir quando `QUIET=0` ou quando for chamada por `die`.
> 2. Compare caminhos reais: `[[ $(realpath -m -- "$DESTINO")/ == "$(realpath -- "$ORIGEM")"/* ]] && die "destino dentro da origem" 64`.
> 3. `ls -1t "$DESTINO"/backup-"$base"-*.tar.gz | tail -n +$((N + 1)) | xargs -r rm -f --` (e remova os `.sha256` correspondentes).
> 4. `rsync -a -- "$DESTINO/$nome" "$DESTINO/$nome.sha256" "$REMOTO/"` após a criação, tratando falhas com `die`.

## Veja também
- [[Compressão e backup]]
- [[SSH scp e rsync]]
- [[Padrões de scripts robustos]]
- [[getopts]]
- [[MOC 08 - Projetos]]
