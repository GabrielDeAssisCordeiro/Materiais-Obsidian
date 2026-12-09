---
titulo: "Cheat Sheet - Bash"
aliases:
  - "Cheat Sheet Bash"
tags:
  - "linuxshellbash"
  - "cheat-sheet"
  - "scripting"
tipo: "cheatsheet"
nivel: "intermediario"
relacionados:
  - "[[MOC 04 - Bash Fundamentos]]"
  - "[[MOC 09 - Cheat Sheets]]"
  - "[[Cheat Sheet - Atalhos]]"
  - "[[MOC 05 - Bash Avançado]]"
  - "[[Cheat Sheet - grep, sed e awk]]"
---

# Cheat Sheet - Bash

## Objetivo
Consulta rápida da sintaxe do Bash para scripts. Quando algo não for óbvio, siga o link para a nota completa.

## Conceito
Itens marcados com **(Bash)** não existem em POSIX `sh`/Dash ([[Portabilidade de scripts]]). Sempre use aspas em expansões: `"$var"`, `"$@"`.

## Sintaxe / Exemplos comentados

### Estrutura mínima ([[Shebang e execução de scripts]])
```bash
#!/usr/bin/env bash
set -euo pipefail        # modo estrito (com ressalvas: [[set -euo pipefail]])
main() { echo "olá, ${1:-mundo}"; }
main "$@"
```

### Variáveis e especiais ([[Variáveis - Linux Shell Bash]])
| Sintaxe | Significado |
|---|---|
| `x=1` | Atribuição (sem espaços) |
| `"$x"`, `"${x}"` | Leitura |
| `export x` | Exporta para filhos |
| `readonly x`, `local x` | Constante / local em função |
| `$0` `$1`…`${10}` | Script / argumentos |
| `$#` `"$@"` `"$*"` | Quantidade / todos separados / todos juntos |
| `$?` `$$` `$!` | Último status / PID do shell / PID do último job em segundo plano |

### Expansão de parâmetros ([[Expansão de parâmetros]])
| Forma | Resultado |
|---|---|
| `${v:-x}` / `${v-x}` | Padrão se vazia ou indefinida / só se indefinida |
| `${v:=x}` | Atribui o padrão |
| `${v:?msg}` | Erro se vazia ou indefinida |
| `${v:+x}` | `x` se `v` estiver preenchida |
| `${#v}` | Comprimento |
| `${v#p}` `${v##p}` | Remove prefixo (mínimo / máximo) |
| `${v%p}` `${v%%p}` | Remove sufixo (mínimo / máximo) |
| `${v/a/b}` `${v//a/b}` | Substitui a primeira / todas **(Bash)** |
| `${v:2:3}` | Substring **(Bash)** |
| `${v^^}` `${v,,}` | Maiúsculas / minúsculas **(Bash 4+)** |

### Aritmética, substituição e chaves ([[Aritmética, substituição de comandos e chaves]])
```bash
$(( a + b * 2 ))          # inteiros; ** potência, % resto
(( i++ ))  (( x > 3 ))    # comando aritmético (cuidado com set -e)
$(comando)                # captura a saída
{a,b,c}  {1..5}  {01..03} # chaves (expandem antes das variáveis)
```

### Testes ([[Testes com test e colchetes]])
| Teste | Verdadeiro se… |
|---|---|
| `-e f` `-f f` `-d f` `-L f` | Existe / arquivo / diretório / link |
| `-r f` `-w f` `-x f` `-s f` | Legível / gravável / executável / não vazio |
| `-z s` `-n s` | Vazia / não vazia |
| `a = b` `a != b` | Texto igual / diferente |
| `-eq -ne -lt -le -gt -ge` | Comparação **numérica** (em `[ ]`) |
| `[[ $s == pad* ]]` | Casamento de padrão **(Bash)** |
| `[[ $s =~ ^[0-9]+$ ]]` | Regex ERE; grupos em `BASH_REMATCH` **(Bash)** |
| `[[ a && b ]]` `[[ a \|\| b ]]` | E / OU dentro de `[[ ]]` |

