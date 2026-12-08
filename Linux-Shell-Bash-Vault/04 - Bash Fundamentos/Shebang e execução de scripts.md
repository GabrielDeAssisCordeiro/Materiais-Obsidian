---
titulo: "Shebang e execução de scripts"
aliases: []
tags:
  - "linuxshellbash"
  - "scripting"
tipo: "conceito"
nivel: "iniciante"
relacionados:
  - "[[Variáveis - Linux Shell Bash]]"
  - "[[Códigos de saída]]"
  - "[[MOC 04 - Bash Fundamentos]]"
---

# Shebang e execução de scripts

## Objetivo
Criar o primeiro script, entender o papel do *shebang* e conhecer as formas de executá-lo.

## Conceito
Um **script** é um arquivo de texto com comandos que o shell executa em sequência. A primeira linha pode ser o **shebang** (`#!`), que informa ao kernel qual interpretador deve rodar o arquivo.

```text
#!/bin/bash              ← interpretador com caminho fixo
#!/usr/bin/env bash      ← procura "bash" no PATH (mais portátil entre sistemas)
#!/bin/sh                ← shell POSIX (pode ser Dash!)
```

- O shebang deve estar **na primeira linha**, sem espaços antes do `#`.
- Sem ele, o script roda no shell que o chamou (ou o `execve` falha com "Exec format error", dependendo do contexto).
- Linhas que começam com `#` são comentários.

### Formas de executar
| Forma | Requer `x`? | Onde roda |
|---|---|---|
| `./script.sh` | Sim | Novo processo (usa o shebang) |
| `bash script.sh` | Não | Novo processo (ignora o shebang) |
| `source script.sh` ou `. script.sh` | Não | **No shell atual** (altera variáveis e diretório atuais) |

## Sintaxe / Exemplos comentados

```bash
mkdir -p /tmp/lab-linux/scripts && cd /tmp/lab-linux/scripts || exit 1

cat > ola.sh <<'EOF'
#!/usr/bin/env bash
# ola.sh - primeiro script
nome="${1:-mundo}"          # 1º argumento ou "mundo" como padrão
echo "Olá, $nome!"
echo "Script: $0 | Argumentos: $# | PID: $$"
EOF

chmod +x ola.sh             # torna executável
./ola.sh                    # Olá, mundo!
./ola.sh Ana                # Olá, Ana!
bash ola.sh Bruno           # não precisa de x

bash -n ola.sh              # verifica a sintaxe sem executar
bash -x ola.sh              # executa mostrando cada comando (depuração)
```

### `source` vs execução
```bash
cat > muda.sh <<'EOF'
#!/usr/bin/env bash
cd /tmp
export CURSO="Bash"
EOF

chmod +x muda.sh
./muda.sh;  pwd; echo "[$CURSO]"     # nada mudou: rodou em um processo filho
source ./muda.sh; pwd; echo "[$CURSO]"   # /tmp e [Bash]: rodou no shell atual
```

### Estrutura recomendada
```bash
#!/usr/bin/env bash
# Descrição: o que o script faz
# Uso: ./script.sh [opções] arquivo

main() {
  echo "executando..."
}

main "$@"
```

> [!tip] `env` no shebang
> `#!/usr/bin/env bash` encontra o Bash no `PATH`, útil quando ele não está em `/bin` (macOS com Bash instalado pelo Homebrew, NixOS, BSDs). Em contrapartida, você depende do `PATH` do usuário.

## Armadilhas comuns
- **`bad interpreter: No such file or directory` com `^M`:** o arquivo tem finais de linha do Windows (CRLF). Corrija com `sed -i 's/\r$//' script.sh` ou `dos2unix`.
- **`Permission denied`:** falta o bit `x` (`chmod +x`) ou o sistema de arquivos está montado com `noexec` (comum em `/tmp` endurecido; use `bash script.sh`).
- **`command not found` ao rodar `script.sh`:** o diretório atual não está no `PATH`; use `./script.sh`.
- **`#!/bin/sh` com recursos do Bash:** falha em Dash. Veja [[Tipos de shell]].
- **Esperar que `./script.sh` altere o `cd` ou variáveis do seu shell:** só `source` faz isso.
- **Espaço no shebang é aceito** (`#! /bin/bash`), mas argumentos extras (`#!/usr/bin/env bash -e`) não funcionam de forma portátil em Linux; use `set -e` dentro do script.

## Exercícios

1. Crie um script que imprima a data atual e o nome do usuário, e execute-o de três formas diferentes.
2. Por que `./muda.sh` não altera o seu diretório atual?
3. Como checar a sintaxe de um script sem executá-lo?
4. Qual é o erro típico causado por CRLF no shebang?

> [!tip]- Gabarito
> 1. Script com `date; whoami`; execute com `./script.sh` (após `chmod +x`), `bash script.sh` e `source script.sh`.
> 2. Roda em um processo filho; a mudança de diretório morre com ele.
> 3. `bash -n script.sh`.
> 4. `bad interpreter` / `/usr/bin/env: 'bash\r': No such file or directory`.

## Veja também
- [[Variáveis - Linux Shell Bash]]
- [[Códigos de saída]]
- [[Permissões de arquivos - Linux Shell Bash]]
- [[PATH e execução de comandos]]
- [[MOC 04 - Bash Fundamentos]]
