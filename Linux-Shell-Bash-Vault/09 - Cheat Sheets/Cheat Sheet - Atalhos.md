---
titulo: "Cheat Sheet - Atalhos"
aliases:
  - "Cheat Sheet Atalhos"
tags:
  - "linuxshellbash"
  - "cheat-sheet"
  - "terminal"
tipo: "cheatsheet"
nivel: "iniciante"
relacionados:
  - "[[Histórico e atalhos]]"
  - "[[MOC 09 - Cheat Sheets]]"
  - "[[Cheat Sheet - Bash]]"
  - "[[Controle de jobs]]"
---

# Cheat Sheet - Atalhos

## Objetivo
Reunir os atalhos de teclado essenciais do terminal (Readline), do histórico, de `less`, `nano`, `vim` e `tmux`.

## Conceito
Os atalhos do **Readline** (Bash) seguem o modo Emacs por padrão. `Alt` pode exigir `Esc` seguido da tecla em alguns terminais. Veja a explicação completa em [[Histórico e atalhos]] e [[Controle de jobs]].

## Sintaxe / Exemplos comentados

### Terminal e controle de processos
| Atalho | Ação |
|---|---|
| `Ctrl+C` | Interrompe o comando (SIGINT) |
| `Ctrl+Z` | Pausa o comando (SIGTSTP); depois `bg` ou `fg` |
| `Ctrl+D` | Fim de entrada; fecha o shell com a linha vazia |
| `Ctrl+\` | SIGQUIT (encerra com *core dump*) |
| `Ctrl+S` / `Ctrl+Q` | Congela / descongela a saída |
| `Ctrl+L` | Limpa a tela |
| `reset` | Restaura um terminal bagunçado (após `cat` de binário) |

### Edição de linha (Readline)
| Atalho | Ação |
|---|---|
| `Ctrl+A` / `Ctrl+E` | Início / fim da linha |
| `Alt+B` / `Alt+F` | Palavra anterior / seguinte |
| `Ctrl+B` / `Ctrl+F` | Caractere anterior / seguinte |
| `Ctrl+U` / `Ctrl+K` | Apaga até o início / até o fim |
| `Ctrl+W` / `Alt+D` | Apaga a palavra anterior / seguinte |
| `Ctrl+Y` | Cola o que foi apagado |
| `Ctrl+T` / `Alt+T` | Troca caracteres / palavras |
| `Ctrl+_` | Desfaz |
| `Tab` / `Tab Tab` | Completa / lista possibilidades |
| `Alt+.` | Último argumento do comando anterior (repetir para voltar) |
| `Ctrl+X Ctrl+E` | Edita a linha no `$EDITOR` |

### Histórico
| Atalho / comando | Ação |
|---|---|
| `↑` `↓` / `Ctrl+P` `Ctrl+N` | Navega pelo histórico |
| `Ctrl+R` / `Ctrl+G` | Busca reversa / cancela |
| `!!` | Repete o último comando |
| `sudo !!` | Repete com sudo |
| `!$` | Último argumento do comando anterior |
| `!n`, `!texto` | Comando número `n` / último que começa com `texto` |
| `^a^b` | Repete o último trocando `a` por `b` |
| `history -d N`, `history -c` | Apaga a entrada `N` / limpa o histórico |

### less (paginador)
| Tecla | Ação |
|---|---|
| `espaço` / `b` | Página adiante / atrás |
| `j` `k` / setas | Linha abaixo / acima |
| `g` / `G` | Início / fim |
| `/texto` `n` `N` | Busca adiante, próxima, anterior |
| `?texto` | Busca para trás |
| `F` | Acompanha (como `tail -f`); `Ctrl+C` volta |
| `q` | Sai |

### nano
| Atalho | Ação |
|---|---|
| `Ctrl+O` | Salva (WriteOut) |
| `Ctrl+X` | Sai |
| `Ctrl+W` | Procura |
| `Ctrl+K` / `Ctrl+U` | Corta a linha / cola |
| `Ctrl+G` | Ajuda |
| `Alt+U` | Desfaz |

### vim (modos: normal, inserção, comando)
| Tecla | Ação |
|---|---|
| `i` / `a` / `o` | Inserir antes / depois / em nova linha abaixo |
| `Esc` | Volta ao modo normal |
| `:w` `:q` `:wq` `:q!` | Salva / sai / salva e sai / sai sem salvar |
| `dd` `yy` `p` | Apaga linha / copia linha / cola |
| `u` / `Ctrl+R` | Desfaz / refaz |
| `/texto` `n` `N` | Busca |
| `gg` / `G` | Início / fim do arquivo |
| `:%s/a/b/g` | Substitui em todo o arquivo |
| `:set number` | Mostra números de linha |

### tmux (prefixo padrão `Ctrl+B`)
| Comando | Ação |
|---|---|
| `tmux new -s nome` | Nova sessão |
| `tmux ls` / `tmux attach -t nome` | Lista / reconecta |
| `Ctrl+B d` | Desanexa (a sessão continua rodando) |
| `Ctrl+B c` / `n` / `p` | Nova janela / próxima / anterior |
| `Ctrl+B %` / `"` | Divide o painel verticalmente / horizontalmente |
| `Ctrl+B setas` | Muda de painel |
| `Ctrl+B [` | Modo de rolagem (`q` sai) |

> [!tip] Sessões que sobrevivem à desconexão
> `tmux` (ou `screen`) mantém programas rodando depois que o SSH cai. Útil junto com [[SSH scp e rsync]].

## Armadilhas comuns
- **Tela "congelada":** provavelmente `Ctrl+S`; pressione `Ctrl+Q`.
- **Preso no vim:** `Esc` e `:q!`.
- **Atalhos no Zsh** podem diferir (`bindkey` lista os atuais).
- **`Alt` no macOS** exige configurar o Terminal para usar Option como Meta.

## Exercícios

1. Qual atalho apaga a palavra anterior ao cursor? E tudo até o início da linha?
2. Como sair do `vim` sem salvar?
3. Como deixar um processo rodando no `tmux` e voltar a ele depois?

> [!tip]- Gabarito
> 1. `Ctrl+W` e `Ctrl+U`.
> 2. `Esc` e depois `:q!`.
> 3. `tmux new -s trabalho`, depois `Ctrl+B d`; para voltar, `tmux attach -t trabalho`.

## Veja também
- [[Histórico e atalhos]]
- [[Controle de jobs]]
- [[Cheat Sheet - Bash]]
- [[MOC 09 - Cheat Sheets]]
