---
titulo: "Verificar a instalação"
aliases:
  - "git --version"
  - "Testar o Git"
tags:
  - "gitgithub"
  - "fundamentos"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[Instalar Git no Windows]]"
  - "[[Instalar Git no Linux]]"
  - "[[Instalar Git no macOS]]"
  - "[[MOC 02 - Configuração]]"
---
# Verificar a instalação

## Sintaxe
```bash
git --version
git help <comando>
git <comando> -h
```

## Opções principais
| Comando | O que faz |
|---|---|
| `git --version` | Mostra a versão instalada |
| `git help` | Lista os comandos mais comuns |
| `git help <comando>` | Abre o manual completo do comando (ex.: `git help commit`) |
| `git <comando> -h` | Resumo curto das opções, direto no terminal |
| `git help -a` | Lista todos os comandos disponíveis |
| `git help -g` | Lista os guias de conceitos (`gittutorial`, `giteveryday`...) |

## Exemplos reais
**1. Versão instalada**
```bash
$ git --version
git version 2.43.0
```

**2. Onde está o executável**
```bash
$ which git          # Linux, macOS, Git Bash
/usr/bin/git
```
```powershell
PS> Get-Command git   # PowerShell
```

**3. Ajuda rápida de um comando**
```bash
$ git commit -h
usage: git commit [-a | --interactive | --patch] [-s] [-v] [-u<mode>] [--amend]
                  [--dry-run] [(-c | -C | --fixup) <commit> | --squash <commit>]
                  [-F <file> | -m <msg>] [--reset-author] [--allow-empty]
...
```

**4. Guia de conceitos**
```bash
$ git help tutorial
```
Abre o tutorial oficial. No Windows, o manual abre no navegador; no Linux/macOS, em um paginador (`q` sai).

## Erros comuns
> [!warning] `git: command not found`
> O Git não está instalado ou não está no PATH. Volte à nota do seu sistema: [[Instalar Git no Windows]], [[Instalar Git no Linux]] ou [[Instalar Git no macOS]].

> [!warning] Manual preso na tela
> Ao abrir uma página de manual no terminal, você está em um paginador. Use **`q`** para sair e `/palavra` para buscar.

## Dicas
> [!tip] Ajuda offline
> `git help <comando>` funciona sem internet e sempre corresponde à **sua versão** do Git.

> [!tip] Próximo passo
> Antes do primeiro commit, configure nome e e-mail: [[MOC 02 - Configuração]].

---
⬅️ Voltar ao MOC: [[MOC 01 - Fundamentos]]
