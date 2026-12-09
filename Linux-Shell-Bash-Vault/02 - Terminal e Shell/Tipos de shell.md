---
titulo: "Tipos de shell"
aliases: []
tags:
  - "linuxshellbash"
  - "terminal"
  - "boas-praticas"
tipo: "conceito"
nivel: "iniciante"
relacionados:
  - "[[Terminal vs shell vs console]]"
  - "[[Arquivos de inicialização]]"
  - "[[MOC 02 - Terminal e Shell]]"
  - "[[Distribuições Linux]]"
  - "[[MOC 04 - Bash Fundamentos]]"
---

# Tipos de shell

## Objetivo
Conhecer os principais shells (sh, Bash, Dash, Zsh), suas diferenças e como identificar e trocar de shell.

## Conceito
Todos os shells fornecem um interpretador de comandos, mas variam em recursos e compatibilidade.

| Shell | Descrição | Observações |
|---|---|---|
| **sh** | O shell Bourne original e, hoje, o **padrão POSIX** | `/bin/sh` costuma ser um link para outro shell |
| **Bash** | *Bourne Again SHell* (GNU) | Padrão na maioria das distribuições; superconjunto do POSIX |
| **Dash** | *Debian Almquist Shell* | Mínimo e rápido; é o `/bin/sh` no Debian/Ubuntu; só recursos POSIX |
| **Zsh** | *Z shell* | Padrão no macOS; globbing e *completion* avançados, muita personalização |
| **Fish** | Shell amigável | **Não** é compatível com POSIX (sintaxe própria) |
| **ksh** | Korn shell | Base de muitos recursos adotados pelo Bash e pelo Zsh |

### Diferenças práticas

| Recurso | POSIX `sh` / Dash | Bash | Zsh |
|---|---|---|---|
| `[[ ... ]]` | Não | Sim | Sim |
| Arrays | Não | Indexados e associativos | Indexados e associativos (índices começam em **1** por padrão) |
| `{1..5}` | Não | Sim | Sim |
| `<<<` (here-string) | Não | Sim | Sim |
| `echo -e` | Comportamento não definido | Sim | Sim |
| Divisão de palavras em `$var` sem aspas | Sim | Sim | **Não** (por padrão) |
| Padrão sem correspondência (`*.xyz`) | Mantém o literal | Mantém o literal | Erro (`no matches found`) |

> [!warning] `#!/bin/sh` não é Bash
> Em Debian/Ubuntu, um script com `#!/bin/sh` roda no Dash. Usar `[[ ]]`, arrays ou `{1..5}` nele falha. Se precisar de recursos do Bash, use `#!/usr/bin/env bash` ou `#!/bin/bash`.

## Sintaxe / Exemplos comentados

```bash
cat /etc/shells                  # shells permitidos como shell de login
echo "$0"                        # shell atual
echo "$BASH_VERSION"             # preenchida apenas no Bash
echo "${ZSH_VERSION:-}"          # preenchida apenas no Zsh
ls -l /bin/sh                    # para onde aponta o sh no seu sistema

# Executa um comando em outro shell sem trocar de shell atual
dash -c 'echo "olá do dash"'     # se o dash estiver instalado
bash --posix -c 'echo "modo POSIX do Bash"'

# Testa recurso exclusivo do Bash em sh (falha em Dash)
sh -c 'x=(1 2 3); echo "${x[1]}"'   # erro em Dash; funciona se sh for Bash

# Troca o shell de login (vale no próximo login)
chsh -s /bin/zsh                 # requer o caminho listado em /etc/shells
```

> [!tip] Bash em modo POSIX
> Quando invocado como `sh`, o Bash entra em modo POSIX, desativando algumas extensões, mas ainda aceita muitas coisas que o Dash rejeita. Para checar a portabilidade, teste com Dash ou use o `shellcheck`.

## Armadilhas comuns
- **Escrever scripts no Bash e executá-los com `sh script.sh`:** `sh` pode ser Dash.
- **Achar que Zsh e Bash são idênticos:** arrays, divisão de palavras e globbing diferem.
- **Instalar Fish e esperar rodar scripts Bash:** a sintaxe é incompatível.
- **Trocar o shell de login para um shell quebrado ou ausente de `/etc/shells`:** pode impedir o login.

## Exercícios

1. Qual shell você está usando agora? Qual é o seu shell de login?
2. Para onde aponta `/bin/sh` no seu sistema?
3. Por que `[[ -n $x ]]` pode falhar em um script iniciado com `#!/bin/sh`?

> [!tip]- Gabarito
> 1. `ps -p $$ -o comm=` (atual) e `echo "$SHELL"` (login).
> 2. `ls -l /bin/sh` ou `readlink -f /bin/sh`.
> 3. Em sistemas onde `sh` é o Dash, `[[ ]]` não é suportado (não é POSIX).

## Veja também
- [[Terminal vs shell vs console]]
- [[Arquivos de inicialização]]
- [[Distribuições Linux]]
- [[MOC 04 - Bash Fundamentos]]
- [[MOC 02 - Terminal e Shell]]
