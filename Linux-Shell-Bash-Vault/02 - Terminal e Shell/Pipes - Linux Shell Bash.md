---
titulo: "Pipes - Linux Shell Bash"
aliases: []
tags:
  - "linuxshellbash"
  - "redirecionamento"
  - "texto"
tipo: "conceito"
nivel: "iniciante"
relacionados:
  - "[[Redirecionamento]]"
  - "[[Navegação e manipulação de arquivos]]"
  - "[[MOC 02 - Terminal e Shell]]"
  - "[[Controle de jobs]]"
  - "[[MOC 03 - Processamento de Texto]]"
  - "[[Pipes]]"
---

# Pipes - Linux Shell Bash

## Objetivo
Encadear comandos com `|`, usar `tee` e compreender como os pipelines se comportam quanto a erros e escopo.

## Conceito
O operador **pipe** (`|`) liga o **stdout** de um comando ao **stdin** do próximo. Todos os comandos do pipeline executam **ao mesmo tempo**, comunicando-se por um buffer no kernel. É a aplicação direta da filosofia Unix (veja [[História e filosofia Unix]]).

```text
cmd1 ──stdout──▶ │pipe│ ──stdin──▶ cmd2 ──stdout──▶ │pipe│ ──stdin──▶ cmd3
```

- O **stderr** **não** passa pelo pipe (continua indo para a tela), a menos que seja redirecionado.
- No Bash, `|&` é atalho para `2>&1 |` (não é POSIX).
- O código de saída do pipeline é, por padrão, o do **último** comando.
- Cada comando do pipeline roda em um **subshell**.

## Sintaxe / Exemplos comentados

```bash
# Os 5 maiores arquivos de /etc (stderr descartado)
du -a /etc 2>/dev/null | sort -rn | head -n 5

# Contar quantos usuários existem
cut -d: -f1 /etc/passwd | wc -l

# tee: grava em arquivo E segue para o próximo comando
ls /etc | tee /tmp/lab-linux/lista.txt | wc -l   # (crie /tmp/lab-linux antes: mkdir -p)
ls /etc | tee -a /tmp/lab-linux/lista.txt        # -a anexa

# stderr dentro do pipe
ls /nao-existe /etc 2>&1 | head -n 3             # forma portátil
ls /nao-existe /etc |& head -n 3                 # Bash/Zsh

# Pipe nomeado (FIFO): "pipe com nome" no sistema de arquivos
mkdir -p /tmp/lab-linux && cd /tmp/lab-linux || exit 1
mkfifo canal
echo "mensagem" > canal &    # o escritor bloqueia até alguém ler
cat canal                    # leitor recebe "mensagem"
rm canal
```

### Código de saída em pipelines
```bash
false | true
echo "$?"                    # 0: vale o último comando
echo "${PIPESTATUS[@]}"      # (Bash) status de cada etapa; execute logo após o pipeline: 1 0

set -o pipefail              # (Bash/Zsh; POSIX 2024) o pipeline falha se qualquer etapa falhar
false | true
echo "$?"                    # 1
set +o pipefail
```

> [!example] Subshell e perda de variáveis
> ```bash
> contador=0
> printf 'a\nb\nc\n' | while read -r linha; do contador=$((contador+1)); done
> echo "$contador"          # 0 no Bash padrão: o laço rodou em um subshell
>
> # Soluções:
> while read -r linha; do contador=$((contador+1)); done < <(printf 'a\nb\nc\n')   # substituição de processos (Bash)
> echo "$contador"          # 3
> ```
> No Zsh (e no Bash com `shopt -s lastpipe` em scripts), o último comando do pipeline pode rodar no shell atual.

> [!tip] `useless use of cat`
> `cat arq | grep x` funciona, mas `grep x arq` é mais direto. Use `cat` quando precisar concatenar vários arquivos.

## Armadilhas comuns
- **Esperar que o pipe carregue erros:** só o stdout passa.
- **Ignorar falhas de etapas intermediárias:** sem `pipefail`, `comando_que_falha | sort` retorna sucesso.
- **Variáveis alteradas dentro de `| while`** somem ao fim do laço (subshell).
- **`SIGPIPE`:** `yes | head -n 1` termina porque o `yes` recebe SIGPIPE quando o `head` fecha a leitura; com `pipefail`, isso pode aparecer como falha (código 141).
- **`tee` sem `-a`** sobrescreve o arquivo.

## Exercícios

1. Mostre os 3 primeiros processos ordenados por uso de memória usando um pipeline com `ps`, `sort` e `head`.
2. Como gravar a saída de um comando em arquivo e ainda vê-la na tela?
3. Por que o contador do exemplo continua em 0 no Bash?
4. Como obter o código de saída de cada etapa de um pipeline no Bash?

> [!tip]- Gabarito
> 1. `ps aux --sort=-%mem | head -n 4` (com cabeçalho) ou `ps -eo pid,cmd,%mem --sort=-%mem | head -n 4`.
> 2. `comando | tee arquivo`.
> 3. O `while` roda em um subshell e a variável alterada só existe nele.
> 4. `"${PIPESTATUS[@]}"` imediatamente após o pipeline.

## Veja também
- [[Redirecionamento]]
- [[Controle de jobs]]
- [[MOC 03 - Processamento de Texto]]
- [[MOC 02 - Terminal e Shell]]
- [[Pipes]]
