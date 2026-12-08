---
titulo: "Variáveis - Linux Shell Bash"
aliases: []
tags:
  - "linuxshellbash"
  - "scripting"
tipo: "conceito"
nivel: "iniciante"
relacionados:
  - "[[Aspas e quoting]]"
  - "[[Expansão de parâmetros]]"
  - "[[MOC 04 - Bash Fundamentos]]"
---

# Variáveis - Linux Shell Bash

## Objetivo
Declarar, usar e proteger variáveis em scripts Bash, com atenção a escopo e tipos.

## Conceito
No Bash, variáveis são **strings** por padrão; números são tratados como inteiros apenas em contexto aritmético. Nomes usam letras, dígitos e `_`, sem começar por dígito, e diferenciam maiúsculas de minúsculas.

- **Atribuição:** `nome=valor` — **sem espaços** ao redor do `=`.
- **Leitura:** `$nome` ou `${nome}`.
- **Escopo:** variáveis são **globais** por padrão (dentro do shell/script); em funções, use `local`.
- **Exportar** (`export`) torna a variável visível aos processos filhos ([[Variáveis de ambiente]]).

### Atributos com `declare`
| Opção | Efeito |
|---|---|
| `-i` | Inteiro (avalia aritmética na atribuição) |
| `-r` | Somente leitura |
| `-x` | Exporta |
| `-l` / `-u` | Converte para minúsculas / maiúsculas |
| `-a` / `-A` | Array indexado / associativo |
| `-p` | Mostra a declaração (depuração) |

### Variáveis especiais
| Variável | Valor |
|---|---|
| `$0` | Nome do script |
| `$1` … `$9`, `${10}` | Argumentos posicionais |
| `$#` | Quantidade de argumentos |
| `$@`, `$*` | Todos os argumentos |
| `$?` | Código de saída do último comando |
| `$$` | PID do shell |
| `$!` | PID do último processo em segundo plano |
| `$_` | Último argumento do comando anterior |

## Sintaxe / Exemplos comentados

```bash
#!/usr/bin/env bash
curso="Linux"                    # sem espaços!
versao=2
echo "Curso: $curso, versão $versao"
echo "${curso}Shell"             # chaves delimitam o nome: LinuxShell

hoje=$(date +%F)                 # guarda a saída de um comando
echo "Hoje: $hoje"

curso+=" e Bash"                 # += concatena (Bash)
echo "$curso"

readonly PI=3.14                 # constante
declare -i n=5+3                 # inteiro: n=8
echo "$n"
declare -u maiusculo="abc"       # converte para MAIÚSCULAS (Bash 4)
echo "$maiusculo"

# Variável vazia × não definida
vazia=""
unset naodefinida
echo "[${vazia-padrão}]"         # vazia está definida → imprime []
echo "[${naodefinida-padrão}]"   # não definida → [padrão]

# Escopo em funções
global="externa"
teste() {
  local global="interna"         # local: não altera a variável de fora
  echo "dentro: $global"
}
teste
echo "fora: $global"             # externa

# Nomes dinâmicos (referência indireta)
alvo="curso"
echo "${!alvo}"                  # imprime o valor de $curso
```

> [!example] Argumentos do script
> ```bash
> #!/usr/bin/env bash
> echo "Script: $0"
> echo "Primeiro: $1 | Segundo: $2"
> echo "Total: $#"
> echo "Todos: $*"
> ```
> `./a.sh um dois tres` mostra `Total: 3`.

> [!tip] Convenções
> - **MAIÚSCULAS** para variáveis exportadas/constantes; **minúsculas** para variáveis locais do script.
> - Prefira `local` em funções e evite nomes que colidam com variáveis do sistema (`PATH`, `HOME`, `USER`).

## Armadilhas comuns
- **Espaços na atribuição:** `x = 1` vira um comando chamado `x`.
- **Esquecer aspas ao usar:** `rm $arquivo` falha com espaços; escreva `rm -- "$arquivo"`. Veja [[Aspas e quoting]].
- **`$10` não é o décimo argumento:** é `$1` seguido de `0`; use `${10}`.
- **Variável não definida passa despercebida:** `rm -rf "$dir"/*` com `dir` vazio é perigoso; use `${dir:?}` ou `set -u` ([[Expansão de parâmetros]]).
- **Variáveis alteradas em subshells** (por exemplo, em `cmd | while read ...`) não chegam ao shell pai.
- **Atribuição via `export` mascara o código de saída:** `export x=$(falha)` sempre retorna 0; separe em duas linhas.

## Exercícios

1. Crie variáveis `nome` e `idade` e imprima "Ana tem 30 anos".
2. Qual é a diferença entre `$@` e `$#`?
3. Por que `local` é importante em funções?
4. Como imprimir o décimo argumento do script?

> [!tip]- Gabarito
> 1. `nome=Ana; idade=30; echo "$nome tem $idade anos"`.
> 2. `$@` expande para todos os argumentos; `$#` é o número deles.
> 3. Evita que variáveis da função sobrescrevam variáveis globais com o mesmo nome.
> 4. `echo "${10}"`.

## Veja também
- [[Aspas e quoting]]
- [[Expansão de parâmetros]]
- [[Variáveis de ambiente]]
- [[Arrays - Linux Shell Bash]]
- [[MOC 04 - Bash Fundamentos]]
