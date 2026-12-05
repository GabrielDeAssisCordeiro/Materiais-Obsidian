---
titulo: "Instalar Git no macOS"
aliases:
  - "Git Mac"
  - "Git macOS"
tags:
  - "gitgithub"
  - "fundamentos"
tipo: "guia"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[Instalar Git no Windows]]"
  - "[[Instalar Git no Linux]]"
  - "[[Verificar a instalação]]"
  - "[[Terminal básico para Git]]"
---
# Instalar Git no macOS

## Opção 1: Command Line Tools da Apple
Ao rodar `git` pela primeira vez em um Mac sem as ferramentas de desenvolvimento, o sistema oferece instalá-las. Você também pode iniciar manualmente:

```bash
$ xcode-select --install
```
Uma janela de confirmação aparece; aceite e aguarde. Isso instala o Git que acompanha as ferramentas da Apple.

## Opção 2: Homebrew (versão mais atual)
Se você usa o gerenciador [Homebrew](https://brew.sh):

```bash
$ brew install git
```
Para atualizar depois:
```bash
$ brew upgrade git
```

## Opção 3: instalador gráfico
O site [git-scm.com/download/mac](https://git-scm.com/download/mac) aponta para instaladores de terceiros e para o Homebrew.

## Verificação
```bash
$ git --version
git version 2.39.5 (Apple Git-154)
```
Se aparecer "Apple Git", é a versão das ferramentas da Apple; se instalou via Homebrew, o número não terá esse sufixo. Veja [[Verificar a instalação]].

## Erros comuns
> [!warning] Dois Gits diferentes
> Instalar via Homebrew e manter o da Apple pode causar confusão sobre qual está em uso.
> **Como saber:** `which git`. Normalmente `/usr/bin/git` é o da Apple e `/opt/homebrew/bin/git` (Apple Silicon) ou `/usr/local/bin/git` (Intel) é o do Homebrew.
> **Solução:** ajuste o `PATH` para priorizar o que você prefere.

> [!tip] Arquivo `.DS_Store`
> O Finder cria arquivos `.DS_Store` que você não quer versionar. Você aprenderá a ignorá-los em [[MOC 03 - Fluxo Básico]] (`.gitignore`).

Próximo: [[Verificar a instalação]]

---
⬅️ Voltar ao MOC: [[MOC 01 - Fundamentos]]
