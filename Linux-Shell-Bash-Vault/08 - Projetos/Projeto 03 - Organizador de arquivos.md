---
titulo: "Projeto 03 - Organizador de arquivos"
aliases:
  - "Projeto 3 - Organizador de arquivos"
tags:
  - "linuxshellbash"
  - "arquivos"
  - "scripting"
tipo: "projeto"
nivel: "intermediario"
relacionados:
  - "[[Globbing]]"
  - "[[if e case]]"
  - "[[MOC 08 - Projetos]]"
  - "[[Expansão de parâmetros]]"
  - "[[Arrays - Linux Shell Bash]]"
  - "[[Navegação e manipulação de arquivos]]"
---

# Projeto 03 - Organizador de arquivos

## Objetivo
Criar um script que organiza os arquivos de uma pasta (por exemplo, `Downloads`) em subpastas por categoria (Imagens, Documentos, etc.), sem nunca sobrescrever arquivos existentes e com modo de simulação.

## Conceito
Cada arquivo é classificado pela **extensão**, e movido para `PASTA/Categoria/`. Se já existir um arquivo de mesmo nome no destino, o novo recebe um sufixo numérico (`foto-1.png`, `foto-2.png`…).

Conceitos usados: [[Globbing]] com `nullglob`, [[Expansão de parâmetros]] (`${f##*/}`, `${base%.*}`, `${x,,}`), [[if e case]], [[Arrays - Linux Shell Bash]] associativos, [[Laços for while e until]].

> [!warning] `${var,,}` exige Bash 4+
> A conversão para minúsculas e os arrays associativos não existem no Bash 3.2 do macOS. Veja [[Portabilidade de scripts]].

## Sintaxe / Exemplos comentados

### Passo 1: ambiente de teste
```bash
mkdir -p /tmp/lab-linux/projeto3/bagunca && cd /tmp/lab-linux/projeto3 || exit 1
cd bagunca
touch foto1.JPG foto2.png logo.svg relatorio.pdf notas.txt planilha.xlsx \
      musica.mp3 filme.mkv backup.tar.gz script.sh README "arquivo com espaco.docx" .oculto
mkdir pasta_existente
cd ..
ls -la bagunca
```

### Passo 2: o script
Salve como `organiza.sh`.

```bash
#!/usr/bin/env bash
# arquivo: organiza.sh
# Organiza os arquivos de uma pasta em subpastas por categoria (extensão).
set -euo pipefail
shopt -s nullglob

readonly SCRIPT_NAME=${0##*/}
DRY_RUN=0
VERBOSE=0

usage() {
  cat <<EOF
Uso: $SCRIPT_NAME [-n] [-v] PASTA
  -n   simulação: mostra o que faria, sem mover nada
  -v   mostra cada movimentação
  -h   ajuda
Somente arquivos do primeiro nível são organizados; subpastas e arquivos ocultos
são ignorados. Nada é sobrescrito: nomes repetidos recebem um sufixo numérico.
EOF
}

die() { printf '%s: erro: %s\n' "$SCRIPT_NAME" "$1" >&2; exit "${2:-1}"; }

while getopts ':nvh' opt; do
  case $opt in
    n)  DRY_RUN=1; VERBOSE=1 ;;
    v)  VERBOSE=1 ;;
    h)  usage; exit 0 ;;
    \?) die "opção inválida: -$OPTARG" 64 ;;
  esac
done
shift $((OPTIND - 1))
(( $# == 1 )) || { usage >&2; exit 64; }

PASTA=${1%/}
[[ -d $PASTA ]] || die "não é um diretório: $1" 66

categoria() {                         # categoria EXTENSÃO -> nome da pasta
  case "${1,,}" in
    jpg|jpeg|png|gif|webp|svg|bmp)       echo "Imagens" ;;
    pdf|doc|docx|odt|txt|md|rtf)         echo "Documentos" ;;
    xls|xlsx|csv|ods)                    echo "Planilhas" ;;
    mp3|wav|flac|ogg|m4a)                echo "Audio" ;;
    mp4|mkv|avi|mov|webm)                echo "Videos" ;;
    zip|tar|gz|tgz|xz|bz2|7z|zst)        echo "Compactados" ;;
    sh|py|js|c|go|rs|rb)                 echo "Codigo" ;;
    *)                                   echo "Outros" ;;
  esac
}

destino_livre() {                     # destino_livre DIR NOME -> caminho sem colisão
  local dir=$1 nome=$2 base ext candidato n=1
  if [[ $nome == *.* ]]; then base=${nome%.*}; ext=".${nome##*.}"; else base=$nome; ext=""; fi
  candidato="$dir/$nome"
  while [[ -e $candidato ]]; do
    candidato="$dir/${base}-${n}${ext}"
    n=$((n + 1))
  done
  printf '%s\n' "$candidato"
}

declare -A contagem=()
total=0

for arq in "$PASTA"/*; do
  [[ -f $arq ]] || continue           # ignora diretórios, sockets, etc.
  nome=${arq##*/}

  if [[ $nome == *.* ]]; then ext=${nome##*.}; else ext=""; fi
  cat=$(categoria "$ext")

  dest_dir="$PASTA/$cat"
  destino=$(destino_livre "$dest_dir" "$nome")

  if (( VERBOSE )); then
    printf '%s -> %s\n' "$arq" "$destino"
  fi
  if (( ! DRY_RUN )); then
    mkdir -p -- "$dest_dir"
    mv -n -- "$arq" "$destino"
  fi

  contagem[$cat]=$(( ${contagem[$cat]:-0} + 1 ))
  total=$((total + 1))
done

echo "---- resumo$( (( DRY_RUN )) && echo ' (simulação)') ----"
for cat in "${!contagem[@]}"; do
  printf '%-12s %3d\n' "$cat" "${contagem[$cat]}"
done | sort
printf '%-12s %3d\n' "TOTAL" "$total"
```

