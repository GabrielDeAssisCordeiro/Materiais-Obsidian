---
titulo: "Terminal vs shell vs console"
aliases: []
tags:
  - "linuxshellbash"
  - "terminal"
tipo: "conceito"
nivel: "iniciante"
relacionados:
  - "[[Tipos de shell]]"
  - "[[Navegação e manipulação de arquivos]]"
  - "[[MOC 02 - Terminal e Shell]]"
  - "[[Variáveis de ambiente]]"
  - "[[Controle de jobs]]"
---

# Terminal vs shell vs console

## Objetivo
Distinguir terminal, shell e console, e identificar qual deles você está usando em cada momento.

## Conceito
Três conceitos que costumam ser confundidos:

| Termo | O que é | Exemplos |
|---|---|---|
| **Terminal** | Interface de entrada e saída de texto. Hoje é, em geral, um programa (emulador de terminal) | GNOME Terminal, Konsole, kitty, Alacritty, Windows Terminal |
| **Shell** | Programa que lê comandos, interpreta-os e executa outros programas | Bash, Zsh, Dash, Fish |
| **Console** | O terminal "principal" do sistema, ligado diretamente à máquina (teclado e tela); no Linux, os consoles virtuais `tty1`…`tty6` | `Ctrl+Alt+F3` em muitas distros |

```text
 Você ──teclado/tela──▶ Terminal (emulador) ──pseudoterminal──▶ Shell ──▶ Programas
```

- O terminal **não interpreta comandos**: ele só desenha texto e envia as teclas.
- O shell **não desenha janelas**: ele conversa com o terminal por meio de um **TTY** (dispositivo de terminal).
- Em emuladores gráficos, o TTY é um **pseudoterminal** (`/dev/pts/N`); nos consoles virtuais, é `/dev/ttyN`.
- Um shell funciona como um **REPL**: lê, avalia, imprime e repete.

> [!tip] Variável `TERM`
> `TERM` informa ao sistema quais sequências de controle o terminal entende (cores, movimento do cursor). Exemplos: `xterm-256color`, `linux`.

## Sintaxe / Exemplos comentados

```bash
tty                    # dispositivo de terminal atual (ex.: /dev/pts/0)
echo "$TERM"           # tipo de terminal
echo "$0"              # nome do shell atual (ex.: bash ou -bash em login shells)
ps -p $$ -o comm=      # nome do processo do shell atual
echo "$SHELL"          # shell de LOGIN do usuário (pode diferir do shell em uso!)

# Quem é o processo pai do shell? Normalmente o emulador de terminal.
ps -o ppid= -p $$ | xargs -I{} ps -o comm= -p {}

# Atalhos de controle tratados pelo terminal/TTY
# Ctrl+C: interrompe | Ctrl+D: fim de entrada (EOF) | Ctrl+Z: pausa | Ctrl+S/Ctrl+Q: congela/descongela a saída
```

> [!example] Abrir um shell dentro de outro
> ```bash
> echo "$$"          # PID do shell atual
> bash               # inicia um novo Bash (subshell interativo)
> echo "$$"          # outro PID
> exit               # volta ao shell anterior
> ```

## Armadilhas comuns
- **Dizer "abri o shell" ao abrir o emulador:** você abriu o terminal, que por sua vez iniciou um shell.
- **Confiar em `$SHELL` para saber o shell em uso:** `$SHELL` é o shell de login configurado, não necessariamente o atual; use `ps -p $$ -o comm=`.
- **Tela "congelada" após `Ctrl+S`:** é o controle de fluxo; pressione `Ctrl+Q`.
- **Saída embaralhada após exibir um arquivo binário:** execute `reset` para restaurar o terminal.

## Exercícios

1. Descubra qual é o seu TTY e o valor de `TERM`.
2. Qual é a diferença entre `$SHELL` e `$0`?
3. Inicie um Bash dentro do seu shell e confirme que o PID mudou. Como voltar?

> [!tip]- Gabarito
> 1. `tty` e `echo "$TERM"`.
> 2. `$SHELL` é o shell de login do usuário; `$0` é o nome do shell/script em execução agora.
> 3. `echo $$` antes e depois de `bash`; volte com `exit` ou `Ctrl+D`.

## Veja também
- [[Tipos de shell]]
- [[Variáveis de ambiente]]
- [[Controle de jobs]]
- [[MOC 02 - Terminal e Shell]]
