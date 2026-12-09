---
titulo: "Arquivos de inicialização"
aliases: []
tags:
  - "linuxshellbash"
  - "terminal"
tipo: "conceito"
nivel: "intermediario"
relacionados:
  - "[[Variáveis de ambiente]]"
  - "[[Aliases - Linux Shell Bash]]"
  - "[[MOC 02 - Terminal e Shell]]"
  - "[[Tipos de shell]]"
---

# Arquivos de inicialização

## Objetivo
Saber qual arquivo editar para tornar variáveis, aliases e funções permanentes, e entender a diferença entre shells de **login** e **interativos**.

## Conceito
Ao iniciar, o shell lê arquivos diferentes conforme o tipo de sessão:

- **Login shell:** iniciado ao fazer login (console, SSH, `bash -l`, `su -`, `sudo -i`).
- **Shell interativo não-login:** nova janela de terminal gráfica, `bash` digitado em um shell já aberto.
- **Shell não interativo:** execução de scripts.

### Bash
| Situação | Arquivos lidos |
|---|---|
| Login | `/etc/profile`, depois o **primeiro que existir** entre `~/.bash_profile`, `~/.bash_login`, `~/.profile` |
| Interativo não-login | `~/.bashrc` (e `/etc/bash.bashrc` em Debian/Ubuntu) |
| Não interativo | Nenhum, exceto o arquivo apontado por `$BASH_ENV` |
| Ao sair (login) | `~/.bash_logout` |

> [!tip] Padrão recomendado
> Coloque **variáveis de ambiente e `PATH`** em `~/.profile` (ou `~/.bash_profile`) e **aliases, funções e prompt** em `~/.bashrc`. Para garantir que login shells também carreguem o `.bashrc`, o `~/.bash_profile`/`~/.profile` costuma conter:
> ```bash
> if [ -n "$BASH_VERSION" ] && [ -f "$HOME/.bashrc" ]; then
>   . "$HOME/.bashrc"
> fi
> ```
> Debian/Ubuntu já trazem esse trecho em `~/.profile`.

### Outros shells
| Shell | Arquivos principais |
|---|---|
| POSIX `sh`/Dash | login: `/etc/profile` e `~/.profile`; interativo: arquivo definido em `$ENV` |
| Zsh | `~/.zshenv` (sempre), `~/.zprofile` (login), `~/.zshrc` (interativo), `~/.zlogin` (login, depois do `.zshrc`) |

> [!warning] Sessões gráficas
> Muitos ambientes gráficos não leem `~/.bash_profile`/`~/.profile` da forma esperada. Variáveis para toda a sessão gráfica podem exigir configuração própria (por exemplo, `~/.config/environment.d/` no systemd ou os arquivos do ambiente).

## Sintaxe / Exemplos comentados

```bash
# Descobrir se o shell atual é de login (Bash)
shopt -q login_shell && echo "login" || echo "não-login"

# Descobrir se é interativo
case $- in *i*) echo "interativo";; *) echo "não interativo";; esac

# Ver os arquivos existentes no seu home
ls -la ~ | grep -E '\.(bash|profile|zsh)'

# Fazer backup antes de editar
cp ~/.bashrc ~/.bashrc.bak

# Acrescentar uma configuração
cat >> ~/.bashrc <<'EOF'

# --- Estudo de Bash ---
export EDITOR=nano
alias ll='ls -lh'
EOF

# Recarregar sem abrir outro terminal
source ~/.bashrc      # ou: . ~/.bashrc
```

> [!example] Teste isolado sem tocar no seu `.bashrc`
> ```bash
> mkdir -p /tmp/lab-linux/home-teste
> printf 'alias oi="echo olá"\n' > /tmp/lab-linux/home-teste/.bashrc
> bash --rcfile /tmp/lab-linux/home-teste/.bashrc -i -c 'oi'
> ```
> Use `--rcfile` para experimentar sem arriscar o seu ambiente.

## Armadilhas comuns
- **Colocar saída de texto (`echo`) em arquivos lidos por shells não interativos:** quebra `scp`, `rsync` e `sftp`. Proteja com `case $- in *i*) ... esac`.
- **`~/.bash_profile` existente "esconde" o `~/.profile`:** o Bash lê só o primeiro que encontra.
- **Alterações que não surtem efeito:** é preciso recarregar (`source`) ou abrir um novo terminal.
- **Erro de sintaxe no `.bashrc`:** pode afetar todas as sessões; mantenha um backup e teste com `bash -n ~/.bashrc`.
- **No macOS,** o Terminal inicia shells de **login** por padrão; o Zsh usa `~/.zprofile` e `~/.zshrc`.

## Exercícios

1. Em qual arquivo você colocaria um alias? E um `export PATH=...`?
2. Como recarregar o `.bashrc` sem fechar o terminal?
3. Como verificar a sintaxe do `.bashrc` sem executá-lo?
4. Por que um `echo` no `.bashrc` pode quebrar o `scp`?

> [!tip]- Gabarito
> 1. Alias em `~/.bashrc`; `PATH` em `~/.profile` (ou `~/.bash_profile`).
> 2. `source ~/.bashrc`.
> 3. `bash -n ~/.bashrc`.
> 4. A saída extra é interpretada como parte do protocolo de transferência em sessões não interativas.

## Veja também
- [[Variáveis de ambiente]]
- [[Aliases - Linux Shell Bash]]
- [[Tipos de shell]]
- [[MOC 02 - Terminal e Shell]]
