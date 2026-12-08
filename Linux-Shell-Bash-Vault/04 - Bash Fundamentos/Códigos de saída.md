---
titulo: "Códigos de saída"
aliases: []
tags:
  - "linuxshellbash"
  - "scripting"
tipo: "conceito"
nivel: "iniciante"
relacionados:
  - "[[if e case]]"
  - "[[Funções - Linux Shell Bash]]"
  - "[[MOC 04 - Bash Fundamentos]]"
---

# Códigos de saída

## Objetivo
Usar e definir **códigos de saída** (*exit status*) para comunicar sucesso ou falha, e encadear comandos de forma confiável.

## Conceito
Todo processo termina com um número de **0 a 255**:

- **`0`** = sucesso.
- **≠ 0** = falha ou condição especial.

O shell guarda o código do último comando em **`$?`**. É a base de `if`, `while`, `&&`, `||`.

### Convenções comuns
| Código | Significado típico |
|---|---|
| `0` | Sucesso |
| `1` | Erro genérico |
| `2` | Uso incorreto de comando interno do shell / argumentos inválidos |
| `126` | Comando encontrado, mas sem permissão para executar |
| `127` | Comando não encontrado |
| `128 + n` | Terminado pelo sinal `n` (ex.: `130` = `Ctrl+C`/SIGINT, `137` = SIGKILL, `143` = SIGTERM) |
| `255` | Código fora do intervalo / erro de saída |

`grep` usa `1` para "nenhuma linha casou" e `2` para erro; `diff` usa `1` para "diferem" e `2` para erro. Leia o manual de cada comando.

## Sintaxe / Exemplos comentados

```bash
#!/usr/bin/env bash

ls /etc >/dev/null
echo "status: $?"            # 0

ls /nao-existe 2>/dev/null
echo "status: $?"            # 2 (GNU ls para erro grave)

comando-inexistente 2>/dev/null
echo "status: $?"            # 127

# $? é sobrescrito a cada comando — guarde se precisar
grep -q root /etc/passwd
st=$?
echo "grep retornou $st"

# true e false
true;  echo $?               # 0
false; echo $?               # 1

# Operadores
mkdir -p /tmp/lab-linux/x && echo "criado"          # só se der certo
cd /diretorio-ruim 2>/dev/null || echo "falhou o cd"   # só se falhar
! false; echo $?             # ! inverte: 0

# Encerrar o script com um código
exit 0                       # (comente para continuar o exemplo) sucesso
```

### Definindo códigos em scripts
```bash
#!/usr/bin/env bash
readonly E_USO=64 E_ARQ=66     # nomes legíveis (sysexits.h usa 64 para uso incorreto, 66 para entrada inexistente)

if [ $# -ne 1 ]; then
  echo "uso: $0 arquivo" >&2
  exit "$E_USO"
fi

if [ ! -r "$1" ]; then
  echo "erro: não posso ler '$1'" >&2
  exit "$E_ARQ"
fi

echo "processando $1"
exit 0
```

### `exit` × `return`
- `exit n` encerra o **shell/script** inteiro.
- `return n` encerra apenas a **função** (ou um script lido com `source`).

### Em pipelines
```bash
false | true; echo $?                  # 0: vale o último comando
echo "${PIPESTATUS[@]}"                # (Bash) status de cada etapa
set -o pipefail                        # o pipeline falha se qualquer etapa falhar
```

> [!example] Tratamento de erro simples
> ```bash
> if ! cp origem.txt destino.txt; then
>   echo "falha na cópia (status $?)" >&2   # atenção: $? aqui já é o status de "!"
>   exit 1
> fi
> ```
> Dentro do `then`, `$?` reflete o resultado da negação (0). Para preservar o código original, use `cp ...; st=$?` e teste `st`.

## Armadilhas comuns
- **`$?` já foi sobrescrito:** qualquer comando (até `echo`) o altera; capture imediatamente.
- **`exit` com valor fora de 0–255:** é reduzido módulo 256 (`exit 256` vira `0`).
- **Ignorar o código de saída de comandos críticos:** `cd dir; rm *` apaga no diretório errado se o `cd` falhar. Use `cd dir && rm *` ou `cd dir || exit 1`.
- **Funções que terminam com `echo` retornam 0:** o status da função é o do último comando.
- **`set -e` não é infalível:** veja [[MOC 05 - Bash Avançado]].
- **`export x=$(cmd)` e `local x=$(cmd)`** escondem o status de `cmd`.
- **Pipelines:** sem `pipefail`, falhas intermediárias passam despercebidas.

## Exercícios

1. O que significa o status `127`? E o `130`?
2. Escreva um script que saia com código 1 e uma mensagem em stderr se `$1` não for um diretório.
3. Qual é a diferença entre `exit` e `return`?
4. Por que `cd dir; rm *` é perigoso?

> [!tip]- Gabarito
> 1. `127`: comando não encontrado; `130`: interrompido por `Ctrl+C` (128 + SIGINT 2).
> 2. `[ -d "$1" ] || { echo "não é diretório" >&2; exit 1; }`
> 3. `exit` finaliza o script; `return` apenas a função (ou o arquivo carregado com `source`).
> 4. Se o `cd` falhar, o `rm *` roda no diretório atual; use `cd dir && rm *`.

## Veja também
- [[if e case]]
- [[Funções - Linux Shell Bash]]
- [[Pipes - Linux Shell Bash]]
- [[Sinais e kill]]
- [[MOC 04 - Bash Fundamentos]]
