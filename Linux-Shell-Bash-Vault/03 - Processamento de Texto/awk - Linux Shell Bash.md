---
titulo: "awk - Linux Shell Bash"
aliases: []
tags:
  - "linuxshellbash"
  - "texto"
tipo: "ferramenta"
nivel: "intermediario"
relacionados:
  - "[[sed - Linux Shell Bash]]"
  - "[[cut sort e uniq]]"
  - "[[MOC 03 - Processamento de Texto]]"
---

# awk - Linux Shell Bash

## Objetivo
Processar dados em colunas: filtrar, calcular, agrupar e formatar a saída com `awk`.

## Conceito
`awk` é uma linguagem de programação orientada a **registros** (linhas) e **campos** (colunas). Um programa é uma sequência de regras `padrão { ação }`:

```text
awk 'BEGIN { antes } padrão { ação } END { depois }' arquivo
```

- `BEGIN` roda uma vez **antes** de ler a entrada; `END` roda **depois**.
- Sem padrão, a ação vale para **todas** as linhas; sem ação, a linha casada é impressa.
- Por padrão, os campos são separados por **espaços/tabs** (sequências contam como um só separador).

### Variáveis internas
| Variável | Significado |
|---|---|
| `$0` | Linha inteira |
| `$1`, `$2`, … | Campos |
| `NF` | Número de campos da linha |
| `NR` | Número do registro (linha) acumulado |
| `FNR` | Número da linha no arquivo atual |
| `FS` / `OFS` | Separador de campos de entrada / saída |
| `RS` / `ORS` | Separador de registros de entrada / saída |
| `FILENAME` | Nome do arquivo em leitura |

### Funções comuns
`length(s)`, `substr(s,início,tam)`, `index(s,t)`, `split(s,arr,sep)`, `sub(re,rep)`, `gsub(re,rep)`, `tolower(s)`, `toupper(s)`, `sprintf(fmt,...)`, `int(x)`.

## Sintaxe / Exemplos comentados

```bash
mkdir -p /tmp/lab-linux/texto && cd /tmp/lab-linux/texto || exit 1
cat > vendas.txt <<'EOF'
produto qtd preco
caneta 10 2.50
caderno 3 15.00
lapis 25 0.80
caneta 5 2.50
caderno 2 15.00
EOF

awk '{ print $1 }' vendas.txt                 # 1º campo
awk '{ print $1, $3 }' vendas.txt             # campos 1 e 3 (separados por espaço)
awk '{ print $NF }' vendas.txt                # último campo
awk 'NR > 1' vendas.txt                       # pula o cabeçalho (padrão sem ação = imprime)
awk 'NR == 1 || $2 > 5' vendas.txt            # cabeçalho OU qtd > 5
awk '$1 == "caneta"' vendas.txt               # filtra por valor
awk '$1 ~ /^c/' vendas.txt                    # casa regex (começa com "c")
awk 'NF > 0' arquivo                          # remove linhas vazias

# Cálculos
awk 'NR > 1 { total += $2 * $3 } END { print "Total:", total }' vendas.txt
awk 'NR > 1 { s += $2 } END { print s, s/(NR-1) }' vendas.txt     # soma e média
awk 'NR > 1 && $2 > max { max = $2; item = $1 } END { print item, max }' vendas.txt

# Agrupar com arrays associativos
awk 'NR > 1 { q[$1] += $2 } END { for (p in q) print p, q[p] }' vendas.txt
awk 'NR > 1 { c[$1]++ } END { for (p in c) print p, c[p] }' vendas.txt | sort

# Separador personalizado
awk -F: '$3 >= 1000 { print $1, $7 }' /etc/passwd       # usuários comuns e seus shells
awk -F, 'BEGIN { OFS=";" } { $1=$1; print }' pessoas.csv  # troca vírgula por ponto e vírgula

# Formatação
awk 'NR > 1 { printf "%-10s %3d %8.2f\n", $1, $2, $2 * $3 }' vendas.txt

# Passando variáveis do shell
limite=5
awk -v lim="$limite" 'NR > 1 && $2 >= lim { print $1 }' vendas.txt

# Funções de texto
echo "Linux Shell" | awk '{ print toupper($1), length($2) }'
echo "a-b-c" | awk '{ gsub(/-/, "+"); print }'
```

> [!example] Programa em arquivo
> ```bash
> cat > resumo.awk <<'EOF'
> NR > 1 { total[$1] += $2 * $3 }
> END    { for (p in total) printf "%-10s %.2f\n", p, total[p] }
> EOF
> awk -f resumo.awk vendas.txt | sort
> ```

## Armadilhas comuns
- **Aspas:** o programa deve ficar entre **aspas simples** para que o shell não expanda `$1`; para variáveis do shell use `-v`.
- **Ordem de `for (k in array)` é indefinida:** ordene a saída com `sort`.
- **Implementações diferentes:** `gawk` (GNU) tem extensões (`gensub`, `asort`, `PROCINFO`, `--csv` em versões recentes); `mawk` (padrão em alguns Debian/Ubuntu) e o awk do BSD/macOS não têm todas.
- **Comparação numérica × texto:** campos que parecem números são comparados como números; `$1 == "10"` compara texto. Use `$1+0` para forçar número.
- **`-F' '`** difere do padrão: `-F' '` usa **um** espaço como separador (campos vazios); o padrão trata sequências de espaços como um só.
- **CSV com campos entre aspas** contendo vírgula não é tratado por `-F,`.

## Exercícios

1. Imprima apenas os nomes de usuário (campo 1) de `/etc/passwd` com UID ≥ 1000.
2. Some a coluna `qtd` de `vendas.txt`.
3. Calcule o faturamento por produto (qtd × preço).
4. Qual a diferença entre `NR` e `FNR`?

> [!tip]- Gabarito
> 1. `awk -F: '$3 >= 1000 { print $1 }' /etc/passwd`
> 2. `awk 'NR > 1 { s += $2 } END { print s }' vendas.txt`
> 3. `awk 'NR > 1 { t[$1] += $2 * $3 } END { for (p in t) print p, t[p] }' vendas.txt | sort`
> 4. `NR` acumula entre todos os arquivos; `FNR` reinicia a cada arquivo.

## Veja também
- [[sed - Linux Shell Bash]]
- [[cut sort e uniq]]
- [[Expressões regulares BRE e ERE]]
- [[Receitas de texto]]
- [[MOC 03 - Processamento de Texto]]
- [[awk]]
