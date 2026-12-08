---
titulo: "read e leitura de arquivos linha a linha"
aliases: []
tags:
  - "linuxshellbash"
  - "scripting"
  - "arquivos"
tipo: "conceito"
nivel: "intermediario"
relacionados:
  - "[[Laços for while e until]]"
  - "[[Redirecionamento]]"
  - "[[MOC 04 - Bash Fundamentos]]"
---

# read e leitura de arquivos linha a linha

## Objetivo
Ler entrada do usuário e processar arquivos linha por linha com `read`, de forma correta e segura.

## Conceito
`read` é um comando interno que lê **uma linha** do stdin, divide-a em campos de acordo com `IFS` e atribui às variáveis informadas. Retorna **0** enquanto conseguir ler e **≠ 0** no fim da entrada, o que o torna ideal como condição de `while`.

| Opção | Efeito | POSIX? |
|---|---|---|
| `-r` | **Não** interpreta `\` (use sempre) | Sim |
| `-p "texto"` | Exibe um prompt | Não (Bash) |
| `-s` | Não ecoa o que é digitado (senhas) | Não (Bash) |
| `-t N` | Tempo limite de N segundos | Não (Bash) |
| `-n N` | Lê no máximo N caracteres | Não (Bash) |
| `-a arr` | Guarda os campos em um array | Não (Bash) |
| `-d delim` | Termina a leitura no delimitador, e não na quebra de linha | Não (Bash) |
| `-u fd` | Lê do descritor `fd` | Não (Bash) |

## Sintaxe / Exemplos comentados

### Entrada interativa
```bash
#!/usr/bin/env bash
read -r -p "Seu nome: " nome
echo "Olá, $nome!"

read -r -s -p "Senha: " senha; echo          # -s esconde a digitação; echo quebra a linha
read -r -t 5 -p "Responda em 5s: " resp || echo "tempo esgotado"
read -r -n 1 -p "Continuar? [s/n] " conf; echo
[[ $conf == [sS] ]] && echo "continuando"

# Dois campos
read -r nome sobrenome <<< "Ana Silva"        # here-string
echo "$sobrenome, $nome"

# Resto da linha vai para a última variável
read -r a b resto <<< "um dois três quatro cinco"
echo "$a | $b | $resto"                       # um | dois | três quatro cinco
```

### O laço padrão: ler arquivo linha a linha
```bash
mkdir -p /tmp/lab-linux/leitura && cd /tmp/lab-linux/leitura || exit 1
printf 'primeira linha\n  segunda com espaços  \nterceira\\com barra\n' > entrada.txt

while IFS= read -r linha; do
  echo "[$linha]"
done < entrada.txt
```

Por que `IFS= read -r`?
- **`IFS=`** impede que espaços/tabs no início e no fim da linha sejam removidos.
- **`-r`** impede que `\` seja tratada como escape.

### Linha final sem quebra de linha
```bash
printf 'a\nb' > sem-newline.txt                # a última linha não termina em \n
while IFS= read -r linha || [ -n "$linha" ]; do
  echo "linha: $linha"
done < sem-newline.txt
```

### Dividindo campos (CSV simples)
```bash
printf 'Ana,31,Recife\nBruno,25,Curitiba\n' > pessoas.csv
while IFS=, read -r nome idade cidade; do
  echo "$nome ($idade) mora em $cidade"
done < pessoas.csv

# Passwd: campos separados por ":"
while IFS=: read -r user _ uid _ _ home shell; do
  (( uid >= 1000 )) && echo "$user -> $home ($shell)"
done < /etc/passwd
```
Usar `_` como nome descartável é uma convenção para campos ignorados.

### Lendo a saída de um comando
```bash
# Pipe: o laço roda em subshell (variáveis alteradas são perdidas)
ls /etc | while read -r f; do echo "$f"; done

# Substituição de processos (Bash): o laço roda no shell atual
total=0
while IFS= read -r f; do
  total=$((total + 1))
done < <(ls /etc)
echo "itens: $total"

# Nomes com qualquer caractere (inclusive quebra de linha)
while IFS= read -r -d '' f; do
  echo "arquivo: $f"
done < <(find /tmp/lab-linux -type f -print0)
```

### Carregar o arquivo inteiro em um array
```bash
mapfile -t linhas < entrada.txt                # Bash 4+
echo "${#linhas[@]} linhas"
printf '%s\n' "${linhas[0]}"
```

### Evitando que um comando "roube" o stdin do laço
```bash
while IFS= read -r host <&3; do                # lê a lista pelo descritor 3
  ssh "$host" uptime                           # ssh pode usar o stdin sem atrapalhar
done 3< hosts.txt
# alternativa: ssh -n "$host" ... ou comando < /dev/null
```

> [!example] Menu simples
> ```bash
> while true; do
>   read -r -p "Comando (listar/sair): " c
>   case $c in
>     listar) ls ;;
>     sair)   break ;;
>     *)      echo "opção inválida" ;;
>   esac
> done
> ```

## Armadilhas comuns
- **Esquecer `-r`:** barras invertidas são consumidas e linhas terminadas em `\` são unidas.
- **Esquecer `IFS=`:** espaços nas pontas das linhas somem.
- **`for linha in $(cat arquivo)`:** divide por espaços, não por linhas.
- **`cat arquivo | while read ...`:** cria subshell; variáveis modificadas somem. Prefira `done < arquivo`.
- **Última linha sem `\n` é ignorada** pelo `while read` simples; use `|| [ -n "$linha" ]`.
- **`read` sem variável** grava em `REPLY`.
- **Comandos dentro do laço que leem o stdin** (`ssh`, `mplayer`, `ffmpeg`) consomem o arquivo; use `-n`, `< /dev/null` ou outro descritor.
- **`-p`, `-s`, `-t`, `-n`, `-a` não são POSIX:** em `sh`, use `printf` para o prompt e `stty -echo` para esconder a entrada.
- **CSV real** (aspas, vírgulas dentro de campos) não é tratado por `IFS=,`.

## Exercícios

1. Escreva um laço que imprima cada linha de `/etc/hostname` entre colchetes.
2. Leia `/etc/passwd` e liste usuário e shell dos usuários com UID ≥ 1000.
3. Peça um número ao usuário e valide se ele é inteiro.
4. Por que `IFS= read -r linha` é o padrão recomendado?

> [!tip]- Gabarito
> 1. `while IFS= read -r l; do echo "[$l]"; done < /etc/hostname`
> 2. `while IFS=: read -r u _ id _ _ _ sh; do (( id >= 1000 )) && echo "$u $sh"; done < /etc/passwd`
> 3. `read -r -p "N: " n; [[ $n =~ ^-?[0-9]+$ ]] || { echo inválido >&2; exit 1; }`
> 4. `IFS=` preserva espaços nas pontas e `-r` evita a interpretação de `\`, mantendo a linha fiel ao original.

## Veja também
- [[Laços for while e until]]
- [[Redirecionamento]]
- [[Arrays - Linux Shell Bash]]
- [[Pipes - Linux Shell Bash]]
- [[MOC 05 - Bash Avançado]]
- [[MOC 04 - Bash Fundamentos]]
