---
titulo: "Globbing"
aliases: []
tags:
  - "linuxshellbash"
  - "terminal"
tipo: "conceito"
nivel: "iniciante"
relacionados:
  - "[[Navegação e manipulação de arquivos]]"
  - "[[Redirecionamento]]"
  - "[[MOC 02 - Terminal e Shell]]"
  - "[[MOC 03 - Processamento de Texto]]"
---

# Globbing

## Objetivo
Usar curingas para selecionar vários arquivos de uma vez e entender que quem expande os padrões é o **shell**, não o comando.

## Conceito
*Globbing* (ou expansão de nomes de arquivo) substitui um **padrão** pela lista de arquivos que o casam, **antes** de o comando ser executado. Por isso `ls *.txt` na verdade recebe `ls a.txt b.txt c.txt`.

| Padrão | Significado |
|---|---|
| `*` | Zero ou mais caracteres (exceto `/`) |
| `?` | Exatamente um caractere |
| `[abc]` | Um caractere do conjunto |
| `[a-z]` | Um caractere do intervalo |
| `[!abc]` ou `[^abc]` | Um caractere fora do conjunto (`[!...]` é o POSIX; `[^...]` é aceito pelo Bash) |
| `[[:digit:]]` | Classe POSIX (`alpha`, `upper`, `lower`, `alnum`, `space`…) |

Regras importantes:
- Arquivos ocultos (que começam com `.`) **não** são casados por `*`.
- Globbing **não é regex**: `*` aqui significa "qualquer sequência", não "repetição do anterior".
- **Expansão de chaves** (`{a,b}`) é diferente: gera texto, não consulta o disco.

### Opções do Bash (`shopt`)
| Opção | Efeito |
|---|---|
| `nullglob` | Padrão sem correspondência vira **lista vazia** (em vez de ficar literal) |
| `failglob` | Padrão sem correspondência é **erro** |
| `dotglob` | `*` também casa arquivos ocultos |
| `globstar` | `**` casa recursivamente subdiretórios |
| `extglob` | Padrões estendidos: `?(p)`, `*(p)`, `+(p)`, `@(p)`, `!(p)` |
| `nocaseglob` | Ignora maiúsculas/minúsculas |

> [!tip] Zsh
> No Zsh, `**` e padrões estendidos funcionam por padrão, e um padrão sem correspondência gera erro (`no matches found`), diferentemente do Bash.

## Sintaxe / Exemplos comentados

```bash
mkdir -p /tmp/lab-linux/glob && cd /tmp/lab-linux/glob || exit 1
touch a.txt b.txt c.log foto1.png foto2.png foto10.png .oculto README
echo *.txt             # a.txt b.txt
echo ?.txt             # um caractere antes de .txt
echo foto?.png         # foto1.png foto2.png (não casa foto10.png)
echo foto*.png         # as três fotos
echo [ab].txt          # a.txt b.txt
echo [!a]*.txt         # arquivos .txt que não começam com a
echo [[:upper:]]*      # nomes iniciados por maiúscula: README
echo *                 # não inclui .oculto
echo .*                # ocultos (inclui . e ..)

# Expansão de chaves (não é globbing, mas combina bem)
echo arquivo{1,2,3}.txt
echo img{01..03}.png

# Opções do Bash
shopt -s nullglob
echo *.xyz             # lista vazia (sem nullglob, imprimiria o literal *.xyz)
shopt -s globstar
ls **/*.txt            # .txt em qualquer nível
shopt -s extglob
echo !(*.txt)          # tudo, exceto .txt
```

> [!example] Laço seguro com globbing
> ```bash
> shopt -s nullglob
> for f in /tmp/lab-linux/glob/*.png; do
>   echo "Imagem: $f"
> done
> ```
> Sem `nullglob`, se nenhum `.png` existisse, o laço rodaria uma vez com o texto literal `*.png`.

## Armadilhas comuns
- **Esquecer aspas:** `grep *.txt arquivo` expande o `*.txt` antes do `grep`; use aspas quando o padrão deve ir ao programa (`find -name '*.txt'`).
- **"Argument list too long":** padrões que expandem demais estouram o limite do kernel; use `find ... -exec` ou `xargs`.
- **Nomes com espaços ou que começam com `-`:** mantenha o resultado **entre aspas** ao usá-lo (`"$f"`) e prefira `./*` ou `--`.
- **`ls *` sem arquivos casando** no Bash gera erro porque o literal `*` é repassado.
- **`*` não casa `/`:** não atravessa diretórios sem `globstar`.

## Exercícios

1. Liste todos os arquivos `.png` cujo nome tem exatamente um dígito após `foto`.
2. Liste os arquivos `.txt` que **não** começam com `a` (use apenas globbing).
3. Qual é a diferença entre `echo {1..3}` e `echo [1-3]`?
4. Por que `find . -name *.txt` pode falhar e como corrigir?

> [!tip]- Gabarito
> 1. `echo foto[0-9].png`.
> 2. `echo [!a]*.txt`.
> 3. `{1..3}` gera os textos `1 2 3` sempre; `[1-3]` só lista arquivos existentes chamados `1`, `2` ou `3` (ou deixa o literal).
> 4. O shell expande `*.txt` antes do `find`; corrija com `find . -name '*.txt'`.

## Veja também
- [[Navegação e manipulação de arquivos]]
- [[Redirecionamento]]
- [[MOC 03 - Processamento de Texto]]
- [[MOC 02 - Terminal e Shell]]
