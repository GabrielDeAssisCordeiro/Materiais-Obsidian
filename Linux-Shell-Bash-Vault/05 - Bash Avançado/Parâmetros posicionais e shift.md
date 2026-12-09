---
titulo: "Parâmetros posicionais e shift"
aliases: []
tags:
  - "linuxshellbash"
  - "scripting"
tipo: "conceito"
nivel: "intermediario"
relacionados:
  - "[[getopts]]"
  - "[[Funções - Linux Shell Bash]]"
  - "[[MOC 05 - Bash Avançado]]"
  - "[[Aspas e quoting]]"
  - "[[Variáveis - Linux Shell Bash]]"
---

# Parâmetros posicionais e shift

## Objetivo
Manipular os argumentos de scripts e funções com `$1…`, `$#`, `"$@"`, `shift` e `set --`, e construir um analisador de opções manual (inclusive opções longas).

## Conceito
Os argumentos passados a um script (ou função) ficam em **parâmetros posicionais**:

| Item | Significado |
|---|---|
| `$0` | Nome do script (em funções continua sendo o script) |
| `$1`…`${N}` | Argumentos (use chaves a partir do 10º) |
| `$#` | Número de argumentos |
| `"$@"` | Todos os argumentos, **cada um como palavra separada** (use quase sempre) |
| `"$*"` | Todos, unidos em **uma** string (pelo primeiro caractere de `IFS`) |
| `shift [n]` | Descarta os `n` primeiros (padrão 1) e renumera |
| `set -- a b c` | Redefine os parâmetros posicionais |

A convenção `--` marca o **fim das opções**: o que vem depois é argumento, mesmo que comece com `-`.

## Sintaxe / Exemplos comentados

```bash
#!/usr/bin/env bash
echo "Script: $0"
echo "Quantidade: $#"
echo "Primeiro: ${1:-<vazio>}"
echo "Último: ${!#}"                 # Bash: referência ao argumento de número $#
echo "Do 2º em diante: ${@:2}"       # Bash: fatia de "$@"

for arg in "$@"; do
  echo "arg: [$arg]"
done
```

### shift
```bash
#!/usr/bin/env bash
# soma todos os argumentos
total=0
while (( $# > 0 )); do
  total=$(( total + $1 ))
  shift                               # descarta $1; $2 vira $1
done
echo "Soma: $total"
```

### set --
```bash
set -- um dois tres                   # redefine $1 $2 $3
echo "$# argumentos; o segundo é $2"
set -- "$@" quatro                    # acrescenta
set -- "${@:2}"                       # remove o primeiro (como shift)
```

### Analisador manual com opções curtas e longas
```bash
#!/usr/bin/env bash
verbose=0
saida=""
args=()

while (( $# > 0 )); do
  case "$1" in
    -v|--verbose)    verbose=1; shift ;;
    -o|--output)     saida="${2:?falta valor para $1}"; shift 2 ;;
    --output=*)      saida="${1#*=}"; shift ;;
    -h|--help)       echo "uso: $0 [-v] [-o ARQ] arquivos..."; exit 0 ;;
    --)              shift; args+=("$@"); break ;;      # fim das opções
    -*)              echo "opção desconhecida: $1" >&2; exit 64 ;;
    *)               args+=("$1"); shift ;;              # argumento posicional
  esac
done

echo "verbose=$verbose saida=$saida"
printf 'arquivo: %s\n' "${args[@]}"
```

### Repassando argumentos
```bash
wrapper() {
  ls -l "$@"                          # repassa cada argumento intacto
}
wrapper /tmp "/tmp/lab-linux"         # preserva argumentos com espaços
```

> [!example] Exigir argumentos
> ```bash
> (( $# >= 2 )) || { echo "uso: $0 origem destino" >&2; exit 64; }
> origem=$1 destino=$2
> ```

> [!tip] Em funções
> Dentro de uma função, `$1`, `$#` e `shift` referem-se aos argumentos **da função**. Fora dela, voltam a ser os do script.

## Armadilhas comuns
- **`$@` ou `$*` sem aspas:** perdem a separação dos argumentos com espaços. Use `"$@"`.
- **`shift` sem argumentos** (`$# = 0`) retorna erro; verifique `$#` antes ou use `shift 2` apenas após validar.
- **Argumentos que começam com `-`** (nomes de arquivos) são confundidos com opções: use `--` ao chamar comandos (`rm -- "$f"`).
- **`$10`** é `$1` seguido de `0`; escreva `${10}`.
- **`${!#}`, `${@:2}` e `+=(...)`** são extensões do Bash (não POSIX).
- **Valores com `=` em opções longas:** `--out=arquivo` precisa de tratamento próprio (`${1#*=}`).
- **Opções agrupadas** (`-vf`) não são tratadas por um analisador manual simples; `getopts` resolve isso.

## Exercícios

1. Escreva um script que imprima os argumentos em ordem inversa.
2. Faça um script que exija exatamente 2 argumentos e mostre uma mensagem de uso caso contrário.
3. Qual é a diferença entre `"$@"` e `"$*"` ao receber `"a b" c`?
4. Como remover o primeiro argumento e repassar os demais a outro comando?

> [!tip]- Gabarito
> 1. `for ((i=$#; i>0; i--)); do echo "${!i}"; done`
> 2. `[ "$#" -eq 2 ] || { echo "uso: $0 A B" >&2; exit 64; }`
> 3. `"$@"` → dois argumentos (`a b` e `c`); `"$*"` → um único argumento `a b c`.
> 4. `shift; comando "$@"`.

## Veja também
- [[getopts]]
- [[Funções - Linux Shell Bash]]
- [[Aspas e quoting]]
- [[Variáveis - Linux Shell Bash]]
- [[MOC 05 - Bash Avançado]]
