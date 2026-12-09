---
titulo: "Subshells e escopo"
aliases: []
tags:
  - "linuxshellbash"
  - "scripting"
tipo: "conceito"
nivel: "avancado"
relacionados:
  - "[[Substituição de processos]]"
  - "[[Funções - Linux Shell Bash]]"
  - "[[MOC 05 - Bash Avançado]]"
  - "[[Pipes - Linux Shell Bash]]"
  - "[[Variáveis de ambiente]]"
---

# Subshells e escopo

## Objetivo
Saber quando o Bash cria um **subshell**, o que se perde dentro dele e como usar agrupamento `{ }` e `( )` de forma consciente.

## Conceito
Um **subshell** é uma **cópia** do shell atual executada em outro processo. Ele herda variáveis, funções e diretório atual, mas **nada que ele altere volta** ao shell pai.

### Quando um subshell é criado
| Construção | Subshell? |
|---|---|
| `( comandos )` | Sim |
| `$( comando )` | Sim |
| Cada comando de um pipeline (`a \| b`) | Sim (no Bash padrão) |
| `comando &` | Sim |
| `<( ... )` e `>( ... )` | Sim |
| `{ comandos; }` | **Não** — só agrupa |
| Funções | **Não** — rodam no shell atual |
| `source arquivo` | **Não** |

### Escopo de variáveis
- Variáveis comuns são **globais** ao shell (e visíveis em funções).
- `local` cria escopo **dinâmico**: a variável é visível na função e nas funções que ela chamar.
- `export` copia a variável para processos **filhos** (incluindo subshells e programas), mas nunca para o pai.

Identificação:
- `$$` é o PID do shell **original** (não muda em subshells).
- `$BASHPID` é o PID do processo **atual** (muda em subshells).
- `BASH_SUBSHELL` indica o nível de aninhamento.

## Sintaxe / Exemplos comentados

```bash
#!/usr/bin/env bash

# 1. Alterações em subshell não voltam
x=1
( x=2; echo "dentro: $x" )
echo "fora: $x"                       # 1

# 2. Diretório: subshell para "cd temporário"
mkdir -p /tmp/lab-linux/sub
pwd
( cd /tmp/lab-linux/sub && pwd )       # muda só no subshell
pwd                                    # continua o original

# 3. { } roda no shell atual
{ y=10; cd /tmp; }
echo "y=$y; pwd=$(pwd)"                # y=10; pwd=/tmp
cd - >/dev/null

# 4. Pipeline: o laço roda em subshell
contador=0
printf 'a\nb\nc\n' | while read -r _; do contador=$((contador + 1)); done
echo "pipeline: $contador"             # 0

# Soluções
while read -r _; do contador=$((contador + 1)); done < <(printf 'a\nb\nc\n')
echo "process substitution: $contador" # 3

# lastpipe (Bash 4.2+; só funciona com controle de jobs desligado, ou seja, em scripts)
shopt -s lastpipe
contador=0
printf 'a\nb\nc\n' | while read -r _; do contador=$((contador + 1)); done
echo "lastpipe: $contador"             # 3 em scripts

# 5. PIDs
echo "PID original: $$ | atual: $BASHPID"
( echo "no subshell: \$\$=$$ BASHPID=$BASHPID" )

# 6. exit em subshell sai só do subshell
( exit 3 ); echo "status do subshell: $?"

# 7. Escopo de local (dinâmico)
interna() { echo "interna vê v=$v"; }
externa() { local v="da externa"; interna; }
v="global"
externa                                # interna vê v=da externa
echo "$v"                              # global

# 8. Agrupar saída de vários comandos
{ echo "cabeçalho"; ls /etc | head -n 2; } > /tmp/lab-linux/sub/saida.txt
( cd /etc && ls | head -n 2 ) | cat    # saída do subshell em um pipe
```

> [!example] Executar um comando em outro diretório sem mudar o atual
> ```bash
> ( cd /tmp/lab-linux && ls )          # volta ao diretório original automaticamente
> ```

> [!tip] Ambiente isolado
> Subshells são ótimos para **isolar** alterações temporárias: `( umask 077; touch segredo )`, `( set -e; ... )`, `( export PATH=/outro; comando )`.

## Armadilhas comuns
- **Esperar que variáveis definidas em `$(...)`, pipelines ou `( )` persistam.**
- **`cmd | read var`** não preenche `var` no shell pai (no Bash padrão); use `read var <<< "$(cmd)"` ou `read var < <(cmd)`.
- **Confundir `{ }` com `( )`:** a primeira não isola nada; exige espaço após `{` e `;` (ou nova linha) antes de `}`.
- **`exit` em subshell** não encerra o script; em `{ }` encerra.
- **Funções chamadas em `$(...)`** rodam em subshell: não alteram variáveis globais nem arrays.
- **Zsh:** o último comando de um pipeline roda no shell atual por padrão (diferente do Bash).
- **Custo:** subshells criam processos; em laços grandes, evite `$(...)` desnecessário (use expansão de parâmetros).

## Exercícios

1. Qual é a saída de `x=1; (x=2); echo $x`?
2. Como executar `ls` em `/etc` sem alterar o diretório atual do script?
3. Por que o contador permanece 0 em `cmd | while read ...; do ((c++)); done`?
4. Qual é a diferença entre `$$` e `$BASHPID` dentro de um subshell?

> [!tip]- Gabarito
> 1. `1`.
> 2. `( cd /etc && ls )` ou simplesmente `ls /etc`.
> 3. O `while` roda em um subshell do pipeline; use `done < <(cmd)` ou `shopt -s lastpipe` em scripts.
> 4. `$$` continua o PID do shell original; `$BASHPID` é o PID do subshell atual.

## Veja também
- [[Substituição de processos]]
- [[Funções - Linux Shell Bash]]
- [[Pipes - Linux Shell Bash]]
- [[Variáveis de ambiente]]
- [[MOC 05 - Bash Avançado]]
