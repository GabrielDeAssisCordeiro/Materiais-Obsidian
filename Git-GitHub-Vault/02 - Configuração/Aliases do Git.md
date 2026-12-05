---
titulo: "Aliases do Git"
aliases:
  - "git alias"
  - "Atalhos do Git"
tags:
  - "gitgithub"
  - "configuracao"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[git config]]"
  - "[[O arquivo .gitconfig]]"
  - "[[Branch padrão e opções iniciais]]"
---
# Aliases do Git

> [!info] Para que servem
> Aliases são **atalhos** para comandos longos ou combinações que você usa muito.

## Sintaxe
```bash
git config --global alias.<atalho> "<comando git sem a palavra git>"
git config --global alias.<atalho> "!<comando de shell>"
```
O prefixo `!` executa um comando de shell qualquer em vez de um subcomando do Git.

## Exemplos reais
**1. Atalhos curtos**
```bash
$ git config --global alias.st "status -sb"
$ git config --global alias.sw "switch"
$ git config --global alias.ci "commit"
$ git config --global alias.br "branch"
```
```bash
$ git st
## main...origin/main
 M README.md
```

**2. Log em grafo bonito**
```bash
$ git config --global alias.lg "log --oneline --graph --decorate --all"
$ git lg
* 7d1e4b2 (HEAD -> main, origin/main) Adiciona tela de login
* 3f2a9c1 Adiciona README
```

**3. Desfazer o staging**
```bash
$ git config --global alias.unstage "restore --staged"
$ git unstage app.py
```

**4. Ver o último commit**
```bash
$ git config --global alias.last "log -1 HEAD --stat"
```

**5. Alias com shell (`!`)**
```bash
$ git config --global alias.hoje '!git log --since=midnight --author="$(git config user.name)" --oneline'
$ git hoje
7d1e4b2 Adiciona tela de login
```

**6. Listar seus aliases**
```bash
$ git config --get-regexp ^alias\.
alias.st status -sb
alias.sw switch
alias.lg log --oneline --graph --decorate --all
```

## Como ficam no arquivo
```ini
[alias]
	st = status -sb
	sw = switch
	lg = log --oneline --graph --decorate --all
	unstage = restore --staged
```
Veja [[O arquivo .gitconfig]].

## Erros comuns
> [!warning] `git: 'xx' is not a git command`
> O alias não existe (erro de digitação) ou está em outro nível/arquivo. Confira com `git config --get-regexp ^alias`.

> [!warning] Aspas e `$` no shell
> Aliases com `!` e variáveis (`$1`, `$(...)`) precisam de aspas simples ao gravar pelo terminal, para o seu shell não expandir antes de o Git receber.

> [!warning] Alias não substitui comandos nativos
> Se você criar `alias.status`, o Git **ignora** e usa o comando original. Escolha nomes que não conflitem.

## Dicas
> [!tip] Comece pequeno
> Crie aliases apenas para o que você digita todo dia. Aliases demais viram uma segunda linguagem que ninguém da equipe entende.

> [!tip] Remover um alias
> `git config --global --unset alias.st`

Próximo: [[O arquivo .gitconfig]]

---
⬅️ Voltar ao MOC: [[MOC 02 - Configuração]]
