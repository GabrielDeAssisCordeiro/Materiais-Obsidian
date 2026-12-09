---
titulo: "Portabilidade de scripts"
aliases: []
tags:
  - "linuxshellbash"
  - "scripting"
  - "boas-praticas"
tipo: "conceito"
nivel: "avancado"
relacionados:
  - "[[Tipos de shell]]"
  - "[[shellcheck]]"
  - "[[MOC 05 - Bash Avançado]]"
  - "[[Guia de estilo]]"
  - "[[Distribuições Linux]]"
---

# Portabilidade de scripts

## Objetivo
Decidir entre escrever para **Bash**, **POSIX sh** ou outros ambientes, e evitar as diferenças mais comuns entre shells, versões e sistemas (GNU/Linux, BSD, macOS, BusyBox).

## Conceito
A portabilidade tem três eixos:

1. **Shell:** Bash × POSIX `sh` (Dash, BusyBox `ash`) × Zsh × ksh.
2. **Versão do Bash:** o macOS inclui o **Bash 3.2** (por questões de licença); Linux moderno traz 5.x.
3. **Utilitários:** GNU coreutils/findutils × BSD (macOS, FreeBSD) × BusyBox (Alpine, sistemas embarcados).

> [!tip] Decisão prática
> - Se o script roda em **ambientes controlados** (seus servidores, contêineres): escreva em **Bash** e declare `#!/usr/bin/env bash`.
> - Se precisa funcionar em **qualquer Unix** (instaladores, scripts de inicialização, imagens mínimas): escreva **POSIX sh** (`#!/bin/sh`) e teste com Dash.
> - Nunca declare `#!/bin/sh` e use recursos do Bash.

### Bashismos comuns e alternativas POSIX
| Bashismo | Alternativa POSIX |
|---|---|
| `[[ ... ]]` | `[ ... ]` com aspas; `case` para padrões |
| `==` em testes | `=` |
| `[[ $x =~ re ]]` | `expr`, `grep -E`, `sed` ou `case` |
| `echo -e`, `echo -n` | `printf` |
| `function nome { }` | `nome() { }` |
| Arrays (`arr=(a b)`) | Parâmetros posicionais (`set --`), strings com delimitadores |
| `${v//a/b}`, `${v^^}`, `${v:0:3}` | `sed`, `tr`, `cut`, `expr` |
| `<<<` | `printf '%s\n' "$x" \| cmd` ou here-doc |
| `<( )` | Arquivos temporários ou `mkfifo` |
| `&>`, `\|&` | `> arq 2>&1`, `2>&1 \|` |
| `{1..5}` | `seq 1 5`, laço `while` |
| `for ((i=0;i<n;i++))` | `i=0; while [ "$i" -lt "$n" ]; do ...; i=$((i+1)); done` |
| `source arq` | `. arq` |
| `local` (formalmente não-POSIX) | Dash/BusyBox/Bash/Zsh aceitam; aceitável na prática |
| `read -p`, `-s`, `-t`, `-n` | `printf` + `read -r`; `stty -echo` |
| `$RANDOM`, `$SECONDS`, `$BASH_SOURCE` | `awk`, `date +%s`, `$0` |
| `set -o pipefail` | Presente apenas em POSIX 2024; evite em `sh` antigo |
| `$'...'` | `printf` |

### Diferenças de utilitários (GNU × BSD/macOS)
| Tarefa | GNU/Linux | BSD/macOS |
|---|---|---|
| `sed -i` | `sed -i 's/a/b/' f` | `sed -i '' 's/a/b/' f` |
| Data relativa | `date -d '1 day ago'` | `date -v-1d` |
| Caminho absoluto | `readlink -f` | `realpath` (recente) ou `cd`+`pwd -P` |
| `stat` | `stat -c %s f` | `stat -f %z f` |
| `grep -P` | Disponível | Normalmente ausente |
| `xargs -r` | Disponível | Padrão já não executa sem entrada |
| `find -printf` | Disponível | Ausente |
| `sort -h`, `sort -V` | Disponíveis | Variam |
| `cp -a`, `ls --color` | Disponíveis | `cp -pR`, `ls -G` |

