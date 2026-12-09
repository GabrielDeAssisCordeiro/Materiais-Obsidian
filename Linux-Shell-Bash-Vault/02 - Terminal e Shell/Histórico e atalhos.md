---
titulo: "Histórico e atalhos"
aliases: []
tags:
  - "linuxshellbash"
  - "terminal"
tipo: "conceito"
nivel: "iniciante"
relacionados:
  - "[[Aliases - Linux Shell Bash]]"
  - "[[Arquivos de inicialização]]"
  - "[[MOC 02 - Terminal e Shell]]"
  - "[[Terminal vs shell vs console]]"
---

# Histórico e atalhos

## Objetivo
Trabalhar mais rápido reutilizando comandos do histórico e dominando os atalhos de edição de linha.

## Conceito
O Bash guarda os comandos digitados em memória e, ao sair da sessão, grava-os em `~/.bash_history`. A edição de linha é feita pela biblioteca **Readline** (no padrão Emacs).

Variáveis que controlam o histórico:

| Variável | Função |
|---|---|
| `HISTSIZE` | Número de comandos mantidos em memória |
| `HISTFILESIZE` | Número de linhas mantidas no arquivo |
| `HISTCONTROL` | `ignorespace`, `ignoredups`, `ignoreboth`, `erasedups` |
| `HISTTIMEFORMAT` | Formato de data/hora exibida (ex.: `"%F %T "`) |
| `HISTIGNORE` | Padrões de comandos que não entram no histórico |

## Sintaxe / Exemplos comentados

```bash
history                 # lista com números
history 10              # últimos 10
history | grep ssh      # procura no histórico

!!                      # repete o último comando
sudo !!                 # repete o último comando com sudo
!42                     # executa o comando de número 42
!ssh                    # último comando que começa com "ssh"
!$                      # último argumento do comando anterior
!*                      # todos os argumentos do comando anterior
^erro^certo             # repete o último comando trocando "erro" por "certo"
!!:p                    # apenas IMPRIME o comando (não executa), útil para conferir

history -d 42           # apaga a entrada 42 (ex.: se digitou uma senha por engano)
history -c              # limpa o histórico em memória
history -a              # grava agora as novas entradas no arquivo
```

### Configuração sugerida para `~/.bashrc`
```bash
HISTSIZE=10000
HISTFILESIZE=20000
HISTCONTROL=ignoreboth:erasedups   # ignora duplicatas e comandos que começam com espaço
HISTTIMEFORMAT="%F %T "
shopt -s histappend                # anexa ao arquivo em vez de sobrescrever ao sair
```

> [!tip] Comando secreto
> Com `HISTCONTROL=ignorespace` (ou `ignoreboth`), um comando digitado **com espaço inicial** não é gravado no histórico. Útil para evitar registrar senhas passadas por engano, mas nunca use isso como medida de segurança: prefira não digitar segredos na linha de comando.

### Atalhos de edição (Readline, modo Emacs)
| Atalho | Ação |
|---|---|
| `Ctrl+A` / `Ctrl+E` | Início / fim da linha |
| `Alt+B` / `Alt+F` | Palavra anterior / seguinte |
| `Ctrl+U` | Apaga do cursor até o início |
| `Ctrl+K` | Apaga do cursor até o fim |
| `Ctrl+W` | Apaga a palavra anterior |
| `Alt+D` | Apaga a palavra seguinte |
| `Ctrl+Y` | Cola o que foi apagado |
| `Ctrl+L` | Limpa a tela |
| `Ctrl+R` | Busca reversa no histórico (repita para a próxima ocorrência) |
| `Ctrl+G` | Cancela a busca |
| `Alt+.` | Insere o último argumento do comando anterior (repita para voltar mais) |
| `↑` / `↓`, `Ctrl+P` / `Ctrl+N` | Navega no histórico |
| `Tab`, `Tab Tab` | Completa / lista possibilidades |
| `Ctrl+C` | Interrompe o comando |
| `Ctrl+D` | Fim de entrada; encerra o shell com a linha vazia |

> [!example] Fluxo prático
> 1. `Ctrl+R`, digite `tar` e veja o último comando com `tar`.
> 2. `Enter` executa ou `→` leva o comando à linha para editar.
> 3. `Ctrl+A`, `Alt+F` e `Ctrl+K` ajustam partes do comando rapidamente.

## Armadilhas comuns
- **Expansão com `!` em scripts:** a expansão de histórico é desativada em scripts, mas em shell interativo `!` em aspas duplas pode surpreender (`echo "Oi!"` pode falhar). Use aspas simples ou `set +H`.
- **Histórico perdido com várias abas:** sem `histappend`, a última aba a fechar sobrescreve as outras.
- **Segredos no histórico:** senhas e *tokens* digitados em comandos ficam em `~/.bash_history`.
- **Zsh:** usa `~/.zsh_history`, `HISTSIZE`/`SAVEHIST` e `setopt` (`INC_APPEND_HISTORY`, `HIST_IGNORE_DUPS`); os atalhos padrão do Zsh podem diferir em alguns casos (verifique com `bindkey`).

## Exercícios

1. Repita o último comando com `sudo` na frente sem redigitá-lo.
2. Como pesquisar no histórico por um comando que contenha `rsync`?
3. Qual é o atalho para apagar a palavra anterior ao cursor?
4. Como impedir que um comando específico seja gravado no histórico?

> [!tip]- Gabarito
> 1. `sudo !!`.
> 2. `Ctrl+R` e digitar `rsync`, ou `history | grep rsync`.
> 3. `Ctrl+W`.
> 4. Com `HISTCONTROL=ignorespace`, comece o comando com um espaço (ou use `history -d` depois).

## Veja também
- [[Aliases - Linux Shell Bash]]
- [[Arquivos de inicialização]]
- [[Terminal vs shell vs console]]
- [[MOC 02 - Terminal e Shell]]
