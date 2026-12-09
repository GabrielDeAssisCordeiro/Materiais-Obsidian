---
titulo: "Segurança em scripts"
aliases: []
tags:
  - "linuxshellbash"
  - "scripting"
  - "boas-praticas"
tipo: "conceito"
nivel: "avancado"
relacionados:
  - "[[Aspas e quoting]]"
  - "[[shellcheck]]"
  - "[[MOC 05 - Bash Avançado]]"
  - "[[trap e limpeza]]"
  - "[[sudo e privilégios]]"
  - "[[Permissões de arquivos - Linux Shell Bash]]"
---

# Segurança em scripts

## Objetivo
Evitar vulnerabilidades comuns em scripts shell: injeção de comandos, arquivos temporários inseguros, vazamento de segredos, uso indevido de privilégios e remoções acidentais.

## Conceito
Scripts shell são especialmente sensíveis porque **dados e código se misturam**: um valor com espaço, `;`, `$(...)` ou um nome de arquivo começando com `-` pode mudar o significado do comando. O princípio geral:

> **Trate toda entrada como não confiável** (argumentos, variáveis de ambiente, nomes de arquivos, saída de outros programas, conteúdo de arquivos, resposta de rede).

Principais ameaças:

| Ameaça | Exemplo |
|---|---|
| Injeção de comandos | `eval "$entrada"`, `bash -c "cmd $entrada"`, `sh -c` com texto montado |
| Divisão de palavras e globbing | `rm $arq` com `arq="a b"` ou `*` |
| Injeção de opções | Arquivo chamado `-rf` ou `--help` |
| Temporários previsíveis | `/tmp/dados.txt` (ataques de *symlink* e corridas) |
| Vazamento de segredos | Senhas em argumentos (`ps`), variáveis, histórico, logs, `set -x` |
| `PATH` não confiável | Script privilegiado que chama `ls` de um diretório controlado por outros |
| Permissões frouxas | Arquivos de configuração/segredos legíveis por todos |
| Condições de corrida (TOCTOU) | Verificar um arquivo e usá-lo depois, sem atomicidade |

## Sintaxe / Exemplos comentados

### 1. Aspas e `--`
```bash
f="meu arquivo; rm -rf ~"               # nome malicioso (apenas dado)
touch -- "/tmp/lab-linux/$f" 2>/dev/null
rm -- "/tmp/lab-linux/$f"               # aspas: um argumento; --: não é opção
```
Veja [[Aspas e quoting]]. Use `./*` ou `--` ao manipular nomes vindos de fora.

### 2. Evite `eval` e execução de texto montado
```bash
# PERIGOSO: o valor vira código
entrada='x; echo INJETADO'
eval "echo $entrada"                    # executa o "echo INJETADO"!

# SEGURO: use arrays e deixe o shell tratar cada argumento como dado
cmd=(echo "$entrada")
"${cmd[@]}"                             # imprime o texto literal, sem executar nada
```
Quando for inevitável construir comandos para outro shell, escape com `printf '%q'`.

### 3. Validação de entrada (lista de permitidos)
```bash
nome=${1:?uso: $0 nome}
if [[ ! $nome =~ ^[A-Za-z0-9._-]{1,32}$ ]]; then
  echo "nome inválido" >&2; exit 64
fi

# Número inteiro
[[ $2 =~ ^[0-9]+$ ]] || { echo "informe um inteiro" >&2; exit 64; }

# Caminho dentro de uma pasta permitida
base=/tmp/lab-linux/dados
caminho=$(realpath -m -- "$base/$nome")
[[ $caminho == "$base"/* ]] || { echo "caminho fora da pasta permitida" >&2; exit 1; }
```

### 4. Arquivos temporários seguros
```bash
tmp=$(mktemp)                           # nome imprevisível, permissão 600, criado atomicamente
tmpdir=$(mktemp -d)                     # diretório com permissão 700
trap 'rm -rf -- "$tmp" "$tmpdir"' EXIT  # ver [[trap e limpeza]]

# Nunca:  echo dados > /tmp/meuscript.tmp
```

### 5. Permissões restritivas
```bash
umask 077                               # novos arquivos: 600; diretórios: 700
( umask 077; : > /tmp/lab-linux/segredo.txt )   # só para este comando
chmod 600 /tmp/lab-linux/segredo.txt
```