## Sintaxe / Exemplos comentados

```bash
#!/bin/sh
# Script POSIX: funciona em Dash, BusyBox ash, Bash (modo sh), ksh

set -eu                                  # pipefail NÃO é garantido em sh antigos

msg() { printf '%s\n' "$*"; }            # printf em vez de echo

if command -v curl >/dev/null 2>&1; then # command -v é POSIX (which não é)
  msg "curl disponível"
fi

case "$1" in                             # padrões com case, em vez de [[ == ]]
  *.txt) msg "texto" ;;
  *)     msg "outro" ;;
esac

i=1
while [ "$i" -le 3 ]; do                 # sem for ((...)) nem {1..3}
  msg "i=$i"
  i=$((i + 1))
done

# "Lista" sem arrays: parâmetros posicionais
set -- a "b c" d
for item in "$@"; do msg "[$item]"; done
```

### Testando a portabilidade
```bash
dash script.sh                           # se o Dash estiver instalado
bash --posix script.sh                   # Bash em modo POSIX (nem tudo é bloqueado)
busybox sh script.sh                     # se o BusyBox estiver disponível
shellcheck -s sh script.sh               # aponta recursos não POSIX
checkbashisms script.sh                  # pacote devscripts (Debian/Ubuntu)
```

### Código que se adapta ao sistema
```bash
sed_inplace() {                          # wrapper para sed -i
  if sed --version >/dev/null 2>&1; then
    sed -i "$@"                          # GNU
  else
    sed -i '' "$@"                       # BSD/macOS
  fi
}

# Detectar o sistema
case "$(uname -s)" in
  Linux)  os=linux ;;
  Darwin) os=macos ;;
  *BSD)   os=bsd ;;
  *)      os=desconhecido ;;
esac
```

> [!example] Exigir um Bash mínimo
> ```bash
> if [ -z "${BASH_VERSION:-}" ] || [ "${BASH_VERSINFO[0]}" -lt 4 ]; then
>   echo "este script requer Bash 4 ou superior" >&2
>   exit 1
> fi
> ```
> Útil quando você usa arrays associativos, `mapfile` ou `${v^^}`.

## Armadilhas comuns
- **`#!/bin/sh` + `[[ ]]`/arrays:** funciona no seu Bash (onde `sh` é link para Bash) e falha em Ubuntu/Debian (Dash).
- **`echo -e`/`echo -n`:** comportamento diferente entre shells; use `printf`.
- **macOS com Bash 3.2:** sem `declare -A`, `mapfile`, `${v^^}`, `&>>`; considere exigir Bash do Homebrew ou escrever em POSIX.
- **Zsh no macOS** como shell interativo ≠ Bash: o script deve declarar o interpretador.
- **`which`:** não é portátil nem confiável; use `command -v`.
- **Depender de `/bin/bash`:** pode não existir (Alpine/NixOS); `#!/usr/bin/env bash` ajuda, mas ainda exige Bash instalado.
- **Opções GNU** (`--long`, `-r` do xargs, `-P` do grep) falham em BSD/BusyBox.
- **`/proc` e `/sys`** existem só no Linux.
- **Perfeccionismo:** portar tudo para POSIX tem custo; escolha o nível certo para o público-alvo.

## Exercícios

1. Reescreva em POSIX: `[[ $x == a* ]] && echo ok`.
2. Qual é o problema de `#!/bin/sh` com `arr=(1 2 3)` no Ubuntu?
3. Como fazer `sed -i` funcionar em Linux e macOS?
4. Qual comando verifica se um programa existe de forma portátil?

> [!tip]- Gabarito
> 1. `case $x in a*) echo ok ;; esac`.
> 2. O `/bin/sh` é o Dash, que não suporta arrays (erro de sintaxe).
> 3. Use um wrapper que detecte GNU (`sed --version`) ou `sed -i.bak ... && rm arquivo.bak` (forma comum às duas famílias).
> 4. `command -v programa`.

## Veja também
- [[Tipos de shell]]
- [[shellcheck]]
- [[Guia de estilo]]
- [[Distribuições Linux]]
- [[MOC 05 - Bash Avançado]]
