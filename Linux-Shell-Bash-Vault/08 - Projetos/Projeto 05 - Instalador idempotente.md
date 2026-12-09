---
titulo: "Projeto 05 - Instalador idempotente"
aliases:
  - "Projeto 5 - Instalador idempotente"
tags:
  - "linuxshellbash"
  - "scripting"
tipo: "projeto"
nivel: "avancado"
relacionados:
  - "[[Padrões de scripts robustos]]"
  - "[[Gerenciadores de pacotes]]"
  - "[[MOC 08 - Projetos]]"
  - "[[set -euo pipefail]]"
  - "[[Permissões de arquivos - Linux Shell Bash]]"
---

# Projeto 05 - Instalador idempotente

## Objetivo
Escrever um instalador que pode ser executado várias vezes com o mesmo resultado: só altera o que está diferente, informa o que mudou, oferece um modo de verificação (`--check`) e consegue desfazer a instalação (`--uninstall`).

## Conceito
**Idempotência**: aplicar a operação uma ou várias vezes leva ao mesmo estado final. Em vez de "execute estes comandos", o script descreve o **estado desejado** e, para cada item, faz o ciclo:

```text
verificar estado atual → igual ao desejado? ──sim──▶ [ok]
                                  └─não──▶ [alterado] (aplica, exceto em --check)
```

Funções "garantir" (*ensure*) usadas:

| Função | Garante que… |
|---|---|
| `ensure_dir` | o diretório existe |
| `ensure_file` | o arquivo existe com o conteúdo e a permissão desejados |
| `ensure_file_once` | o arquivo existe (e **não** sobrescreve edições do usuário) |
| `ensure_link` | o link simbólico aponta para o alvo certo |
| `ensure_line` | uma linha está presente em um arquivo |
| `check_deps` | comandos necessários existem (apenas informa) |

O instalador usa um **prefixo configurável** (`PREFIX`, padrão `/tmp/lab-linux/meuapp`), então pode ser testado sem privilégios e sem tocar no sistema.

Conceitos: [[Padrões de scripts robustos]], [[Gerenciadores de pacotes]], [[Permissões de arquivos - Linux Shell Bash]], [[Parâmetros posicionais e shift]].

## Sintaxe / Exemplos comentados

### O script
Salve como `instala.sh`.

