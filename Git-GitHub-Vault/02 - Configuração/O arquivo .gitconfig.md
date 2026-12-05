---
titulo: "O arquivo .gitconfig"
aliases:
  - ".gitconfig"
  - "Arquivo de configuração"
tags:
  - "gitgithub"
  - "configuracao"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[git config]]"
  - "[[Níveis de configuração]]"
  - "[[Aliases do Git]]"
---
# O arquivo .gitconfig

É o arquivo de texto onde o nível **global** guarda a sua configuração. Você pode editá-lo à mão ou via `git config`.

## Onde fica
| Sistema | Caminho |
|---|---|
| Linux / macOS | `~/.gitconfig` (ou `~/.config/git/config`) |
| Windows | `C:\Users\<usuario>\.gitconfig` |

Abrir direto no editor:
```bash
$ git config --global --edit
```

## Formato
Estilo INI: seções entre colchetes, chaves e valores abaixo.

```ini
[user]
	name = Ana Souza
	email = ana@exemplo.com

[core]
	editor = code --wait
	autocrlf = input

[init]
	defaultBranch = main

[pull]
	ff = only

[push]
	autoSetupRemote = true

[fetch]
	prune = true

[alias]
	st = status -sb
	lg = log --oneline --graph --decorate --all

[includeIf "gitdir:~/trabalho/"]
	path = ~/.gitconfig-trabalho
```

## Regras de sintaxe
- Seções: `[nome]` ou `[nome "subseção"]` (ex.: `[remote "origin"]`).
- Comentários começam com `#` ou `;`.
- Valores com espaços podem (ou devem) ir entre aspas.
- A indentação com tabulação é só estética.

## Equivalência
O comando
```bash
git config --global core.editor "code --wait"
```
produz, no arquivo:
```ini
[core]
	editor = code --wait
```

## `.git/config` (nível local)
Cada repositório tem o seu, com informações como os remotos e as branches rastreadas:

```ini
[core]
	repositoryformatversion = 0
	filemode = true
	bare = false
[remote "origin"]
	url = git@github.com:anasouza/meu-projeto.git
	fetch = +refs/heads/*:refs/remotes/origin/*
[branch "main"]
	remote = origin
	merge = refs/heads/main
```

> [!tip] Versione os seus dotfiles
> Muita gente guarda `~/.gitconfig` em um repositório de "dotfiles" para reproduzir o ambiente em outra máquina. Cuidado para não incluir dados sensíveis.

> [!warning] Edição manual com erro
> Um erro de sintaxe no arquivo faz o Git exibir `fatal: bad config line N in file ...`. Corrija a linha indicada.

Próximo: [[Line endings e .gitattributes]]

---
⬅️ Voltar ao MOC: [[MOC 02 - Configuração]]
