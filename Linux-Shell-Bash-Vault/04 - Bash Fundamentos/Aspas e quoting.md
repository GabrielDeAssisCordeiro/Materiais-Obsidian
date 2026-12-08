---
titulo: "Aspas e quoting"
aliases: []
tags:
  - "linuxshellbash"
  - "scripting"
tipo: "conceito"
nivel: "iniciante"
relacionados:
  - "[[Variáveis - Linux Shell Bash]]"
  - "[[Expansão de parâmetros]]"
  - "[[MOC 04 - Bash Fundamentos]]"
---

# Aspas e quoting

## Objetivo
Dominar aspas simples, duplas e barra invertida para evitar os erros mais comuns em scripts: divisão de palavras e expansão indesejada de padrões.

## Conceito
Depois de substituir variáveis e comandos, o Bash faz **divisão de palavras** (usando `IFS`, por padrão espaço, TAB e quebra de linha) e **expansão de nomes de arquivo** (globbing) sobre o resultado **sem aspas**. As aspas controlam isso.

| Forma | O que protege | Expande `$var`, `$(...)`, `` `...` ``? |
|---|---|---|
| `'texto'` | Tudo é literal | **Não** |
| `"texto"` | Espaços e globbing; preserva o texto como **um só argumento** | **Sim** (e `\` escapa `$ ` " \`) |
| `\c` | O caractere seguinte | Não |
| `$'texto'` | Interpreta escapes ANSI-C (`\n`, `\t`, `\x41`) — Bash/Zsh/ksh, **não** POSIX | Não |

> [!tip] Regra de ouro
> **Coloque aspas duplas em toda expansão** (`"$var"`, `"$(cmd)"`, `"$@"`), a menos que queira conscientemente a divisão e o globbing.

## Sintaxe / Exemplos comentados

```bash
mkdir -p /tmp/lab-linux/aspas && cd /tmp/lab-linux/aspas || exit 1

nome="Ana Maria"
echo $nome                 # sem aspas: 2 argumentos (Ana, Maria)
echo "$nome"               # 1 argumento
echo '$nome'               # literal: $nome
echo "Custo: \$10"         # escapa o cifrão
echo 'It'\''s ok'          # aspas simples dentro de aspas simples: fecha, \', reabre
echo $'linha1\nlinha2\tTAB'

# O problema clássico: nomes com espaços
touch "meu arquivo.txt"
arq="meu arquivo.txt"
ls -l $arq                 # erro: procura "meu" e "arquivo.txt"
ls -l "$arq"               # correto

# Globbing indesejado
padrao="*.txt"
echo $padrao               # expande para os arquivos .txt existentes
echo "$padrao"             # imprime *.txt literalmente

# Comandos entre aspas
lista="$(ls)"              # aspas duplas preservam quebras de linha
echo "$lista"

# Aspas aninhadas dentro de $( ): cada nível é independente
echo "Dir: $(basename "$PWD")"
```

### `"$@"` e `"$*"`
```bash
f() {
  echo "--- \"\$@\":"; for a in "$@"; do echo "[$a]"; done
  echo "--- \"\$*\":"; for a in "$*"; do echo "[$a]"; done
}
f "um dois" tres
# "$@" → [um dois] [tres]   (preserva cada argumento)
# "$*" → [um dois tres]     (uma só string, unida pelo 1º caractere de IFS)
```
Use `"$@"` na imensa maioria dos casos.

### Onde as aspas **não** são necessárias
```bash
x=$y                       # lado direito de atribuição simples
[[ $x == abc ]]            # dentro de [[ ]] não há divisão de palavras
case $x in ... esac        # o valor do case
```
Mesmo assim, colocar aspas é inofensivo e mantém o hábito.

### Aspas e o lado direito do `[[ == ]]`
```bash
[[ "abc" == a* ]] && echo "casa o padrão"     # sem aspas: glob
[[ "abc" == "a*" ]] || echo "literal: não casa"   # com aspas: texto literal
```

> [!example] Alterando `IFS`
> ```bash
> IFS=, read -r a b c <<< "x,y,z"     # divide por vírgula somente neste comando
> echo "$a|$b|$c"
> ```

## Armadilhas comuns
- **`for f in $(ls)`:** quebra em espaços e globs; use `for f in *` ou `find`.
- **Aspas simples quando se quer variável:** `echo '$HOME'` imprime literal.
- **`!` dentro de aspas duplas em shell interativo** dispara a expansão de histórico; use aspas simples.
- **Aspas em `=~`:** em `[[ $s =~ "regex" ]]`, a parte entre aspas é tratada como **texto literal**; guarde a regex em uma variável (`re='^a.*b$'; [[ $s =~ $re ]]`).
- **`echo "$var"` com valor `-n` ou `-e`** vira opção do `echo`; prefira `printf '%s\n' "$var"`.
- **Zsh** não divide palavras em expansões sem aspas (por padrão), o que muda o comportamento; escreva sempre com aspas para ter o mesmo resultado nos dois.

## Exercícios

1. Por que `ls -l $arq` falha com `arq="meu arquivo.txt"`?
2. Qual é a saída de `echo '$HOME'` e de `echo "$HOME"`?
3. Escreva uma função que conte seus argumentos corretamente mesmo com espaços.
4. Como imprimir uma aspa simples dentro de uma string entre aspas simples?

> [!tip]- Gabarito
> 1. Sem aspas, o valor é dividido em duas palavras (`meu` e `arquivo.txt`).
> 2. `$HOME` literal e o caminho do seu diretório pessoal.
> 3. `contar() { echo "$#"; }` e chamar `contar "a b" c` → 2.
> 4. `'It'\''s'` (fecha, escapa, reabre) ou use aspas duplas: `"It's"`.

## Veja também
- [[Variáveis - Linux Shell Bash]]
- [[Expansão de parâmetros]]
- [[Testes com test e colchetes]]
- [[Globbing]]
- [[MOC 04 - Bash Fundamentos]]
