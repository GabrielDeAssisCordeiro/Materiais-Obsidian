---
titulo: "trap e limpeza"
aliases: []
tags:
  - "linuxshellbash"
  - "scripting"
  - "processos"
tipo: "conceito"
nivel: "avancado"
relacionados:
  - "[[Sinais e kill]]"
  - "[[set -euo pipefail]]"
  - "[[MOC 05 - Bash Avançado]]"
  - "[[Padrões de scripts robustos]]"
  - "[[Depuração de scripts]]"
---

# trap e limpeza

## Objetivo
Usar `trap` para executar código ao receber sinais ou ao encerrar o script, garantindo limpeza de arquivos temporários e tratamento de erros.

## Conceito
`trap 'comandos' SINAL…` registra um **manipulador** (*handler*). Além dos sinais do sistema ([[Sinais e kill]]), o Bash oferece **pseudo-sinais**:

| Sinal | Quando dispara |
|---|---|
| `EXIT` (ou `0`) | Quando o shell termina (normalmente, por `exit` ou por erro tratado) — POSIX |
| `INT` | `Ctrl+C` |
| `TERM` | `kill` padrão |
| `HUP` | Terminal fechado |
| `ERR` | Quando um comando retorna status ≠ 0 (Bash/ksh; não POSIX) |
| `DEBUG` | Antes de cada comando (Bash) |
| `RETURN` | Ao fim de uma função ou de um `source` (Bash) |

`SIGKILL` (9) e `SIGSTOP` **não podem** ser capturados.

Comandos úteis:
```bash
trap -l                # lista os sinais
trap -p                # mostra os traps ativos
trap - INT             # restaura o comportamento padrão de INT
trap '' INT            # ignora INT
```

## Sintaxe / Exemplos comentados

### Padrão essencial: limpar temporários na saída
```bash
#!/usr/bin/env bash
set -euo pipefail

tmpdir=$(mktemp -d)                      # diretório temporário único e seguro

cleanup() {
  rm -rf -- "$tmpdir"
  echo "limpeza concluída" >&2
}
trap cleanup EXIT                        # roda ao sair por qualquer caminho "normal"

# Converte sinais em saída ordenada (o EXIT é executado a seguir)
trap 'exit 130' INT
trap 'exit 143' TERM

echo "trabalhando em $tmpdir"
echo "dados" > "$tmpdir/arquivo.txt"
sleep 1
```
Códigos `130` e `143` seguem a convenção `128 + número do sinal` (SIGINT = 2, SIGTERM = 15).

### Aspas simples no trap
```bash
x=1
trap 'echo "x vale $x"' EXIT             # aspas SIMPLES: expande na hora do disparo
x=2
# na saída imprime: x vale 2
```
Com aspas duplas, `$x` seria expandida **na definição** (valor 1).

### Reportando erros com ERR
```bash
#!/usr/bin/env bash
set -Eeuo pipefail                       # -E: o trap ERR é herdado por funções e subshells

on_error() {
  local rc=$? linha=$1
  echo "erro (status $rc) na linha $linha: ${BASH_COMMAND}" >&2
}
trap 'on_error $LINENO' ERR

echo "antes"
false                                    # dispara ERR e o script termina (set -e)
echo "não chega aqui"
```

### Ignorando sinais em uma seção crítica
```bash
trap '' INT                              # ignora Ctrl+C
sleep 2                                  # parte que não deve ser interrompida
trap - INT                               # volta ao padrão
```

### Recarregar configuração com um sinal
```bash
#!/usr/bin/env bash
recarregar() { echo "recarregando configuração..."; }
trap recarregar HUP USR1

echo "PID: $$ (envie: kill -HUP $$)"
while true; do sleep 1; done
```
Teste em outro terminal com `kill -HUP <PID>` e encerre com `Ctrl+C`.

### Bloqueio simples contra execuções simultâneas
```bash
lock=/tmp/lab-linux/meuscript.lock
mkdir -p /tmp/lab-linux
if ! mkdir "$lock" 2>/dev/null; then     # mkdir é atômico
  echo "já em execução" >&2; exit 1
fi
trap 'rmdir "$lock"' EXIT
```
Alternativa mais robusta: `flock` ([[Padrões de scripts robustos]]).

> [!example] Testando manualmente
> ```bash
> ( trap 'echo "saindo (EXIT)"' EXIT; trap 'echo "recebi INT"; exit 130' INT; sleep 30 )
> # pressione Ctrl+C: imprime "recebi INT" e depois "saindo (EXIT)"
> ```

## Armadilhas comuns
- **Aspas duplas no comando do trap:** expandem variáveis cedo demais.
- **Esquecer de sair no handler de `INT`/`TERM`:** o script continua depois do sinal (se o handler não chamar `exit`).
- **`trap ... EXIT` sobrescreve o anterior:** só há um trap por sinal; combine comandos (`trap 'a; b' EXIT`) ou use uma função.
- **`SIGKILL` não é capturável:** a limpeza não roda; projete para ser idempotente (use `mktemp` e limpe sobras na próxima execução).
- **`ERR` não dispara** em comandos dentro de `if`, `while`, `&&`, `||` ou precedidos por `!`, e **não é herdado por funções** sem `set -E`.
- **Subshells** não herdam traps (exceto `ERR` com `-E`); em `$(...)`, os traps são redefinidos.
- **Traps e código de saída:** dentro do handler de `EXIT`, `$?` ainda guarda o status; capture-o na primeira linha (`local rc=$?`) se for retornar o mesmo.
- **Portabilidade:** `ERR`, `DEBUG` e `RETURN` não existem em POSIX `sh`; `EXIT`, `INT`, `TERM`, `HUP` existem.

## Exercícios

1. Escreva um script que crie um diretório temporário e o remova mesmo se você pressionar `Ctrl+C`.
2. Por que usar aspas simples em `trap 'echo $x' EXIT`?
3. Qual código de saída representa "interrompido por SIGINT" na convenção do shell?
4. Qual sinal não pode ser capturado por `trap`?

> [!tip]- Gabarito
> 1. `d=$(mktemp -d); trap 'rm -rf -- "$d"' EXIT; trap 'exit 130' INT; sleep 60`
> 2. Para expandir `$x` somente quando o trap disparar, e não na definição.
> 3. `130` (128 + 2).
> 4. `SIGKILL` (e `SIGSTOP`).

## Veja também
- [[Sinais e kill]]
- [[set -euo pipefail]]
- [[Padrões de scripts robustos]]
- [[Depuração de scripts]]
- [[MOC 05 - Bash Avançado]]