### Controle de fluxo ([[if e case]], [[Laços for while e until]])
```bash
if [[ -f $a ]]; then ...; elif (( n > 1 )); then ...; else ...; fi
case $x in a|b) ... ;; *.txt) ... ;; *) ... ;; esac
for f in *.txt; do ...; done
for ((i = 0; i < 5; i++)); do ...; done        # (Bash)
for i in {1..5}; do ...; done                   # (Bash)
while IFS= read -r l; do ...; done < arq        # ler linhas
until cmd; do sleep 1; done
break  continue  break 2
cmd1 && cmd2     cmd1 || cmd2     ! cmd
```

### Funções e arrays ([[Funções - Linux Shell Bash]], [[Arrays - Linux Shell Bash]])
```bash
f() { local a=$1; shift; echo "$a $#"; return 0; }
a=(x y "z w")    "${a[@]}"   ${#a[@]}   ${!a[@]}   a+=(v)   unset 'a[1]'     # indexado
declare -A m; m[k]=v; "${m[k]}"; "${!m[@]}"                                  # associativo (Bash 4+)
mapfile -t linhas < arquivo                                                  # linhas em array (Bash 4+)
```

### Redirecionamento e here-docs ([[Redirecionamento]], [[Here-docs e here-strings]])
| Sintaxe | Efeito |
|---|---|
| `> f` `>> f` `< f` | Saída (sobrescreve) / anexa / entrada |
| `2> f` `2>&1` `&> f` | stderr / junta stderr ao stdout / ambos (Bash) |
| `> /dev/null 2>&1` | Descarta tudo |
| `cmd <<EOF … EOF` | Here-doc (com expansão); `<<'EOF'` literal; `<<-` remove TABs |
| `cmd <<< "texto"` | Here-string **(Bash)** |
| `diff <(cmd1) <(cmd2)` | Substituição de processos **(Bash)** |
| `a \| b` `a \|& b` | Pipe / pipe com stderr **(Bash)** |
| `exec 3< arq` `read -u 3` | Descritores extras |

### Entrada e saída ([[read e leitura de arquivos]])
```bash
read -r -p "Nome: " nome      read -rs -p "Senha: " s     read -r -t 5 resp
printf '%s\n' "$x"            printf '%-10s %5.2f\n' "$a" "$b"
echo "erro" >&2               # mensagens de erro vão para stderr
```

### Sinais, depuração e opções úteis
```bash
trap 'rm -rf -- "$tmp"' EXIT      # limpeza: [[trap e limpeza]]
trap 'exit 130' INT
bash -n s.sh   bash -x s.sh   set -x / set +x     # [[Depuração de scripts]]
shopt -s nullglob globstar extglob dotglob        # opções do Bash
```

### Códigos de saída ([[Códigos de saída]])
| Código | Significado |
|---|---|
| `0` | Sucesso |
| `1`, `2` | Erro genérico / uso incorreto |
| `126`, `127` | Sem permissão / comando não encontrado |
| `128+n` | Terminado pelo sinal `n` (`130` = Ctrl+C, `143` = SIGTERM) |
| `64`, `66`, `69`, `75` | Uso, entrada ausente, serviço indisponível, falha temporária (`sysexits`) |

> [!tip] Antes de entregar um script
> 1. `bash -n` e `shellcheck`. 2. Aspas em tudo. 3. `--` antes de nomes de arquivos. 4. `mktemp` + `trap`. 5. Testar o caminho de erro.

## Armadilhas comuns
- `x = 1` (espaços), `[ $x = a ]` (sem aspas) e `for f in $(ls)`.
- `((i++))` com `set -e` quando `i=0`.
- `cmd | while read` perde variáveis (subshell).
- `#!/bin/sh` com recursos do Bash.

## Exercícios

1. Sem consultar, escreva a forma de obter a extensão de `$arq` e o nome sem extensão.
2. Escreva a linha que lê um arquivo linha a linha preservando espaços e barras.

> [!tip]- Gabarito
> 1. `${arq##*.}` e `${arq%.*}`.
> 2. `while IFS= read -r linha; do ...; done < arquivo`

## Veja também
- [[MOC 04 - Bash Fundamentos]]
- [[MOC 05 - Bash Avançado]]
- [[Cheat Sheet - Atalhos]]
- [[Cheat Sheet - grep, sed e awk]]
- [[MOC 09 - Cheat Sheets]]
