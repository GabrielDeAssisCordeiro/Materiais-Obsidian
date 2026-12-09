---
titulo: "Cheat Sheet - grep, sed e awk"
aliases:
  - "Cheat Sheet grep sed awk"
tags:
  - "linuxshellbash"
  - "cheat-sheet"
  - "texto"
tipo: "cheatsheet"
nivel: "intermediario"
relacionados:
  - "[[grep - Linux Shell Bash]]"
  - "[[sed - Linux Shell Bash]]"
  - "[[awk - Linux Shell Bash]]"
  - "[[MOC 09 - Cheat Sheets]]"
  - "[[Expressões regulares BRE e ERE]]"
  - "[[Receitas de texto]]"
---

# Cheat Sheet - grep, sed e awk

## Objetivo
Referência rápida das opções e dos idiomas mais usados de `grep`, `sed`, `awk` e das expressões regulares POSIX.

## Conceito
`grep` **filtra** linhas, `sed` **transforma** texto e `awk` **processa colunas** e calcula. Os três usam expressões regulares ([[Expressões regulares BRE e ERE]]): BRE no `grep` e no `sed` por padrão, ERE no `awk` (e com `-E` nos outros). Opções marcadas com *GNU* podem não existir em BSD/macOS.

## Sintaxe / Exemplos comentados

### Expressões regulares
| Elemento | Significado |
|---|---|
| `.` `^` `$` | Qualquer caractere / início / fim da linha |
| `[abc]` `[^abc]` `[a-z]` | Conjunto / negação / intervalo |
| `[[:digit:]]` `[[:alpha:]]` `[[:space:]]` | Classes POSIX |
| `*` | Zero ou mais do anterior |
| ERE: `+` `?` `\|` `()` `{n,m}` | Um ou mais / opcional / ou / grupo / repetição |
| BRE: `\+` `\?` `\|` `\(\)` `\{n,m\}` | Mesmos, com barra (`\+ \? \|` são extensões GNU) |
| `\b` `\w` `\s` | Limite de palavra / palavra / espaço (extensões GNU) |
| `\1` | Referência ao grupo capturado |

### grep ([[grep - Linux Shell Bash]])
| Opção | Efeito |
|---|---|
| `-i` `-v` `-w` `-x` | Ignora caixa / inverte / palavra inteira / linha inteira |
| `-n` `-c` `-o` `-q` | Número da linha / conta linhas / só o trecho casado / silencioso |
| `-E` `-F` `-P` | ERE / texto fixo / PCRE (*GNU*) |
| `-r` `-l` `-L` `-H` `-h` | Recursivo / só nomes que casam / que não casam / com nome / sem nome |
| `-A n` `-B n` `-C n` | Contexto depois / antes / ao redor |
| `-e p1 -e p2` `-f arq` | Vários padrões / padrões de um arquivo |
| `--include='*.sh'` `--exclude-dir=.git` | Filtros em buscas recursivas |

Códigos de saída: `0` casou, `1` não casou, `2` erro.
```bash
grep -rn --include='*.sh' 'TODO' .            # TODOs em scripts
grep -v '^#' arq | grep -v '^$'               # sem comentários e linhas vazias
grep -oE '[0-9]{1,3}(\.[0-9]{1,3}){3}' arq    # IPs
ps aux | grep '[s]shd'                        # evita casar o próprio grep
```

