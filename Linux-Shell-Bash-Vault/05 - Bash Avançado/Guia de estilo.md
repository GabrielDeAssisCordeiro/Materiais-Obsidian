---
titulo: "Guia de estilo"
aliases: []
tags:
  - "linuxshellbash"
  - "scripting"
  - "boas-praticas"
tipo: "guia"
nivel: "intermediario"
relacionados:
  - "[[shellcheck]]"
  - "[[Padrões de scripts robustos]]"
  - "[[MOC 05 - Bash Avançado]]"
  - "[[Funções - Linux Shell Bash]]"
  - "[[Portabilidade de scripts]]"
---

# Guia de estilo

## Objetivo
Adotar convenções consistentes de escrita de scripts Bash para que sejam legíveis, previsíveis e fáceis de manter.

## Conceito
Estilo não é estética: scripts consistentes são mais fáceis de revisar, depurar e verificar com ferramentas ([[shellcheck]]). As regras abaixo seguem práticas amplamente aceitas (inspiradas em guias como o *Google Shell Style Guide*); o mais importante é **escolher um padrão e segui-lo** em todo o projeto.

### Resumo das regras
| Tema | Recomendação |
|---|---|
| Interpretador | `#!/usr/bin/env bash` (ou `#!/bin/bash`); `#!/bin/sh` apenas para POSIX puro |
| Extensão | `.sh` em bibliotecas; executáveis podem omitir; seja consistente |
| Cabeçalho | Descrição, uso e (opcional) autor/versão |
| Indentação | 2 espaços (ou 4); **sem TABs**, exceto em `<<-` |
| Largura | Até ~80–100 colunas; quebre linhas longas com `\` |
| Nomes de funções | `minusculas_com_underscore` |
| Nomes de variáveis | locais em `minusculas`; constantes/ambiente em `MAIÚSCULAS` |
| Constantes | `readonly NOME=valor` no topo |
| Funções | Sempre use `local` para variáveis internas |
| Condições | `[[ ]]` em Bash; `(( ))` para aritmética |
| Substituição de comando | `$(...)`, nunca crases |
| Aspas | Sempre em expansões; aspas simples para texto literal |
| Saída | `printf` em vez de `echo` para dados; erros para `stderr` |
| Estrutura | Função `main` e chamada `main "$@"` no final |
| Complexidade | Scripts > ~100 linhas com lógica complexa: considere Python/Go |

## Sintaxe / Exemplos comentados

### Cabeçalho e estrutura
```bash
#!/usr/bin/env bash
#
# backup.sh — copia um diretório para um destino com carimbo de data.
#
# Uso: backup.sh [-n] ORIGEM DESTINO
#
set -euo pipefail

readonly SCRIPT_NAME="${0##*/}"
readonly DATA_FMT='+%Y%m%d-%H%M%S'

#######################################
# Imprime uma mensagem de erro no stderr e encerra.
# Globals:
#   SCRIPT_NAME
# Arguments:
#   $1 - mensagem
#   $2 - (opcional) código de saída; padrão 1
#######################################
err() {
  printf '%s: erro: %s\n' "$SCRIPT_NAME" "$1" >&2
  exit "${2:-1}"
}

main() {
  local origem=${1:?uso: $SCRIPT_NAME ORIGEM DESTINO}
  local destino=${2:?uso: $SCRIPT_NAME ORIGEM DESTINO}
  [[ -d $origem ]] || err "origem inexistente: $origem" 66
  mkdir -p -- "$destino"
  cp -a -- "$origem" "$destino/$(date "$DATA_FMT")"
}

main "$@"
```

### Boas e más práticas lado a lado
```bash
# Condição
[ $x = "a" ]                 # ruim: sem aspas, sintaxe antiga
[[ $x == "a" ]]              # bom

# Substituição
data=`date`                  # ruim
data=$(date)                 # bom

# Laço sobre arquivos
for f in $(ls *.txt); do     # ruim: divide por espaços
for f in *.txt; do           # bom

# Texto
echo -e "linha1\nlinha2"     # ruim: portabilidade
printf 'linha1\nlinha2\n'    # bom

# Variáveis
cd $dir                      # ruim
cd -- "$dir" || exit 1       # bom (aspas, --, tratamento de erro)

# Argumentos
func $@                      # ruim
func "$@"                    # bom

# Booleanos legíveis
(( verbose )) && log "detalhe"          # evite se o status final importa (set -e)
if (( verbose )); then log "detalhe"; fi  # mais seguro
```

### Formatação de pipelines e comandos longos
```bash
# Pipeline longo: um comando por linha, "|" no final da linha anterior
grep -v '^#' /etc/fstab \
  | awk 'NF {print $2}' \
  | sort -u

# Opções longas para legibilidade
rsync --archive --verbose --delete -- "$origem/" "$destino/"
```

### `case` bem formatado
```bash
case "$1" in
  start|iniciar)
    iniciar
    ;;
  stop|parar)
    parar
    ;;
  *)
    err "ação desconhecida: $1" 64
    ;;
esac
```

### Comentários
- Comente o **porquê**, não o óbvio (`i=$((i+1)) # incrementa i` é ruído).
- Documente funções (propósito, variáveis globais usadas, argumentos, saída, retorno).
- Marque pendências com `TODO(nome): descrição`.

> [!tip] Automatize o estilo
> - [[shellcheck]]: corretude e boas práticas.
> - `shfmt -i 2 -ci -w script.sh`: formatação automática (indentação, `case`).
> - Hooks de pré-commit ou CI para manter o padrão.

## Armadilhas comuns
- **Estilo inconsistente em um mesmo projeto:** misturar `[ ]` e `[[ ]]`, crases e `$(...)`.
- **Variáveis globais por toda parte:** use `local` e passe argumentos.
- **Nomes pouco descritivos** (`x`, `tmp2`, `a1`): use nomes que revelem a intenção.
- **Comentários desatualizados:** são piores que nenhum.
- **Um único arquivo de 1000 linhas:** divida em funções e, se preciso, em bibliotecas carregadas com `source`.
- **Esquecer a função `main`:** dificulta *source* para testes e a leitura do fluxo.
- **Forçar o shell onde outra linguagem é melhor:** manipulação complexa de dados, JSON, matemática de ponto flutuante e estruturas aninhadas ficam melhores em Python/outras.

## Exercícios

1. Reescreva `for f in $(ls *.log); do rm $f; done` seguindo o guia.
2. Por que usar uma função `main`?
3. Qual convenção distingue constantes de variáveis locais?
4. Reformate um pipeline de três comandos longos usando `\`.

> [!tip]- Gabarito
> 1. `for f in *.log; do [[ -e $f ]] || continue; rm -- "$f"; done`
> 2. Organiza o fluxo, evita variáveis globais acidentais e permite carregar o arquivo para testes sem executá-lo.
> 3. MAIÚSCULAS (e `readonly`) para constantes/ambiente; minúsculas para variáveis locais.
> 4. Um comando por linha, com `\` ao final e `|` no início da continuação.

## Veja também
- [[shellcheck]]
- [[Padrões de scripts robustos]]
- [[Funções - Linux Shell Bash]]
- [[Portabilidade de scripts]]
- [[MOC 05 - Bash Avançado]]
