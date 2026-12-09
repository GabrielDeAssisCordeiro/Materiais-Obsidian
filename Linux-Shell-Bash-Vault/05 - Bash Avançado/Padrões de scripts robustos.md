---
titulo: "Padrões de scripts robustos"
aliases: []
tags:
  - "linuxshellbash"
  - "scripting"
  - "boas-praticas"
tipo: "conceito"
nivel: "avancado"
relacionados:
  - "[[set -euo pipefail]]"
  - "[[trap e limpeza]]"
  - "[[getopts]]"
  - "[[MOC 05 - Bash Avançado]]"
  - "[[Guia de estilo]]"
  - "[[Segurança em scripts]]"
  - "[[MOC 08 - Projetos]]"
---

# Padrões de scripts robustos

## Objetivo
Reunir os padrões que tornam um script confiável em produção: validação, limpeza, bloqueio, *dry-run*, logs, idempotência e código de saída significativo.

## Conceito
Um script robusto:

1. **Falha cedo e com clareza** (valida entradas e dependências).
2. **Limpa depois de si** (temporários removidos em qualquer saída).
3. **É seguro de reexecutar** (*idempotente*) e evita **execuções simultâneas**.
4. **Permite simular** (`--dry-run`) antes de alterar algo.
5. **Registra** o que faz (logs com data/hora, no stderr).
6. **Escreve de forma atômica** (grava em temporário e só então `mv`).
7. **Retorna códigos de saída** consistentes.

| Padrão | Ferramenta/técnica |
|---|---|
| Modo estrito | `set -euo pipefail` ([[set -euo pipefail]]) |
| Limpeza | `trap cleanup EXIT` ([[trap e limpeza]]) |
| Opções | `getopts` ([[getopts]]) |
| Temporários | `mktemp`, `mktemp -d` |
| Bloqueio | `flock` ou `mkdir` atômico |
| Atomicidade | gravar em `arquivo.tmp` e `mv -f` no mesmo sistema de arquivos |
| Idempotência | verificar o estado antes (`mkdir -p`, `ln -sfn`, `grep -q || ...`) |
| Dependências | `command -v` |
| Diretório do script | `$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)` |

## Sintaxe / Exemplos comentados

### Modelo completo (copie e adapte)
```bash
#!/usr/bin/env bash
#
# modelo.sh — copia arquivos para um diretório de saída, com dry-run e log.
# Uso: modelo.sh [-n] [-v] [-o DIR] ARQUIVO...
#
set -euo pipefail

readonly SCRIPT_NAME="${0##*/}"
readonly LOCK_FILE="/tmp/lab-linux/${SCRIPT_NAME}.lock"

DRY_RUN=0
VERBOSE=0
OUT_DIR="."
TMP_DIR=""

usage() {
  cat <<EOF
Uso: $SCRIPT_NAME [-n] [-v] [-o DIR] ARQUIVO...
  -n      simula (não altera nada)
  -v      modo verboso
  -o DIR  diretório de saída (padrão: .)
  -h      ajuda
EOF
}

log()   { printf '[%s] %s\n' "$(date +%T)" "$*" >&2; }
debug() { if (( VERBOSE )); then log "DEBUG: $*"; fi; }
die()   { printf '%s: erro: %s\n' "$SCRIPT_NAME" "$1" >&2; exit "${2:-1}"; }

cleanup() {
  local rc=$?
  if [[ -n $TMP_DIR && -d $TMP_DIR ]]; then
    rm -rf -- "$TMP_DIR"
  fi
  return "$rc"
}
trap cleanup EXIT
trap 'exit 130' INT
trap 'exit 143' TERM

require() { command -v "$1" >/dev/null 2>&1 || die "dependência ausente: $1" 69; }

run() {                                   # executa ou apenas mostra (dry-run)
  if (( DRY_RUN )); then
    log "[dry-run] $*"
  else
    "$@"
  fi
}

parse_args() {
  local opt
  while getopts ':nvo:h' opt; do
    case $opt in
      n) DRY_RUN=1 ;;
      v) VERBOSE=1 ;;
      o) OUT_DIR=$OPTARG ;;
      h) usage; exit 0 ;;
      :) die "a opção -$OPTARG requer um argumento" 64 ;;
      \?) die "opção inválida: -$OPTARG" 64 ;;
    esac
  done
  shift $((OPTIND - 1))
  (( $# >= 1 )) || { usage >&2; exit 64; }
  ARQUIVOS=("$@")
}

main() {
  parse_args "$@"
  require cp
  require flock

  mkdir -p /tmp/lab-linux
  exec 9>"$LOCK_FILE"
  flock -n 9 || die "já existe outra execução em andamento" 75

  [[ -d $OUT_DIR ]] || die "diretório de saída inexistente: $OUT_DIR" 66
  TMP_DIR=$(mktemp -d)

  local f nome
  for f in "${ARQUIVOS[@]}"; do
    if [[ ! -r $f ]]; then
      log "ignorando (ilegível): $f"
      continue
    fi
    nome=${f##*/}
    debug "processando $f"
    run cp -- "$f" "$TMP_DIR/$nome"             # grava no temporário
    run mv -f -- "$TMP_DIR/$nome" "$OUT_DIR/$nome"   # publica de forma atômica (mesmo FS)
  done
  log "concluído"
}

main "$@"
```

