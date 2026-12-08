---
titulo: "sed - Linux Shell Bash"
aliases: []
tags:
  - "linuxshellbash"
  - "texto"
  - "terminal"
tipo: "ferramenta"
nivel: "intermediario"
relacionados:
  - "[[Expressões regulares BRE e ERE]]"
  - "[[awk - Linux Shell Bash]]"
  - "[[MOC 03 - Processamento de Texto]]"
---

# sed - Linux Shell Bash

## Objetivo
Transformar texto em fluxo com o editor `sed`: substituir, apagar, imprimir trechos e editar arquivos in-place.

## Conceito
`sed` (*stream editor*) lê o texto **linha por linha**, aplica comandos a cada linha (opcionalmente restritos por **endereços**) e imprime o resultado. O arquivo original **não** é modificado, a menos que se use `-i`.

Estrutura: `sed [opções] 'endereço comando' arquivo`

| Comando | Efeito |
|---|---|
| `s/padrão/substituição/flags` | Substitui |
| `d` | Apaga a linha |
| `p` | Imprime a linha (com `-n`, só as impressas) |
| `y/abc/xyz/` | Transliteração, como `tr` |
| `a`, `i`, `c` | Adiciona depois, insere antes, troca a linha (forma de uma linha: GNU) |
| `q` | Sai |

Flags do `s`: `g` (todas as ocorrências na linha), `i` (ignora a caixa, GNU), `p` (imprime se substituiu), número `N` (apenas a N-ésima ocorrência).

Endereços: `5` (linha 5), `2,4` (intervalo), `$` (última linha), `/regex/` (linhas que casam), `/ini/,/fim/` (bloco), `1~2` (linhas ímpares, GNU).

## Sintaxe / Exemplos comentados

```bash
mkdir -p /tmp/lab-linux/texto && cd /tmp/lab-linux/texto || exit 1
cat > config.txt <<'EOF'
# configuração de exemplo
host = localhost
porta = 8080

modo = teste
usuario = ana   
EOF

# Substituição
sed 's/localhost/127.0.0.1/' config.txt       # primeira ocorrência de cada linha
sed 's/e/E/g' config.txt                      # todas as ocorrências
sed 's|/usr/bin|/opt/bin|' arquivo            # delimitador alternativo (evita escapar "/")
sed -E 's/([a-z]+) = ([a-z0-9.]+)/\2 <- \1/' config.txt   # grupos e referências
sed 's/modo = teste/&-1/' config.txt          # & representa o trecho casado

# Apagar
sed '1d' config.txt                           # apaga a linha 1
sed '$d' config.txt                           # apaga a última
sed '/^#/d' config.txt                        # apaga comentários
sed '/^$/d' config.txt                        # apaga linhas vazias
sed '/^#/d;/^$/d' config.txt                  # várias regras separadas por ;
sed 's/[[:space:]]*$//' config.txt            # remove espaços no fim das linhas

# Imprimir trechos (-n suprime a saída automática)
sed -n '2,3p' config.txt                      # linhas 2 e 3
sed -n '/porta/p' config.txt                  # equivale a grep porta
sed -n '/host/,/modo/p' config.txt            # bloco entre dois padrões
sed -n '$=' config.txt                        # número de linhas

# Inserir / trocar (forma GNU de uma linha)
sed '2i # linha inserida antes da 2' config.txt
sed '/porta/a # comentário depois da porta' config.txt
sed '/modo/c modo = producao' config.txt

# Múltiplos comandos
sed -e 's/host/HOST/' -e 's/porta/PORTA/' config.txt
```

### Edição in-place
```bash
cp config.txt config.bak
sed -i 's/8080/9090/' config.txt               # GNU: edita o arquivo
sed -i.orig 's/9090/7070/' config.txt          # GNU: mantém cópia em config.txt.orig
# BSD/macOS exige um argumento após -i:  sed -i '' 's/a/b/' arquivo
diff config.bak config.txt
```

> [!warning] Teste antes de usar `-i`
> Rode primeiro **sem** `-i` e confira a saída. Para segurança, use `-i.bak` e guarde o backup. Em shells interativos com `sed -i` aplicado a muitos arquivos, um erro de regex pode corromper todos.

> [!tip] Portabilidade
> `-i` sem sufixo, `\t` no padrão, `\+`, `\|`, `I`, comandos `a/i/c` de uma linha e `-E` com certas sintaxes variam entre GNU e BSD/macOS. Em scripts portáveis, evite essas extensões ou use `perl -pi -e`.

## Armadilhas comuns
- **Aspas duplas × simples:** com aspas duplas, o shell expande `$` e `` ` ``. Para variáveis use aspas duplas conscientemente: `sed "s/x/$var/"` (e escape o `/` ou use outro delimitador se `$var` tiver barras).
- **BRE por padrão:** `+`, `?` e `|` precisam de `-E` ou da barra invertida.
- **`s/a/b/` altera apenas a primeira ocorrência** por linha; use `g`.
- **Linhas com `/` na regex:** troque o delimitador (`s|a/b|c|`).
- **Ler e gravar o mesmo arquivo:** `sed ... arq > arq` o esvazia; use `-i`.
- **`sed` não entende CRLF:** remova o `\r` antes (`tr -d '\r'`).

## Exercícios

1. Troque `localhost` por `127.0.0.1` em `config.txt` sem modificar o arquivo.
2. Remova comentários e linhas em branco.
3. Mostre apenas as linhas 2 a 3.
4. Como substituir `/usr/local` por `/opt` sem escapar as barras?

> [!tip]- Gabarito
> 1. `sed 's/localhost/127.0.0.1/' config.txt`
> 2. `sed '/^#/d;/^$/d' config.txt`
> 3. `sed -n '2,3p' config.txt`
> 4. `sed 's|/usr/local|/opt|g' arquivo`

## Veja também
- [[Expressões regulares BRE e ERE]]
- [[awk - Linux Shell Bash]]
- [[grep - Linux Shell Bash]]
- [[Receitas de texto]]
- [[MOC 03 - Processamento de Texto]]
- [[sed]]
