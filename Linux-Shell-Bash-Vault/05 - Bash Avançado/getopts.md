---
titulo: "getopts"
aliases: []
tags:
  - "linuxshellbash"
  - "scripting"
tipo: "conceito"
nivel: "intermediario"
relacionados:
  - "[[Parâmetros posicionais e shift]]"
  - "[[Padrões de scripts robustos]]"
  - "[[MOC 05 - Bash Avançado]]"
  - "[[if e case]]"
  - "[[Guia de estilo]]"
---

# getopts

## Objetivo
Processar opções de linha de comando (`-v`, `-o arquivo`, `-vf`) de forma padronizada com o comando interno `getopts`.

## Conceito
`getopts` é um **builtin POSIX** que percorre as opções curtas, uma por chamada, e é feito para ser usado como condição de um `while`.

```text
getopts ESPECIFICAÇÃO VARIÁVEL [argumentos]
```

- Em `ESPECIFICAÇÃO`, cada letra é uma opção; uma letra seguida de `:` **exige argumento**.
- Um `:` **no início** ativa o **modo silencioso**: você mesmo trata os erros.
- Variáveis usadas:

| Variável | Função |
|---|---|
| `OPTARG` | Argumento da opção atual (ou o caractere inválido, no modo silencioso) |
| `OPTIND` | Índice do próximo argumento a processar (inicia em 1) |
| `OPTERR` | Se `0`, desativa mensagens de erro do Bash |

- No modo silencioso: opção desconhecida → `VARIÁVEL=?`; argumento ausente → `VARIÁVEL=:`.
- `getopts` **não** suporta opções longas (`--help`). Use um analisador manual ([[Parâmetros posicionais e shift]]) ou o utilitário externo `getopt` (GNU), menos portátil.

## Sintaxe / Exemplos comentados

```bash
#!/usr/bin/env bash
# uso: ./cop.sh [-v] [-n] [-o destino] [-h] arquivo...

usage() {
  cat <<EOF
Uso: ${0##*/} [-v] [-n] [-o DESTINO] [-h] ARQUIVO...
  -v          modo verboso
  -n          simulação (dry-run)
  -o DESTINO  diretório de saída (padrão: .)
  -h          esta ajuda
EOF
}

verbose=0; dry=0; destino="."

while getopts ':vno:h' opt; do
  case $opt in
    v) verbose=1 ;;
    n) dry=1 ;;
    o) destino=$OPTARG ;;
    h) usage; exit 0 ;;
    :) echo "erro: -$OPTARG requer um argumento" >&2; usage >&2; exit 64 ;;
    \?) echo "erro: opção inválida -$OPTARG" >&2; usage >&2; exit 64 ;;
  esac
done
shift $((OPTIND - 1))                      # descarta as opções já processadas

(( $# >= 1 )) || { echo "erro: informe ao menos um arquivo" >&2; usage >&2; exit 64; }

echo "verbose=$verbose dry=$dry destino=$destino"
echo "arquivos: $*"
```

Testes:
```bash
./cop.sh -v -o /tmp a.txt b.txt        # separados
./cop.sh -vo /tmp a.txt                # agrupados: -v e -o /tmp
./cop.sh -o                            # erro: -o requer um argumento
./cop.sh -x                            # erro: opção inválida
./cop.sh -v -- -arquivo-com-hifen      # "--" encerra as opções
```

### getopts dentro de funções
```bash
minha_funcao() {
  local OPTIND opt flag=0             # OPTIND local: reinicia em 1 a cada chamada
  while getopts ':f' opt; do
    case $opt in f) flag=1 ;; esac
  done
  shift $((OPTIND - 1))
  echo "flag=$flag restantes=$*"
}
minha_funcao -f um dois
```

### Opções longas com o `getopt` do GNU (alternativa)
```bash
# util-linux: "getopt" (diferente do builtin "getopts"); não existe da mesma forma no BSD/macOS
opts=$(getopt -o vo: -l verbose,output: -n "$0" -- "$@") || exit 64
eval set -- "$opts"
while true; do
  case $1 in
    -v|--verbose) verbose=1; shift ;;
    -o|--output)  saida=$2; shift 2 ;;
    --) shift; break ;;
  esac
done
```
Aqui o `eval` opera apenas sobre a saída já escapada pelo `getopt`; mesmo assim, prefira o laço manual quando a portabilidade importar.

> [!tip] Por que o modo silencioso (`:` inicial)?
> Ele evita as mensagens padrão do shell e permite exibir erros no formato que o seu script usa, distinguindo opção inválida (`\?`) de argumento ausente (`:`).

## Armadilhas comuns
- **Esquecer `shift $((OPTIND - 1))`** e tratar opções como argumentos posicionais.
- **Opções depois dos argumentos** (`./cop.sh arq -v`): o `getopts` para no primeiro não opção; `-v` fica como argumento.
- **Não reiniciar `OPTIND`** ao usar `getopts` em funções chamadas várias vezes ou ao reprocessar argumentos: declare `local OPTIND` ou faça `OPTIND=1`.
- **Esquecer o `;;`-equivalente:** cada ramo do `case` deve terminar em `;;`.
- **Confundir `getopts` (builtin) com `getopt` (programa externo):** comportamentos e portabilidade diferentes.
- **Valor da opção começando com `-`:** `-o -v` entrega `-v` como argumento de `-o` (sem validação). Valide `OPTARG` se necessário.
- **Sem suporte a `--long-options`.**

## Exercícios

1. Escreva um script com as opções `-a` (flag) e `-f arquivo` (com valor), usando `getopts`.
2. O que significa o `:` no início da especificação `':vno:h'`?
3. Por que é preciso `shift $((OPTIND - 1))`?
4. Como o script se comporta com `./cop.sh -vo /tmp a.txt`?

> [!tip]- Gabarito
> 1. `while getopts ':af:' o; do case $o in a) a=1;; f) f=$OPTARG;; esac; done; shift $((OPTIND-1))`
> 2. Ativa o modo silencioso: o script trata os erros (`?` e `:`) em vez do shell.
> 3. Para remover as opções processadas e deixar apenas os argumentos posicionais em `$@`.
> 4. Processa `-v` e `-o /tmp` e deixa `a.txt` como argumento.

## Veja também
- [[Parâmetros posicionais e shift]]
- [[Padrões de scripts robustos]]
- [[if e case]]
- [[Guia de estilo]]
- [[MOC 05 - Bash Avançado]]
