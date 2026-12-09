---
titulo: "Depuração de scripts"
aliases: []
tags:
  - "linuxshellbash"
  - "scripting"
  - "boas-praticas"
tipo: "conceito"
nivel: "intermediario"
relacionados:
  - "[[shellcheck]]"
  - "[[set -euo pipefail]]"
  - "[[MOC 05 - Bash Avançado]]"
  - "[[trap e limpeza]]"
  - "[[Padrões de scripts robustos]]"
---

# Depuração de scripts

## Objetivo
Encontrar bugs em scripts com `bash -n`, `bash -x`, `set -x`, `PS4`, `trap DEBUG` e técnicas de *logging*.

## Conceito
O Bash oferece modos de execução que **mostram o que está acontecendo**:

| Recurso | O que faz |
|---|---|
| `bash -n script` / `set -n` | Só verifica a **sintaxe**, sem executar |
| `bash -v script` / `set -v` | Imprime cada linha **como lida** (antes de expandir) |
| `bash -x script` / `set -x` | Imprime cada comando **depois de expandido**, precedido de `+` (*xtrace*) |
| `PS4` | Prefixo das linhas do xtrace (personalizável) |
| `BASH_XTRACEFD` | Descritor de arquivo para onde vai o xtrace |
| `trap ... DEBUG` | Executa código antes de cada comando |
| `caller`, `FUNCNAME`, `BASH_LINENO`, `LINENO`, `BASH_SOURCE` | Informações de pilha e localização |

## Sintaxe / Exemplos comentados

```bash
mkdir -p /tmp/lab-linux/debug && cd /tmp/lab-linux/debug || exit 1

cat > bug.sh <<'EOF'
#!/usr/bin/env bash
soma() {
  local a=$1 b=$2
  echo $(( a + b ))
}
total=0
for n in 1 2 3; do
  total=$(soma "$total" "$n")
done
echo "Total: $total"
EOF
chmod +x bug.sh

bash -n bug.sh          # sintaxe OK? (silencioso se estiver tudo certo)
bash -x bug.sh          # rastreia a execução
```

Saída (resumida) do `-x`:
```text
+ total=0
+ for n in 1 2 3
++ soma 0 1
++ local a=0 b=1
++ echo 1
+ total=1
...
```
Cada `+` extra indica um nível de aninhamento (subshell ou função em `$(...)`).

### Ativar apenas em um trecho
```bash
set -x                  # liga
total=$((total * 2))
set +x                  # desliga
```
Para ligar via ambiente sem editar o script: `bash -x ./script.sh` ou `env BASH_XTRACEFD=...`.

### Prefixo útil com PS4
```bash
export PS4='+ ${BASH_SOURCE##*/}:${LINENO}:${FUNCNAME[0]:-main}: '
bash -x bug.sh 2>&1 | head
# + bug.sh:3:soma: local a=0 b=1
```
Aspas simples: o `PS4` é expandido a **cada** linha rastreada.

### Enviar o xtrace para um arquivo
```bash
exec 5> /tmp/lab-linux/debug/trace.log
BASH_XTRACEFD=5
set -x
echo "isto vai para o trace.log"
set +x
exec 5>&-
```

### Depuração "manual"
```bash
debug() { [[ ${DEBUG:-0} == 1 ]] && echo "DEBUG: $*" >&2; return 0; }

debug "valor de n = $n"
declare -p total                         # mostra tipo, atributos e valor
declare -p lista 2>/dev/null || echo "lista não existe"

DEBUG=1 ./bug.sh                         # ativa as mensagens
```

### Pausar a cada comando (passo a passo)
```bash
trap 'read -r -p "[$LINENO] $BASH_COMMAND ... (Enter)" _' DEBUG
# remova depois com: trap - DEBUG
```

### Mostrar a pilha de chamadas
```bash
trace() {
  local i=0
  while caller "$i"; do ((i++)); done     # linha, função, arquivo
}
```

### Erros com contexto
```bash
trap 'echo "falha: linha $LINENO, comando: $BASH_COMMAND" >&2' ERR
```

> [!example] Checklist rápido de bugs de shell
> 1. `bash -n` para erros de sintaxe.
> 2. [[shellcheck]] para problemas de aspas e portabilidade.
> 3. `bash -x` ou `set -x` para ver a expansão real.
> 4. `declare -p` para inspecionar variáveis.
> 5. Reduzir o script até reproduzir o problema com poucas linhas.

> [!warning] Segredos no xtrace
> `set -x` imprime comandos **já expandidos**, inclusive senhas e *tokens* em variáveis. Desative antes de manipular segredos (`set +x`) e nunca deixe logs de xtrace em locais legíveis por outros.

## Armadilhas comuns
- **Esquecer de desligar `set -x`** e poluir a saída (ou vazar segredos).
- **Xtrace vai para stderr:** misturado a mensagens de erro e fora dos pipes; capture com `2>trace.log`.
- **`PS4` com aspas duplas** expande só uma vez, perdendo o `LINENO` correto.
- **`bash -x` ≠ `sh -x`:** o rastreio e as mensagens variam entre shells.
- **`-n` não detecta erros de execução**, apenas de sintaxe.
- **Heisenbugs por aspas:** depurar com `printf '[%s]\n' "$var"` mostra espaços escondidos melhor que `echo`.
- **`DEBUG` trap em scripts longos** torna a execução muito lenta.

## Exercícios

1. Ative o rastreio apenas de um trecho de script.
2. Configure `PS4` para mostrar arquivo, linha e função.
3. Como ver os atributos e o valor de uma variável?
4. Qual é a diferença entre `-v` e `-x`?

> [!tip]- Gabarito
> 1. `set -x` antes do trecho e `set +x` depois.
> 2. `PS4='+ ${BASH_SOURCE##*/}:${LINENO}:${FUNCNAME[0]:-main}: '`.
> 3. `declare -p variavel`.
> 4. `-v` mostra as linhas como lidas; `-x` mostra os comandos já expandidos, com valores.

## Veja também
- [[shellcheck]]
- [[trap e limpeza]]
- [[set -euo pipefail]]
- [[Padrões de scripts robustos]]
- [[MOC 05 - Bash Avançado]]
