---
titulo: "Funções - Linux Shell Bash"
aliases: []
tags:
  - "linuxshellbash"
  - "scripting"
tipo: "conceito"
nivel: "intermediario"
relacionados:
  - "[[Variáveis - Linux Shell Bash]]"
  - "[[Códigos de saída]]"
  - "[[MOC 04 - Bash Fundamentos]]"
---

# Funções - Linux Shell Bash

## Objetivo
Organizar scripts em funções reutilizáveis, passando argumentos, retornando valores e controlando o escopo.

## Conceito
Uma **função** é um bloco de comandos com nome, executado **no shell atual** (sem criar novo processo). Dentro dela, `$1`, `$2`, `$#`, `$@` referem-se aos **argumentos da função**, e não aos do script.

Duas sintaxes:

```bash
nome() {            # POSIX (recomendada)
  comandos
}

function nome {     # Bash/ksh (não POSIX)
  comandos
}
```

### Como "retornar" valores
O `return` devolve **apenas um código de saída** (0 a 255), não dados. Para devolver texto:

1. Imprimir com `echo`/`printf` e capturar com `$(...)`.
2. Atribuir a uma variável global ou (em Bash 4.3+) a uma variável referenciada por **nameref** (`local -n`).

### Escopo
- Variáveis são **globais** por padrão, mesmo dentro da função.
- `local` cria variáveis visíveis apenas na função (e nas funções chamadas por ela). `local` não é POSIX estrito, mas o Dash, o Bash, o Zsh e o ksh93 o aceitam.

## Sintaxe / Exemplos comentados

```bash
#!/usr/bin/env bash

# Função simples com argumentos
saudar() {
  local nome="${1:-visitante}"      # local evita poluir o escopo global
  echo "Olá, $nome!"
}
saudar Ana
saudar

# Retorno por código de saída
eh_par() {
  (( $1 % 2 == 0 ))                 # o status da aritmética vira o retorno
}
if eh_par 10; then echo "10 é par"; fi

arquivo_existe() {
  [ -e "$1" ]                       # o status do teste é o retorno da função
}
arquivo_existe /etc/passwd && echo "existe"

# Retorno de dados via saída padrão
quadrado() {
  echo $(( $1 * $1 ))
}
resultado=$(quadrado 7)             # captura a saída (executa em subshell)
echo "7² = $resultado"

# return explícito
validar() {
  [ -n "$1" ] || { echo "argumento vazio" >&2; return 2; }
  return 0
}
validar "" ; echo "status: $?"      # status: 2

# Várias funções e uma main()
log() { printf '[%s] %s\n' "$(date +%T)" "$*" >&2; }

main() {
  log "iniciando"
  saudar "$1"
  log "fim"
}
main "$@"                           # repasse os argumentos do script

# Recursão
fatorial() {
  local n=$1
  if (( n <= 1 )); then echo 1
  else echo $(( n * $(fatorial $((n - 1))) ))
  fi
}
echo "5! = $(fatorial 5)"

# Nameref (Bash 4.3+): escrever em uma variável do chamador
dobrar() {
  local -n destino=$2
  destino=$(( $1 * 2 ))
}
dobrar 21 res
echo "$res"                         # 42
```

### Inspeção e remoção
```bash
declare -F            # lista nomes de funções
declare -f saudar     # mostra a definição
type saudar           # saudar is a function
unset -f saudar       # remove
export -f saudar      # (Bash) exporta para subshells e bash -c
```

> [!tip] Funções × scripts × aliases
> Funções rodam no shell atual (podem alterar `cd`, variáveis); scripts rodam em processo próprio; aliases são apenas substituição de texto e não aceitam argumentos no meio. Veja [[Aliases - Linux Shell Bash]].

## Armadilhas comuns
- **Definir depois de usar:** a função precisa existir antes da primeira chamada na execução.
- **Confundir `return` com `echo`:** `return 42` não devolve o texto "42" ao chamador.
- **Capturar com `$(...)` perde alterações de variáveis:** a função roda em subshell.
- **Mensagens de log no stdout** poluem o valor capturado; envie logs para `>&2`.
- **Variáveis globais acidentais:** esqueça do `local` e sobrescreva a variável do chamador.
- **`local x=$(cmd)` mascara o status de `cmd`:** declare e atribua em linhas separadas (`local x; x=$(cmd)`).
- **Nome igual ao de um comando** (por exemplo, `ls() {...}`) o substitui; use `command ls` para chamar o original.
- **`$0` dentro da função** continua sendo o nome do script; use `FUNCNAME` (Bash) para o nome da função.

## Exercícios

1. Escreva `soma()` que imprima a soma de dois argumentos.
2. Escreva `existe_comando()` que retorne sucesso se um comando existir no sistema.
3. Por que `local x=$(false)` não propaga o erro?
4. Como retornar um texto de uma função?

> [!tip]- Gabarito
> 1. `soma() { echo $(( $1 + $2 )); }` → `soma 2 3`.
> 2. `existe_comando() { command -v "$1" >/dev/null 2>&1; }`
> 3. O status do `local` (0) substitui o do `$(...)`; use `local x; x=$(false)`.
> 4. Imprimindo com `echo`/`printf` e capturando com `$(...)`, ou via nameref/variável global.

## Veja também
- [[Variáveis - Linux Shell Bash]]
- [[Códigos de saída]]
- [[if e case]]
- [[Arrays - Linux Shell Bash]]
- [[MOC 05 - Bash Avançado]]
- [[MOC 04 - Bash Fundamentos]]