```bash
#!/usr/bin/env bash
# arquivo: instala.sh
# Instalador idempotente de um aplicativo de exemplo ("meuapp").
set -euo pipefail

readonly SCRIPT_NAME=${0##*/}
readonly VERSAO="1.0.0"
PREFIX=${PREFIX:-/tmp/lab-linux/meuapp}
RCFILE=${RCFILE:-$PREFIX/shellrc}          # arquivo de configuração de shell (de teste)

MODO=apply                                 # apply | check | uninstall
APPLY=1
alteracoes=0
ok_count=0

usage() {
  cat <<EOF
Uso: $SCRIPT_NAME [--check | --uninstall]
  (sem opção)   instala/atualiza, alterando apenas o que for necessário
  --check       só verifica; sai com 1 se houver algo a alterar
  --uninstall   remove o que foi instalado
Variáveis: PREFIX (padrão: $PREFIX), RCFILE (padrão: $RCFILE)
EOF
}

log_ok()     { printf '  [ok]       %s\n' "$*"; ok_count=$((ok_count + 1)); }
log_change() { printf '  [alterado] %s\n' "$*"; alteracoes=$((alteracoes + 1)); }
log_warn()   { printf '  [aviso]    %s\n' "$*" >&2; }
die()        { printf '%s: erro: %s\n' "$SCRIPT_NAME" "$1" >&2; exit "${2:-1}"; }

# ---------- funções "garantir" ----------
ensure_dir() {
  local dir=$1
  if [[ -d $dir ]]; then
    log_ok "diretório $dir"
  else
    log_change "criar diretório $dir"
    (( APPLY )) && mkdir -p -- "$dir"
  fi
  return 0
}

ensure_file() {                            # ensure_file DESTINO MODO  (conteúdo no stdin)
  local dest=$1 modo=$2 tmp
  tmp=$(mktemp)
  cat > "$tmp"
  if [[ -f $dest ]] && cmp -s -- "$tmp" "$dest" && [[ $(stat -c %a -- "$dest") == "$modo" ]]; then
    log_ok "arquivo $dest"
  else
    log_change "gravar $dest (modo $modo)"
    (( APPLY )) && install -m "$modo" -- "$tmp" "$dest"
  fi
  rm -f -- "$tmp"
  return 0
}

ensure_file_once() {                       # cria só se não existir (preserva edições)
  local dest=$1 modo=$2 tmp
  tmp=$(mktemp)
  cat > "$tmp"
  if [[ -e $dest ]]; then
    log_ok "arquivo (preservado) $dest"
  else
    log_change "criar $dest (modo $modo)"
    (( APPLY )) && install -m "$modo" -- "$tmp" "$dest"
  fi
  rm -f -- "$tmp"
  return 0
}

ensure_link() {                            # ensure_link LINK ALVO
  local link=$1 alvo=$2
  if [[ -L $link && $(readlink -- "$link") == "$alvo" ]]; then
    log_ok "link $link -> $alvo"
  else
    log_change "link $link -> $alvo"
    (( APPLY )) && ln -sfn -- "$alvo" "$link"
  fi
  return 0
}

ensure_line() {                            # ensure_line ARQUIVO LINHA
  local arq=$1 linha=$2
  if [[ -f $arq ]] && grep -qxF -- "$linha" "$arq"; then
    log_ok "linha presente em $arq"
  else
    log_change "acrescentar linha em $arq"
    (( APPLY )) && printf '%s\n' "$linha" >> "$arq"
  fi
  return 0
}

check_deps() {
  local dep
  for dep in "$@"; do
    if command -v "$dep" >/dev/null 2>&1; then
      log_ok "dependência $dep"
    else
      log_warn "dependência ausente: $dep (instale com o gerenciador de pacotes da sua distribuição)"
    fi
  done
}

# ---------- conteúdo a instalar ----------
conteudo_bin() {
  cat <<EOF
#!/usr/bin/env bash
# meuapp $VERSAO
CONF="\${MEUAPP_CONF:-$PREFIX/etc/meuapp.conf}"
[[ -r \$CONF ]] && . "\$CONF"
echo "meuapp $VERSAO — nível de log: \${log_level:-info}"
EOF
}

conteudo_conf() {
  cat <<'EOF'
# Configuração do meuapp (edite à vontade: este arquivo não é sobrescrito)
log_level=info
EOF
}

# ---------- operações ----------
instalar() {
  local versao_dir="$PREFIX/versions/$VERSAO"
  echo "Dependências:"
  check_deps tar cmp install
  echo "Estrutura:"
  ensure_dir "$PREFIX/bin"
  ensure_dir "$PREFIX/etc"
  ensure_dir "$versao_dir"
  echo "Arquivos:"
  conteudo_bin  | ensure_file      "$versao_dir/meuapp"    755
  conteudo_conf | ensure_file_once "$PREFIX/etc/meuapp.conf" 644
  echo "Links e ambiente:"
  ensure_link "$PREFIX/bin/meuapp" "$versao_dir/meuapp"
  ensure_line "$RCFILE" "export PATH=\"$PREFIX/bin:\$PATH\""
}

desinstalar() {
  echo "Removendo:"
  local item
  for item in "$PREFIX/bin/meuapp" "$PREFIX/versions"; do
    if [[ -e $item || -L $item ]]; then
      log_change "remover $item"
      (( APPLY )) && rm -rf -- "${item:?}"
    else
      log_ok "já removido: $item"
    fi
  done
  if [[ -f $RCFILE ]] && grep -qxF -- "export PATH=\"$PREFIX/bin:\$PATH\"" "$RCFILE"; then
    log_change "remover linha de $RCFILE"
    if (( APPLY )); then
      local tmp; tmp=$(mktemp)
      grep -vxF -- "export PATH=\"$PREFIX/bin:\$PATH\"" "$RCFILE" > "$tmp" || true
      cat "$tmp" > "$RCFILE"; rm -f -- "$tmp"
    fi
  else
    log_ok "linha do PATH já ausente"
  fi
  echo "(a configuração em $PREFIX/etc foi preservada)"
}

# ---------- principal ----------
case "${1:-}" in
  "")           MODO=apply ;;
  --check)      MODO=check; APPLY=0 ;;
  --uninstall)  MODO=uninstall ;;
  -h|--help)    usage; exit 0 ;;
  *)            usage >&2; exit 64 ;;
esac

case $PREFIX in
  ""|"/"|"/usr"|"/etc"|"$HOME") die "PREFIX inseguro: '$PREFIX'" 64 ;;
esac

echo "Modo: $MODO | PREFIX: $PREFIX"
mkdir -p -- "$(dirname -- "$RCFILE")" 2>/dev/null || true
case $MODO in
  uninstall) desinstalar ;;
  *)         instalar ;;
esac

echo "Resumo: $ok_count ok, $alteracoes alteração(ões)."
if [[ $MODO == check ]] && (( alteracoes > 0 )); then
  exit 1
fi
```