Teste:
```bash
mkdir -p /tmp/lab-linux/robusto/saida && cd /tmp/lab-linux/robusto || exit 1
echo "a" > a.txt; echo "b" > b.txt
# (salve o modelo como modelo.sh e torne-o executável)
./modelo.sh -n -v -o saida a.txt b.txt       # só simula
./modelo.sh -o saida a.txt b.txt             # executa
ls saida
```
O `TMP_DIR` fica em `/tmp`; se estiver em outro sistema de arquivos que o destino, o `mv` não é atômico (copia e apaga). Para atomicidade total, crie o temporário no **mesmo diretório** do destino.

### Idempotência
```bash
mkdir -p "$dir"                                       # não falha se existir
ln -sfn "$alvo" "$link"                               # recria o link sem erro
grep -qxF 'linha' arquivo || echo 'linha' >> arquivo  # acrescenta só se faltar
id aluno >/dev/null 2>&1 || sudo useradd aluno        # cria só se não existir
```

### Localizar o diretório do próprio script
```bash
SCRIPT_DIR=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
source "$SCRIPT_DIR/lib/funcoes.sh"
```

### Tentativas com espera (retry)
```bash
retry() {
  local max=$1 espera=$2; shift 2
  local n=1
  until "$@"; do
    (( n >= max )) && return 1
    log "tentativa $n falhou; aguardando ${espera}s"
    sleep "$espera"
    n=$((n + 1))
  done
}
retry 3 2 curl -fsS https://exemplo.com/saude >/dev/null
```

### Escrita atômica de arquivos
```bash
tmp=$(mktemp "$(dirname -- "$destino")/.tmp.XXXXXX")  # no mesmo diretório do destino
gerar_conteudo > "$tmp"
mv -f -- "$tmp" "$destino"                            # troca atômica
```

### Códigos de saída consistentes
Defina e documente: `0` sucesso, `64` uso incorreto, `66` entrada inexistente, `69` serviço/dependência indisponível, `75` falha temporária (ex.: bloqueio), etc. (valores inspirados em `sysexits.h`).

> [!tip] Testes
> Use `bats` (Bash Automated Testing System) ou testes simples com `diff` para validar scripts. Teste o caminho **de erro**, não só o feliz.

## Armadilhas comuns
- **Bloqueio por `[ -f lock ]` e depois `touch`:** não é atômico (corrida). Use `flock` ou `mkdir`.
- **Lock órfão:** arquivos `lock` ficam após um `kill -9`; `flock` libera ao fechar o descritor (processo termina), `mkdir` não.
- **`mv` entre sistemas de arquivos** não é atômico.
- **Logs no stdout** misturam-se à saída útil; envie logs ao stderr.
- **Dry-run incompleto:** todo comando que altera estado deve passar por `run`.
- **Idempotência parcial:** reexecutar após falha no meio deve completar o trabalho, não duplicá-lo.
- **Excesso de engenharia:** para três linhas, o modelo completo é exagero; use a quantidade de robustez adequada ao risco.

## Exercícios

1. Adapte o modelo para aceitar também `-q` (silencioso) e usar `/tmp/lab-linux/saida` como padrão.
2. Por que usar `flock` em vez de `[ -f lock ] || touch lock`?
3. Escreva uma linha idempotente que acrescente `export EDITOR=nano` ao `~/.bashrc` apenas se ainda não existir (teste em uma cópia).
4. O que torna a escrita "atômica" ao usar `mktemp` + `mv`?

> [!tip]- Gabarito
> 1. Inclua `q` em `getopts ':nvqo:h'`, defina `QUIET=0`, trate `q) QUIET=1 ;;` e ajuste `log()` para respeitar `QUIET`; `OUT_DIR=/tmp/lab-linux/saida`.
> 2. `[ -f ] || touch` tem uma janela de corrida entre a verificação e a criação; `flock` é atômico e liberado automaticamente.
> 3. `grep -qxF 'export EDITOR=nano' arquivo || echo 'export EDITOR=nano' >> arquivo`
> 4. Os leitores veem o arquivo antigo ou o novo completo, nunca um parcial, pois `mv` no mesmo sistema de arquivos é uma operação única (renomeação).

## Veja também
- [[set -euo pipefail]]
- [[trap e limpeza]]
- [[getopts]]
- [[Guia de estilo]]
- [[Segurança em scripts]]
- [[MOC 08 - Projetos]]
- [[MOC 05 - Bash Avançado]]
