---
titulo: "Obtendo ajuda: man, help, info, type e which"
aliases: []
tags:
  - "linuxshellbash"
  - "terminal"
tipo: "conceito"
nivel: "iniciante"
relacionados:
  - "[[PATH e execução de comandos]]"
  - "[[Tipos de shell]]"
  - "[[MOC 02 - Terminal e Shell]]"
  - "[[Aliases - Linux Shell Bash]]"
---

# Obtendo ajuda: man, help, info, type e which

## Objetivo
Encontrar documentação e descobrir **o que** é um comando (builtin, alias, função ou programa) e **onde** ele está.

## Conceito
Antes de pesquisar na internet, o próprio sistema documenta seus comandos:

- **`man`:** páginas de manual organizadas em **seções**.
- **`help`:** ajuda dos comandos internos (*builtins*) do Bash.
- **`info`:** documentação em hipertexto do GNU (mais detalhada em algumas ferramentas).
- **`--help`:** resumo embutido na maioria dos programas.
- **`type`, `command -v`, `which`:** descobrem o que o shell executaria.

### Seções do manual
| Seção | Conteúdo |
|---|---|
| 1 | Comandos de usuário |
| 2 | Chamadas de sistema |
| 3 | Funções de biblioteca C |
| 5 | Formatos de arquivo (ex.: `passwd`) |
| 7 | Visões gerais e convenções |
| 8 | Administração do sistema |

## Sintaxe / Exemplos comentados

```bash
man ls                    # manual do comando ls
man 5 passwd              # seção 5: formato do arquivo /etc/passwd (≠ comando passwd, seção 1)
man -k "copy files"       # busca por palavra-chave (igual a apropriate); exige banco do man-db
whatis grep               # descrição de uma linha

# Dentro do man (usa o paginador less):
#   espaço/b avança/volta | /texto busca | n/N próxima/anterior ocorrência | q sai

ls --help | head          # ajuda resumida do programa
help cd                   # ajuda do builtin cd
help                      # lista todos os builtins do Bash
info coreutils            # manual GNU (q para sair)

# O que é este comando?
type ls                   # ex.: ls is aliased to `ls --color=auto'
type cd                   # cd is a shell builtin
type -a echo              # TODAS as ocorrências (builtin e /bin/echo)
command -v grep           # caminho/forma que seria usado (POSIX, confiável)
which grep                # caminho do executável (programa externo, não POSIX)
```

> [!tip] Em scripts, use `command -v`
> `which` não é especificado pelo POSIX e se comporta de forma diferente entre sistemas (às vezes nem existe, ou não enxerga aliases e builtins). Para testar se um comando existe:
> ```bash
> if command -v git >/dev/null 2>&1; then
>   echo "git disponível"
> fi
> ```

> [!example] Builtin × programa
> `echo` existe como builtin do Bash **e** como `/bin/echo`. Opções e comportamento podem diferir; `type -a echo` mostra ambos.

## Armadilhas comuns
- **Ler `man ls` esperando a ajuda de `cd`:** `cd` é builtin; use `help cd`.
- **`man passwd` mostra o comando; o arquivo está em `man 5 passwd`.**
- **`which` não reconhece builtins/aliases** e pode dar resultado diferente de `type`.
- **`man -k` vazio:** o banco precisa ser criado (`sudo mandb`), e algumas instalações mínimas não trazem o pacote de manuais.
- **Em Zsh,** `help` não é um builtin equivalente; use `run-help` ou `man zshbuiltins`.

## Exercícios

1. Descubra se `cd`, `ls` e `grep` são builtins, aliases ou programas.
2. Onde fica a documentação do formato de `/etc/fstab`?
3. Como verificar, em um script, se `curl` está instalado?

> [!tip]- Gabarito
> 1. `type cd ls grep`.
> 2. `man 5 fstab`.
> 3. `command -v curl >/dev/null 2>&1 && echo ok`.

## Veja também
- [[PATH e execução de comandos]]
- [[Tipos de shell]]
- [[Aliases - Linux Shell Bash]]
- [[MOC 02 - Terminal e Shell]]
