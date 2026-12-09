---
titulo: "PATH e execução de comandos"
aliases: []
tags:
  - "linuxshellbash"
  - "terminal"
  - "scripting"
tipo: "conceito"
nivel: "iniciante"
relacionados:
  - "[[Variáveis de ambiente]]"
  - "[[Obtendo ajuda man help info type e which]]"
  - "[[MOC 02 - Terminal e Shell]]"
  - "[[Arquivos de inicialização]]"
  - "[[Permissões de arquivos - Linux Shell Bash]]"
---

# PATH e execução de comandos

## Objetivo
Entender como o shell encontra o programa a executar e como adicionar diretórios ao `PATH` com segurança.

## Conceito
Quando você digita um comando, o shell o resolve nesta ordem:

1. **Alias**
2. **Função** do shell
3. **Builtin** (comando interno)
4. **Programa externo**, procurado nos diretórios de `PATH` (da esquerda para a direita)

Se o nome contém `/` (por exemplo, `./script.sh` ou `/usr/bin/ls`), o `PATH` **não** é consultado.

`PATH` é uma lista de diretórios separados por `:`:

```text
/usr/local/bin:/usr/bin:/bin:/home/ana/.local/bin
```

O Bash guarda em cache (hash) os locais já encontrados, para não procurar toda vez.

## Sintaxe / Exemplos comentados

```bash
echo "$PATH"
echo "$PATH" | tr ':' '\n'        # um diretório por linha

type -a ls                         # todas as formas de ls conhecidas
command -v python3                 # onde está
hash                               # cache de caminhos do Bash
hash -r                            # limpa o cache (útil após instalar/mover programas)

# Adicionar um diretório pessoal ao FINAL (menor prioridade)
export PATH="$PATH:$HOME/bin"
# ... ou ao INÍCIO (maior prioridade: seus scripts "ganham")
export PATH="$HOME/bin:$PATH"

# Experimento: criar e usar um comando próprio
mkdir -p /tmp/lab-linux/bin
printf '#!/bin/bash\necho "Olá do meu comando!"\n' > /tmp/lab-linux/bin/ola
chmod +x /tmp/lab-linux/bin/ola
ola                                # não encontrado: o diretório não está no PATH
PATH="/tmp/lab-linux/bin:$PATH" ola    # funciona (só para este comando)
export PATH="/tmp/lab-linux/bin:$PATH"
ola                                # funciona na sessão
```

> [!example] Executando sem o PATH
> ```bash
> ./ola.sh                 # relativo ao diretório atual
> /tmp/lab-linux/bin/ola   # caminho absoluto
> bash ola.sh              # não precisa do bit de execução
> ```

> [!warning] Nunca coloque `.` (diretório atual) ou um diretório gravável por outros no `PATH`
> Um arquivo malicioso chamado `ls` no diretório atual seria executado no lugar do `ls` real. Se um diretório vazio aparecer no `PATH` (ex.: `PATH=:/usr/bin` ou um `::`), ele equivale a `.`.

### Evitando duplicatas
```bash
# Adiciona somente se ainda não estiver presente
case ":$PATH:" in
  *":$HOME/bin:"*) ;;                       # já existe
  *) export PATH="$HOME/bin:$PATH" ;;
esac
```

## Armadilhas comuns
- **Sobrescrever o PATH** (`PATH=/novo`) em vez de acrescentar: comandos básicos deixam de ser encontrados. Se acontecer, use caminhos absolutos (`/bin/ls`) ou reinicie o shell.
- **Comando "não encontrado" logo após instalar:** limpe o cache com `hash -r`.
- **`sudo` usa outro `PATH`** (`secure_path`), então comandos do seu diretório podem não ser achados. Veja [[sudo e privilégios]].
- **Scripts em cron/systemd** têm `PATH` mínimo; use caminhos absolutos ou defina `PATH` no script.
- **Falta de `x` ou de shebang:** "Permission denied" ou "command not found" apesar do arquivo existir.

## Exercícios

1. Mostre cada diretório do seu `PATH` em uma linha.
2. Crie um script `meuip` em `/tmp/lab-linux/bin` e torne-o executável de qualquer diretório na sessão atual.
3. Por que `.` no `PATH` é perigoso?
4. O que faz `hash -r`?

> [!tip]- Gabarito
> 1. `echo "$PATH" | tr ':' '\n'`.
> 2. Crie o arquivo com shebang, `chmod +x` e `export PATH="/tmp/lab-linux/bin:$PATH"`.
> 3. Pode executar acidentalmente um programa malicioso presente no diretório atual com o nome de um comando comum.
> 4. Limpa o cache de localização de comandos do Bash.

## Veja também
- [[Variáveis de ambiente]]
- [[Arquivos de inicialização]]
- [[Obtendo ajuda man help info type e which]]
- [[Permissões de arquivos - Linux Shell Bash]]
- [[MOC 02 - Terminal e Shell]]
