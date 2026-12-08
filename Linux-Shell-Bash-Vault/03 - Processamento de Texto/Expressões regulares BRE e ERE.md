---
titulo: "Expressões regulares BRE e ERE"
aliases: []
tags:
  - "linuxshellbash"
  - "texto"
tipo: "conceito"
nivel: "intermediario"
relacionados:
  - "[[grep - Linux Shell Bash]]"
  - "[[sed - Linux Shell Bash]]"
  - "[[awk - Linux Shell Bash]]"
  - "[[MOC 03 - Processamento de Texto]]"
---

# Expressões regulares BRE e ERE

## Objetivo
Escrever padrões em **BRE** (*Basic*) e **ERE** (*Extended*), os dois dialetos POSIX usados por `grep`, `sed` e `awk`.

## Conceito
Uma **expressão regular** descreve um conjunto de textos. Diferente do [[Globbing]] (que casa nomes de arquivos), a regex casa **conteúdo**.

### Elementos comuns
| Elemento | Significado |
|---|---|
| `.` | Qualquer caractere (exceto o fim de linha) |
| `^` / `$` | Início / fim da linha |
| `[abc]`, `[a-z]` | Um caractere do conjunto / intervalo |
| `[^abc]` | Um caractere fora do conjunto |
| `[[:digit:]]`, `[[:alpha:]]`, `[[:space:]]`, `[[:upper:]]` | Classes POSIX |
| `*` | Zero ou mais do item anterior |
| `\.` | Ponto literal (escape) |

### Diferenças BRE × ERE
Em **BRE**, vários operadores são **literais** a menos que precedidos de `\`. Em **ERE**, são operadores diretamente.

| Função | BRE | ERE |
|---|---|---|
| Um ou mais | `\+` (extensão GNU) | `+` |
| Zero ou um | `\?` (extensão GNU) | `?` |
| Alternância (ou) | `\|` (extensão GNU) | `\|` sem barra: `a|b` |
| Agrupamento | `\(...\)` | `(...)` |
| Repetição `n` a `m` | `\{n,m\}` | `{n,m}` |
| Referência ao grupo | `\1` | `\1` (extensão em muitas implementações; `awk` não suporta) |

> [!tip] Regra prática
> Prefira **ERE** (`grep -E`, `sed -E`, `awk`): é mais legível, pois os operadores não precisam de barra invertida.

### Ferramentas e dialetos
| Ferramenta | Dialeto padrão | ERE |
|---|---|---|
| `grep` | BRE | `grep -E` (substitui o antigo `egrep`) |
| `sed` | BRE | `sed -E` (GNU e BSD; `-r` é o equivalente histórico do GNU) |
| `awk` | ERE | — |
| `grep -P` | PCRE (Perl), extensão GNU | — (suporta `\d`, `\w`, *lookahead*, quantificadores preguiçosos) |

### Extensões GNU úteis
`\b` (limite de palavra), `\<` e `\>` (início/fim de palavra), `\w` (letra, dígito ou `_`), `\s` (espaço), `\d` **não** existe em BRE/ERE (use `[0-9]` ou `[[:digit:]]`).

### Gulosidade
`*`, `+` e `{n,m}` são **gulosos**: casam o máximo possível. BRE/ERE não têm quantificadores preguiçosos; para isso use `grep -P` ou ajuste o padrão (`[^"]*` em vez de `.*`).

## Sintaxe / Exemplos comentados

```bash
mkdir -p /tmp/lab-linux/texto && cd /tmp/lab-linux/texto || exit 1
cat > regex.txt <<'EOF'
ana@exemplo.com
bruno.silva@empresa.com.br
telefone: (81) 99999-1234
ip: 192.168.0.10
data: 2026-11-18
Erro: falha no disco
erro: tente novamente
EOF

grep '^ip' regex.txt                         # começa com "ip"
grep 'br$' regex.txt                         # termina com "br"
grep -E '[0-9]{4}-[0-9]{2}-[0-9]{2}' regex.txt        # data AAAA-MM-DD
grep -E '^[[:alpha:]]+@[[:alnum:].]+\.[a-z]+$' regex.txt   # e-mail simples
grep -E '\(?[0-9]{2}\)? ?9[0-9]{4}-[0-9]{4}' regex.txt     # telefone
grep -E '([0-9]{1,3}\.){3}[0-9]{1,3}' regex.txt       # IPv4 (aproximado)
grep -iE '^erro' regex.txt                            # -i ignora a caixa
grep 'a\|b' regex.txt                                 # BRE: alternância (GNU)
grep -E 'falha|tente' regex.txt                       # ERE: alternância
grep -E '(ab)+' <<< "ababab"                          # grupo repetido
echo "abcabc" | sed -E 's/(abc)\1/X/'                 # referência ao grupo: "X"
```

> [!example] Testar rapidamente
> `grep -oE 'padrão' arquivo` imprime **apenas o trecho** que casou, ótimo para depurar a regex.

## Armadilhas comuns
- **Usar `*` como no globbing:** em regex, `*` repete o item anterior; "qualquer coisa" é `.*`.
- **Esquecer de escapar o ponto:** `192.168.0.1` também casa `192x168y0z1`; use `192\.168\.0\.1`.
- **Misturar BRE com ERE:** `grep 'a+'` busca "a+" literal; use `grep -E 'a+'` ou `grep 'a\+'`.
- **Aspas ausentes:** o shell pode interpretar `*`, `?`, `(`, `|`, `$`; use aspas simples.
- **Validar e-mail/IP perfeitamente com regex:** é complicado; as expressões acima são aproximadas.
- **Portabilidade:** `\+`, `\?`, `\|`, `\b`, `\w` e `-P` são extensões GNU e podem falhar em BSD/macOS.

## Exercícios

1. Escreva uma ERE que case datas no formato `DD/MM/AAAA`.
2. Qual a diferença de `grep 'a+'` e `grep -E 'a+'`?
3. Como casar apenas linhas que começam com um dígito?
4. Como imprimir só o trecho que casou com o padrão?

> [!tip]- Gabarito
> 1. `[0-9]{2}/[0-9]{2}/[0-9]{4}` (com `grep -E`).
> 2. O primeiro procura o texto literal `a+`; o segundo, uma ou mais letras `a`.
> 3. `grep '^[0-9]' arquivo`.
> 4. `grep -o` (com `-E` se usar ERE).

## Veja também
- [[grep - Linux Shell Bash]]
- [[sed - Linux Shell Bash]]
- [[awk - Linux Shell Bash]]
- [[Globbing]]
- [[MOC 03 - Processamento de Texto]]