### Passo 3: usar
```bash
chmod +x organiza.sh
./organiza.sh -n bagunca        # simulação: confira primeiro!
./organiza.sh bagunca           # organiza de verdade
ls -R bagunca
```

### Passo 4: testar colisões
```bash
touch bagunca/foto2.png          # recria um arquivo com nome que já está em Imagens
./organiza.sh -v bagunca         # o novo vira Imagens/foto2-1.png
ls bagunca/Imagens
```

> [!example] Pontos de atenção do script
> - `shopt -s nullglob` evita que o literal `bagunca/*` seja tratado como arquivo quando a pasta está vazia.
> - `[[ -f $arq ]]` descarta diretórios (incluindo as pastas de categorias criadas antes).
> - `mv -n` é uma **segunda** proteção contra sobrescrita, além do cálculo do nome livre.
> - Nomes com espaços funcionam porque todas as expansões estão entre aspas.
> - Arquivos sem extensão (`README`) vão para `Outros`.

> [!tip] Extensões sugeridas
> - Desfazer: gravar um log `origem<TAB>destino` e criar a opção `-u` que lê o log ao contrário.
> - Organizar por **data** (`AAAA/MM`) usando `stat -c %y` (GNU) ou `date -r`.
> - Configurar as categorias por arquivo externo.
> - Processar recursivamente com `find -type f -print0`.

## Armadilhas comuns
- **Extensões em maiúsculas** (`.JPG`): resolvidas com `${1,,}`.
- **Arquivos "dotfiles"** (`.bashrc`): o glob `*` não os inclui; isso é desejável aqui.
- **Nome com várias extensões** (`backup.tar.gz`): o script usa a **última** (`gz`) e acerta como "Compactados".
- **Arquivos ainda em download** (`.part`, `.crdownload`) podem ser movidos antes do fim; considere ignorá-los.
- **Pasta com milhares de arquivos:** o laço Bash funciona, mas chamar `$(categoria ...)` cria um subshell por arquivo; para volumes enormes, reescreva a função para atribuir a variável global (sem `$(...)`).
- **Pasta de destino com nome igual a um arquivo existente** (por exemplo, um arquivo chamado `Imagens`) faria o `mkdir` falhar.

## Exercícios

1. Adicione a categoria `Apresentacoes` para `ppt`, `pptx` e `odp`.
2. Faça a função `categoria` devolver o resultado em uma variável global (`REPLY`) em vez de usar `echo`, evitando subshells.
3. Ignore arquivos terminados em `.part` ou `.crdownload`.
4. Por que o laço usa `for arq in "$PASTA"/*` e não `for arq in $(ls "$PASTA")`?

> [!tip]- Gabarito
> 1. Inclua `ppt|pptx|odp) echo "Apresentacoes" ;;` no `case`.
> 2. `categoria() { case "${1,,}" in ... ) REPLY=Imagens ;; ... esac; }` e chame `categoria "$ext"; cat=$REPLY`.
> 3. No início do laço: `[[ $nome == *.part || $nome == *.crdownload ]] && continue`.
> 4. Globbing preserva nomes com espaços e caracteres especiais; `$(ls)` divide por espaços e interpreta padrões ([[Aspas e quoting]]).

## Veja também
- [[Globbing]]
- [[Expansão de parâmetros]]
- [[Arrays - Linux Shell Bash]]
- [[Navegação e manipulação de arquivos]]
- [[MOC 08 - Projetos]]