### 6. Segredos
```bash
# Ruim: a senha aparece em "ps", no histórico e em logs
mysql -u root -pSENHA ...

# Melhor: peça sem eco e use arquivo/variável de ambiente com permissão restrita
read -r -s -p "Senha: " senha; echo
# Passe por arquivo de credenciais (chmod 600) ou stdin, conforme o programa suportar
# Desative o xtrace ao lidar com segredos:
set +x
```
Nunca registre segredos em logs, nem os coloque em URLs.

### 7. Scripts privilegiados
```bash
#!/usr/bin/env bash
set -euo pipefail
PATH=/usr/sbin:/usr/bin:/sbin:/bin       # PATH fixo e confiável
export PATH
IFS=$' \t\n'                             # reinicia IFS (caso venha do ambiente)
unset BASH_ENV ENV                       # evita carregar arquivos arbitrários

[[ $EUID -eq 0 ]] || { echo "execute como root" >&2; exit 1; }
```
Scripts com **setuid são ignorados** pelo kernel Linux; use `sudo` com regras restritas (`/etc/sudoers.d/`, comandos e argumentos explícitos) ou programas compilados.

### 8. Remoções defensivas
```bash
dir=${1:?informe o diretório}
case $dir in
  ""|"/"|"$HOME"|"/home"|"/etc"|"/usr") echo "recusado: $dir" >&2; exit 1 ;;
esac
rm -rf -- "${dir:?}/cache"               # ${dir:?} impede dir vazia
```

### 9. Download e execução
```bash
# Evite:   curl https://exemplo.com/install.sh | bash
# Prefira: baixar, inspecionar e verificar integridade (hash/assinatura), depois executar
# curl -fsSLO https://exemplo.com/install.sh
# sha256sum -c instalador.sha256 && less install.sh
```

> [!warning] Não use esses exemplos contra sistemas reais
> Os trechos de injeção servem apenas para entendimento, em um diretório de laboratório com valores inofensivos.

> [!example] Checklist rápido
> - Todas as expansões com aspas? (`shellcheck`)
> - `--` antes de nomes de arquivos vindos de fora?
> - Sem `eval` e sem `bash -c "$entrada"`?
> - `mktemp` + `trap` para temporários?
> - `PATH` fixo em scripts privilegiados?
> - Segredos fora de argumentos, logs e histórico?
> - Validação por lista de permitidos?

## Armadilhas comuns
- **Achar que `[[ ]]` valida sozinho:** valide o **conteúdo** (regex, intervalos, listas).
- **Confiar em variáveis de ambiente** herdadas (`PATH`, `IFS`, `LD_PRELOAD`, `BASH_ENV`) em contextos privilegiados.
- **`sudo` em scripts com `$@` não validado:** o usuário pode injetar argumentos.
- **Verificar e usar (TOCTOU):** `[ -f x ] && cat x` deixa janela para troca por *symlink*; prefira abrir o arquivo diretamente e tratar o erro.
- **Segredos em `export`:** visíveis a todos os processos filhos e em `/proc/PID/environ`.
- **Mensagens de erro detalhadas demais** ao expor caminhos ou credenciais.
- **Assumir que o `rm -rf` "sempre" tem variável preenchida.**

## Exercícios

1. Por que `eval "echo $entrada"` é perigoso? Como evitá-lo?
2. Como criar um arquivo temporário de forma segura e removê-lo ao sair?
3. Por que não passar senhas como argumentos de linha de comando?
4. Escreva uma validação que aceite apenas nomes com letras, números, `_` e `-`, até 20 caracteres.

> [!tip]- Gabarito
> 1. O valor é interpretado como código shell (injeção). Use arrays/argumentos separados, validação e `printf '%q'` se precisar escapar.
> 2. `tmp=$(mktemp); trap 'rm -f -- "$tmp"' EXIT`.
> 3. Argumentos ficam visíveis em `ps`, `/proc/PID/cmdline` e no histórico; use stdin, arquivos com permissão 600 ou variáveis com cuidado.
> 4. `[[ $n =~ ^[A-Za-z0-9_-]{1,20}$ ]] || exit 1`.

## Veja também
- [[Aspas e quoting]]
- [[trap e limpeza]]
- [[shellcheck]]
- [[sudo e privilégios]]
- [[Permissões de arquivos - Linux Shell Bash]]
- [[MOC 05 - Bash Avançado]]
