---
titulo: "Instalar Git no Linux"
aliases:
  - "Git Linux"
  - "Instalar Git Ubuntu"
tags:
  - "gitgithub"
  - "fundamentos"
tipo: "guia"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[Instalar Git no Windows]]"
  - "[[Instalar Git no macOS]]"
  - "[[Verificar a instalação]]"
  - "[[Terminal básico para Git]]"
---
# Instalar Git no Linux

O Git está nos repositórios oficiais de praticamente todas as distribuições.

## Comandos por distribuição
| Distribuição | Comando |
|---|---|
| Debian, Ubuntu, Linux Mint | `sudo apt update && sudo apt install git` |
| Fedora, RHEL, CentOS Stream, AlmaLinux | `sudo dnf install git` |
| Arch, Manjaro | `sudo pacman -S git` |
| openSUSE | `sudo zypper install git` |
| Alpine | `sudo apk add git` |

> [!example] Exemplo no Ubuntu
> ```bash
> $ sudo apt update
> $ sudo apt install git
> $ git --version
> git version 2.43.0
> ```

## Versão mais nova no Ubuntu/Debian
Os repositórios oficiais costumam trazer uma versão um pouco antiga, suficiente para este material. Se precisar de uma mais recente no Ubuntu, existe o PPA mantido pela equipe do Git:

```bash
$ sudo add-apt-repository ppa:git-core/ppa
$ sudo apt update
$ sudo apt install git
```

## Compilar a partir do código-fonte (opcional)
Para quem quer a versão mais recente ou aprender como funciona:

```bash
$ sudo apt install build-essential libssl-dev libcurl4-gnutls-dev libexpat1-dev gettext zlib1g-dev
$ git clone https://git.kernel.org/pub/scm/git/git.git
$ cd git
$ make prefix=/usr/local all
$ sudo make prefix=/usr/local install
```

## Erros comuns
> [!warning] `E: Unable to locate package git`
> **Causa:** lista de pacotes desatualizada.
> **Solução:** rode `sudo apt update` antes do `install`.

> [!warning] `Permission denied` ao instalar
> **Causa:** faltou `sudo`.
> **Solução:** repita o comando com `sudo`.

> [!tip] Conferir se já está instalado
> `which git` mostra o caminho do executável (ex.: `/usr/bin/git`). Se não retornar nada, o Git não está instalado.

Próximo: [[Verificar a instalação]]

---
⬅️ Voltar ao MOC: [[MOC 01 - Fundamentos]]
