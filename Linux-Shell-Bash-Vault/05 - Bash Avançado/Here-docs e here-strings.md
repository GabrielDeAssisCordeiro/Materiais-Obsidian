---
titulo: "Here-docs e here-strings"
aliases: []
tags:
  - "linuxshellbash"
  - "scripting"
tipo: "conceito"
nivel: "intermediario"
relacionados:
  - "[[Redirecionamento]]"
  - "[[Substituição de processos]]"
  - "[[MOC 05 - Bash Avançado]]"
  - "[[read e leitura de arquivos]]"
  - "[[Aspas e quoting]]"
---

# Here-docs e here-strings

## Objetivo
Fornecer texto literal ou gerado como entrada de comandos com `<<` (here-document) e `<<<` (here-string).

## Conceito
- **Here-document (`<<DELIM`):** envia várias linhas ao **stdin** do comando, até uma linha contendo somente o delimitador. É POSIX.
- **Here-string (`<<<texto`):** envia uma **string** (mais uma quebra de linha final) ao stdin. É extensão do Bash/Zsh/ksh (não existe no POSIX `sh`/Dash).

### Variantes do here-doc
| Forma | Efeito |
|---|---|
| `<<EOF` | Expande variáveis, `$(...)` e aritmética; `\` escapa `$`, `` ` `` e `\` |
| `<<'EOF'` (ou `<<"EOF"`, `<<\EOF`) | **Literal**: nenhuma expansão |
| `<<-EOF` | Remove **TABs** (não espaços) do início das linhas, para permitir indentação |

O delimitador deve estar **sozinho na linha**, sem espaços antes (exceto TABs no caso de `<<-`) nem depois.

## Sintaxe / Exemplos comentados

```bash
mkdir -p /tmp/lab-linux/heredoc && cd /tmp/lab-linux/heredoc || exit 1

# Com expansão
usuario=$(whoami)
cat <<EOF
Olá, $usuario!
Hoje é $(date +%F).
Soma: $((2 + 3))
Cifrão literal: \$HOME
EOF

# Sem expansão (literal): ideal para gerar scripts e arquivos de configuração
cat <<'EOF'
O valor de $HOME não será expandido.
Nem $(este comando).
EOF

# Gravar arquivos
cat > config.ini <<'EOF'
[servidor]
host = localhost
porta = 8080
EOF

cat >> config.ini <<EOF
usuario = $usuario
EOF

# Indentação com <<- (somente TABs; no editor, configure para inserir TAB real)
if true; then
	cat <<-EOF
	linha indentada com TAB
	outra linha
	EOF
fi

# Enviar a um comando que lê stdin
sort <<EOF
banana
maçã
abacaxi
EOF

# Gerar um script
cat > hello.sh <<'EOF'
#!/usr/bin/env bash
echo "Olá do script gerado"
EOF
chmod +x hello.sh && ./hello.sh

# Em um pipeline
cat <<EOF | grep -c a
casa
bola
EOF

# Comando remoto (exemplo de padrão; não executa aqui)
# ssh usuario@host bash -s <<'EOF'
# uptime
# EOF
```

### Here-string
```bash
grep -o 'a' <<< "banana"                  # lê da string
read -r a b <<< "um dois"                 # divide a string em variáveis
wc -w <<< "contar quantas palavras"       # 3
bc <<< "scale=2; 10/3"                    # 3.33

var="x y z"
read -ra partes <<< "$var"                # array com as partes
echo "${#partes[@]}"                      # 3
```

> [!example] Mensagem de ajuda dentro de uma função
> ```bash
> usage() {
>   cat <<EOF
> Uso: ${0##*/} [opções] arquivo
>   -h   ajuda
> EOF
> }
> ```
> O delimitador `EOF` fica na coluna 1 (ou com `<<-` e TABs).

> [!tip] `printf` em vez de `echo` para strings
> `cat <<< "texto"` e `printf '%s\n' "texto"` são equivalentes; `printf` é POSIX e mais previsível.

## Armadilhas comuns
- **Espaços antes do delimitador final:** o shell não reconhece e continua lendo até o fim do arquivo ("here-document delimited by end-of-file").
- **`<<-` só remove TABs:** se o editor converte TAB em espaços, a indentação permanece.
- **Expansões indesejadas:** ao gerar scripts ou arquivos com `$`, use `<<'EOF'`.
- **Aspas no delimitador mudam o comportamento**, não só o texto.
- **Here-string acrescenta `\n`:** `wc -c <<< "abc"` retorna 4.
- **Here-docs em funções e laços** exigem atenção à indentação e ao delimitador.
- **Segredos em here-docs** ficam no script (e podem ir ao histórico se digitados no terminal).
- **`<<<` não existe em Dash/POSIX sh.**

## Exercícios

1. Gere um arquivo `.env` com três variáveis usando here-doc literal.
2. Qual é a diferença entre `<<EOF` e `<<'EOF'`?
3. Use uma here-string para contar quantas letras `a` há em "banana".
4. Por que `<<-` costuma não funcionar em editores configurados para espaços?

> [!tip]- Gabarito
> 1. `cat > .env <<'EOF'` + linhas `A=1`, `B=2`, `C=3` + `EOF`.
> 2. Sem aspas há expansão de variáveis e comandos; com aspas o texto é literal.
> 3. `grep -o a <<< banana | wc -l` → 3.
> 4. Porque só remove TABs; espaços de indentação permanecem no texto.

## Veja também
- [[Redirecionamento]]
- [[Substituição de processos]]
- [[read e leitura de arquivos]]
- [[Aspas e quoting]]
- [[MOC 05 - Bash Avançado]]