### Testar a idempotência
```bash
mkdir -p /tmp/lab-linux && cd /tmp/lab-linux || exit 1
chmod +x instala.sh

./instala.sh --check; echo "check -> $?"     # antes de instalar: mostra o que mudaria (código 1)
./instala.sh                                  # 1ª execução: várias alterações
./instala.sh                                  # 2ª execução: tudo [ok], 0 alterações
./instala.sh --check; echo "check -> $?"     # código 0

/tmp/lab-linux/meuapp/bin/meuapp              # usa o app instalado

# O usuário edita a configuração; reinstalar NÃO a sobrescreve:
echo 'log_level=debug' > /tmp/lab-linux/meuapp/etc/meuapp.conf
./instala.sh
/tmp/lab-linux/meuapp/bin/meuapp              # continua em debug

# Alguém altera o executável: o instalador corrige
echo '# lixo' >> /tmp/lab-linux/meuapp/versions/1.0.0/meuapp
./instala.sh --check; echo "check -> $?"     # detecta a divergência (código 1)
./instala.sh                                  # restaura

./instala.sh --uninstall
./instala.sh --uninstall                      # idempotente também
```

> [!example] Instalando em outro prefixo
> `PREFIX=/tmp/lab-linux/outro RCFILE=/tmp/lab-linux/outro/rc ./instala.sh`

> [!warning] Instalar no sistema
> Para instalar em `/opt/meuapp` ou `/usr/local`, você precisaria de privilégios (`sudo`). Revise o script, faça o `--check` primeiro e execute só em uma máquina de teste. O script recusa prefixos perigosos (`/`, `/usr`, `/etc`, `$HOME`).

> [!tip] Extensões sugeridas
> - Instalar dependências automaticamente com o gerenciador detectado ([[Gerenciadores de pacotes]]).
> - Criar uma unidade `systemd` com `ensure_file` e habilitar com `systemctl enable --now` apenas se necessário ([[systemd e journalctl]]).
> - Manter as versões anteriores em `versions/` e alternar com `ln -sfn` (*rollback* instantâneo).
> - Registrar as ações com `logger`.

## Armadilhas comuns
- **`(( APPLY )) && comando` como último comando de uma função** retorna 1 em `--check` e derruba o script com `set -e`; por isso cada função termina com `return 0`.
- **`((contador++))`** com valor zero também retorna 1; o script usa `x=$((x + 1))` ([[set -euo pipefail]]).
- **`ln -s` sem `-f`/`-n`** falha na segunda execução ou cria o link dentro do diretório alvo; use `ln -sfn`.
- **`echo "linha" >> arquivo` sem verificar** duplica a linha a cada execução: use `grep -qxF`.
- **Sobrescrever a configuração do usuário** é uma quebra de confiança: separe arquivos "gerenciados" (`ensure_file`) de "criados uma vez" (`ensure_file_once`).
- **`stat -c %a`** é GNU; no macOS/BSD use `stat -f %Lp` ([[Portabilidade de scripts]]).
- **Interromper no meio:** como cada passo é independente e verificável, reexecutar completa o trabalho.

## Exercícios

1. Adicione uma função `ensure_symlink_dir` ou reaproveite `ensure_link` para manter `PREFIX/current` apontando para a versão ativa.
2. Faça a instalação gravar um arquivo de versão e **atualizar** (trocar o link) quando `VERSAO` mudar.
3. Por que `ensure_file_once` não usa `cmp`?
4. Como transformar `--check` em um passo de CI que falha quando o ambiente está "fora do estado desejado"?

> [!tip]- Gabarito
> 1. `ensure_link "$PREFIX/current" "$versao_dir"` dentro de `instalar`.
> 2. Mude `VERSAO` para `1.1.0`: o novo diretório em `versions/` é criado e `ensure_link` troca o alvo de `bin/meuapp` (o `ln -sfn` substitui o link).
> 3. Porque o objetivo é **preservar** o arquivo se ele já existe, mesmo que o conteúdo tenha sido editado pelo usuário.
> 4. Execute `./instala.sh --check` na pipeline: o código de saída 1 indica divergência e falha o passo.

## Veja também
- [[Padrões de scripts robustos]]
- [[Gerenciadores de pacotes]]
- [[set -euo pipefail]]
- [[Permissões de arquivos - Linux Shell Bash]]
- [[MOC 08 - Projetos]]
