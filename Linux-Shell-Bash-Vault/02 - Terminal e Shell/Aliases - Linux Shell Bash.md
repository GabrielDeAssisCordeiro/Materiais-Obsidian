---
titulo: "Aliases - Linux Shell Bash"
aliases: []
tags:
  - "linuxshellbash"
  - "terminal"
  - "scripting"
tipo: "conceito"
nivel: "iniciante"
relacionados:
  - "[[Arquivos de inicialização]]"
  - "[[Obtendo ajuda man help info type e which]]"
  - "[[MOC 02 - Terminal e Shell]]"
  - "[[PATH e execução de comandos]]"
  - "[[Histórico e atalhos]]"
  - "[[MOC 04 - Bash Fundamentos]]"
---

# Aliases - Linux Shell Bash

## Objetivo
Criar atalhos com `alias`, saber onde são úteis e quando uma **função** é a escolha melhor.

## Conceito
Um **alias** substitui uma palavra por um texto antes da execução do comando. É uma substituição textual simples, válida **apenas em shells interativos** (por padrão).

- Ficam na memória da sessão; para persistir, grave-os em `~/.bashrc` ([[Arquivos de inicialização]]).
- Aliases **não aceitam argumentos** posicionais (`$1`): o que você digita depois é apenas anexado ao final.
- Quando precisar de argumentos ou lógica, use uma **função**.

## Sintaxe / Exemplos comentados

```bash
alias                         # lista todos os aliases
alias ll='ls -lh --color=auto'
alias la='ls -A'
alias ..='cd ..'
alias gs='git status'
alias grep='grep --color=auto'

type ll                       # confirma que ll é alias
unalias ll                    # remove
unalias -a                    # remove todos

# Ignorar o alias uma única vez
\ls                           # barra invertida
command ls                    # pula aliases e funções
'ls'                          # aspas também impedem a expansão do alias
```

### Quando usar função
```bash
# Alias não consegue usar o argumento no meio do comando
mkcd() {
  mkdir -p -- "$1" && cd -- "$1"
}

mkcd /tmp/lab-linux/novo
pwd
```

> [!example] Alias vs função
> - Alias: `alias ll='ls -lh'` → `ll /etc` vira `ls -lh /etc`.
> - Função: `mkcd pasta` precisa usar `pasta` duas vezes, algo que o alias não faz.

### Aliases em scripts
```bash
#!/bin/bash
shopt -s expand_aliases   # necessário no Bash para expandir aliases em scripts
alias ola='echo olá'
ola                       # só funciona se o alias estiver definido ANTES da linha ser lida
```
Em scripts, prefira funções; aliases não são recomendados fora do uso interativo.

> [!tip] Cuidado ao sobrescrever comandos
> Aliases como `alias rm='rm -i'` dão uma falsa sensação de segurança: em outra máquina ou em scripts, o `rm` volta ao comportamento normal. Acostume-se a conferir o que vai apagar.

## Armadilhas comuns
- **Aliases não funcionam em scripts** (por padrão) nem em `sudo ll` (o `sudo` não expande aliases; use `alias sudo='sudo '` com espaço final para expandir a palavra seguinte).
- **Usar `$1` em alias:** não funciona; use função.
- **Aspas:** use aspas simples para que variáveis e comandos sejam avaliados na **execução**, e não na definição.
- **Alias recursivo:** `alias ls='ls --color'` funciona porque o Bash não expande o mesmo alias duas vezes.
- **Zsh:** além dos aliases normais, suporta **aliases globais** (`alias -g`), recurso inexistente no Bash.

## Exercícios

1. Crie um alias `ll` que liste em formato longo com tamanhos legíveis.
2. Como executar o `ls` original ignorando um alias com esse nome?
3. Escreva uma função `mkcd` que crie um diretório e entre nele.
4. Por que um alias definido no terminal não funciona em um script?

> [!tip]- Gabarito
> 1. `alias ll='ls -lh'`.
> 2. `\ls` ou `command ls`.
> 3. `mkcd() { mkdir -p -- "$1" && cd -- "$1"; }`.
> 4. Aliases são expandidos apenas em shells interativos, a menos que `expand_aliases` esteja ativo.

## Veja também
- [[Arquivos de inicialização]]
- [[PATH e execução de comandos]]
- [[Histórico e atalhos]]
- [[MOC 04 - Bash Fundamentos]]
- [[MOC 02 - Terminal e Shell]]