### sed ([[sed - Linux Shell Bash]])
| Comando | Efeito |
|---|---|
| `s/a/b/` `s/a/b/g` `s/a/b/2` | Substitui a 1ª / todas / a 2ª ocorrência por linha |
| `s\|a\|b\|` | Delimitador alternativo |
| `&` `\1` | Trecho casado / grupo (com `-E` ou `\( \)`) |
| `d` `p` `-n` | Apaga / imprime / suprime a saída automática |
| `N,Mp` `$` `/re/` `/a/,/b/` | Endereços: intervalo, última linha, regex, bloco |
| `i\` `a\` `c\` | Insere antes / acrescenta depois / troca a linha |
| `-E` `-e` `-f arq` | ERE / vários comandos / script em arquivo |
| `-i` `-i.bak` | In-place / com backup (BSD: `-i ''`) |

```bash
sed 's/[[:space:]]*$//' arq              # remove espaços no fim
sed '/^#/d;/^$/d' arq                    # remove comentários e vazias
sed -n '10,20p' arq                      # linhas 10 a 20
sed -E 's/([0-9]+)-([0-9]+)/\2-\1/' arq  # troca ordem com grupos
sed -i.bak 's/antigo/novo/g' arq         # edita com backup
```

### awk ([[awk - Linux Shell Bash]])
| Elemento | Significado |
|---|---|
| `$0` `$1` `$NF` | Linha / 1º campo / último campo |
| `NR` `NF` `FNR` `FILENAME` | Nº da linha / nº de campos / linha no arquivo / nome do arquivo |
| `-F:` `FS` `OFS` | Separador de entrada / de saída |
| `BEGIN{}` `END{}` | Antes / depois de ler a entrada |
| `padrão { ação }` | Regra: executa a ação nas linhas que casam |
| `$1 ~ /re/` `!~` | Casa / não casa regex |
| `a[k]++` `for (k in a)` | Contadores e arrays associativos (ordem indefinida) |
| `length() substr() split() sub() gsub() tolower() toupper() sprintf()` | Funções de texto |
| `-v var="$x"` | Passa variável do shell |

```bash
awk '{print $1, $NF}' arq                       # primeiro e último campo
awk -F: '$3 >= 1000 {print $1}' /etc/passwd     # filtra por valor
awk 'NR > 1 {s += $2} END {print s}' arq        # soma da coluna 2 (sem cabeçalho)
awk '{c[$1]++} END {for (k in c) print k, c[k]}' arq | sort   # contagem por chave
awk 'NF' arq                                    # remove linhas vazias
awk -v lim=5 '$2 > lim' arq                     # usando variável do shell
```

### Qual usar?
| Tarefa | Ferramenta |
|---|---|
| Achar linhas | `grep` |
| Substituir / apagar / extrair intervalos | `sed` |
| Colunas, somas, médias, agrupamentos | `awk` |
| Colunas simples com delimitador fixo | `cut` |
| Achar arquivos | `find` |
| Aplicar um comando a muitos itens | `xargs` ou `find -exec` |

> [!tip] Depure regex com `grep -o`
> `grep -oE 'padrão' arquivo` mostra exatamente o que cada ocorrência casou.

## Armadilhas comuns
- Esquecer as aspas simples no padrão ou no programa.
- Usar `+`, `?`, `|` em BRE sem `-E`.
- `sed -i` sem backup em muitos arquivos; `grep -c` conta linhas, não ocorrências.
- `awk` com `-F' '` não equivale ao separador padrão (espaços repetidos).
- CSV com aspas e vírgulas internas exige ferramenta específica.

## Exercícios

1. Escreva um comando que liste, sem repetição, os IPs presentes em um log.
2. Como imprimir só a coluna 2 das linhas cujo campo 1 é `caneta`?
3. Troque `foo` por `bar` em todos os `.txt` do diretório atual, mantendo backup.

> [!tip]- Gabarito
> 1. `grep -oE '[0-9]{1,3}(\.[0-9]{1,3}){3}' log | sort -u`
> 2. `awk '$1 == "caneta" {print $2}' arquivo`
> 3. `sed -i.bak 's/foo/bar/g' *.txt` (GNU) ou `find . -maxdepth 1 -name '*.txt' -exec sed -i.bak 's/foo/bar/g' {} +`

## Veja também
- [[grep - Linux Shell Bash]]
- [[sed - Linux Shell Bash]]
- [[awk - Linux Shell Bash]]
- [[Expressões regulares BRE e ERE]]
- [[Receitas de texto]]
- [[MOC 09 - Cheat Sheets]]
