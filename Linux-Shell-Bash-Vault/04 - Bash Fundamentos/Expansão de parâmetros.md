---
titulo: "Expansão de parâmetros"
aliases: []
tags:
  - "linuxshellbash"
  - "scripting"
tipo: "conceito"
nivel: "intermediario"
relacionados:
  - "[[Variáveis - Linux Shell Bash]]"
  - "[[Aritmética, substituição de comandos e chaves]]"
  - "[[MOC 04 - Bash Fundamentos]]"
---

# Expansão de parâmetros

## Objetivo
Usar a sintaxe `${...}` para valores padrão, validação, tamanho, remoção de prefixos/sufixos e substituição de texto sem chamar programas externos.

## Conceito
A expansão de parâmetros é uma das partes mais poderosas do shell. Várias formas são **POSIX** (funcionam em `sh`/Dash); outras são **extensões do Bash** (marcadas abaixo).

### Valores padrão e validação (POSIX)
| Forma | Resultado |
|---|---|
| `${v:-padrão}` | `padrão` se `v` estiver **não definida ou vazia** |
| `${v-padrão}` | `padrão` apenas se **não definida** (vazia continua vazia) |
| `${v:=padrão}` | Como `:-`, mas **atribui** o padrão a `v` |
| `${v:?mensagem}` | Se vazia/indefinida, mostra a mensagem em stderr e **aborta** o script |
| `${v:+alternativa}` | `alternativa` se `v` estiver definida e não vazia; senão, vazio |

### Tamanho e remoção de padrões (POSIX)
| Forma | Resultado |
|---|---|
| `${#v}` | Comprimento |
| `${v#padrão}` | Remove o **menor** prefixo que casa |
| `${v##padrão}` | Remove o **maior** prefixo |
| `${v%padrão}` | Remove o **menor** sufixo |
| `${v%%padrão}` | Remove o **maior** sufixo |

### Extensões do Bash
| Forma | Resultado |
|---|---|
| `${v:início:tam}` | Substring |
| `${v/padrão/subst}` | Substitui a 1ª ocorrência |
| `${v//padrão/subst}` | Substitui todas |
| `${v^}` / `${v^^}` | Primeira letra / tudo em MAIÚSCULAS (Bash 4+) |
| `${v,}` / `${v,,}` | Primeira letra / tudo em minúsculas (Bash 4+) |
| `${!v}` | Referência indireta |

Os padrões usados em `#`, `%` e `/` são **globs** (não regex).

## Sintaxe / Exemplos comentados

```bash
#!/usr/bin/env bash

# Valores padrão
nome=""
echo "${nome:-visitante}"        # visitante (vazia → padrão)
echo "${nome-visitante}"         # (vazio: está definida)
echo "${USUARIO:=$(whoami)}"     # define USUARIO se estiver vazia
echo "${1:?uso: $0 arquivo}"     # aborta se faltar o argumento 1

# Remoção de prefixo/sufixo — caminhos e extensões
arq="/home/ana/relatorio.final.tar.gz"
echo "${arq##*/}"     # relatorio.final.tar.gz   (equivale a basename)
echo "${arq%/*}"      # /home/ana                (equivale a dirname)
echo "${arq%.*}"      # /home/ana/relatorio.final.tar   (remove a última extensão)
echo "${arq%%.*}"     # /home/ana/relatorio      (remove da PRIMEIRA ponto em diante)
echo "${arq##*.}"     # gz                       (extensão)

# Tamanho
s="Linux"
echo "${#s}"          # 5

# Substring e substituição (Bash)
echo "${s:0:3}"       # Lin
echo "${s: -2}"       # ux   (espaço antes do - para não confundir com :-)
frase="um dois dois tres"
echo "${frase/dois/2}"     # um 2 dois tres
echo "${frase//dois/2}"    # um 2 2 tres
echo "${frase/#um/UM}"     # ancora no início
echo "${frase/%tres/TRÊS}" # ancora no fim

# Maiúsculas/minúsculas (Bash 4+)
echo "${s^^}"         # LINUX
echo "${s,,}"         # linux

# Indireta
alvo=s
echo "${!alvo}"       # Linux
```

> [!example] Renomear extensões
> ```bash
> for f in *.jpeg; do
>   [ -e "$f" ] || continue          # protege quando não há correspondência
>   mv -n -- "$f" "${f%.jpeg}.jpg"
> done
> ```

> [!warning] Proteção contra `rm -rf` perigoso
> ```bash
> rm -rf -- "${DIR:?DIR não definido}"/*
> ```
> Se `DIR` for vazia ou indefinida, o script aborta em vez de apagar `/*`.

## Armadilhas comuns
- **`:-` × `-`:** com `:`, variável **vazia** também aciona o padrão; sem `:`, apenas variável indefinida.
- **`${v: -2}`** precisa do espaço; `${v:-2}` é "valor padrão 2".
- **Padrões são globs, não regex:** `${v%.*}` remove da última `.` em diante.
- **Substituição `${v/padrão/subst}` e `^^` não existem no Dash/POSIX `sh`.**
- **Zsh:** muitas formas existem com sintaxe própria (`${(U)v}`, `${v:u}`); `${!v}` é diferente.
- **`${v:=x}` não funciona em parâmetros posicionais:** use `v=${1:-x}`.

## Exercícios

1. Extraia o nome do arquivo e o diretório de `/var/log/syslog` sem usar `basename` ou `dirname`.
2. Como obter a extensão de `foto.final.png`?
3. Escreva uma atribuição que use `/tmp` caso `TMPDIR` esteja vazia.
4. O que imprime `x=abc; echo "${x^^}-${#x}"`?

> [!tip]- Gabarito
> 1. `p=/var/log/syslog; echo "${p##*/}" "${p%/*}"` → `syslog /var/log`.
> 2. `f=foto.final.png; echo "${f##*.}"` → `png`.
> 3. `dir=${TMPDIR:-/tmp}`.
> 4. `ABC-3`.

## Veja também
- [[Variáveis - Linux Shell Bash]]
- [[Aspas e quoting]]
- [[Aritmética, substituição de comandos e chaves]]
- [[Arrays - Linux Shell Bash]]
- [[MOC 04 - Bash Fundamentos]]
