---
titulo: "Substituição de processos"
aliases: []
tags:
  - "linuxshellbash"
  - "scripting"
tipo: "conceito"
nivel: "avancado"
relacionados:
  - "[[Subshells e escopo]]"
  - "[[Pipes - Linux Shell Bash]]"
  - "[[MOC 05 - Bash Avançado]]"
  - "[[Here-docs e here-strings]]"
  - "[[trap e limpeza]]"
---

# Substituição de processos

## Objetivo
Usar `<(comando)` e `>(comando)` para tratar a saída (ou a entrada) de um comando como se fosse um **arquivo**.

## Conceito
A **substituição de processos** cria um caminho temporário (um pipe nomeado ou `/dev/fd/N`) ligado a um comando. O shell substitui a expressão por esse caminho.

| Forma | O comando… | Uso |
|---|---|---|
| `<(cmd)` | escreve; você **lê** o caminho | Entrada para programas que exigem **arquivos** |
| `>(cmd)` | lê; você **escreve** no caminho | Saída para programas que gravam em arquivo |

- É uma extensão do **Bash, Zsh e ksh**; **não** existe no POSIX `sh`/Dash, e o Bash em modo POSIX (`--posix` ou chamado como `sh`) a desativa.
- Requer suporte do sistema a `/dev/fd` ou FIFOs (Linux, macOS e BSDs têm).

```text
diff <(sort a.txt) <(sort b.txt)
       └ /dev/fd/63 ┘ └ /dev/fd/62 ┘
```

## Sintaxe / Exemplos comentados

```bash
mkdir -p /tmp/lab-linux/procsub && cd /tmp/lab-linux/procsub || exit 1
printf 'c\na\nb\n' > a.txt
printf 'b\nc\nd\n' > b.txt

echo <(true)                              # mostra o caminho, ex.: /dev/fd/63

# Comparar saídas sem arquivos temporários
diff <(sort a.txt) <(sort b.txt)

# comm exige entradas ordenadas
comm -12 <(sort a.txt) <(sort b.txt)      # linhas comuns: b e c

# Comparar listas de pacotes, de diretórios, etc.
diff <(ls /etc) <(ls /usr/share) | head

# Evitar o subshell do pipeline: variáveis alteradas no laço permanecem
total=0
while IFS= read -r linha; do
  total=$((total + 1))
done < <(cut -d: -f1 /etc/passwd)
echo "usuários: $total"

# Alimentar vários consumidores
echo "olá" | tee >(tr a-z A-Z > maiusculo.txt) >(wc -c > tamanho.txt) > /dev/null
sleep 0.5                                 # aguarda os processos de >(...) terminarem
cat maiusculo.txt tamanho.txt

# Compactar e calcular hash em uma só leitura
printf 'dados de teste\n' | tee >(gzip > dados.gz) >(sha256sum > dados.sha) >/dev/null
sleep 0.5
ls -l dados.gz dados.sha

# Programas que exigem arquivo (e não aceitam stdin)
paste <(seq 1 3) <(seq 4 6)
```

> [!example] Comparar o conteúdo de dois diretórios
> ```bash
> diff <(cd dir1 && find . -type f | sort) <(cd dir2 && find . -type f | sort)
> ```
> Mostra quais arquivos existem em um e não no outro.

> [!tip] Alternativa POSIX
> Sem substituição de processos, use arquivos temporários criados com `mktemp` e removidos em um `trap` ([[trap e limpeza]]), ou pipes nomeados (`mkfifo`).

## Armadilhas comuns
- **Em `sh`/Dash:** erro de sintaxe (`syntax error near unexpected token '('`).
- **Código de saída perdido:** o status do comando dentro de `<(...)` não afeta `$?` do comando principal.
- **Concorrência com `>(...)`:** o shell **não espera** esses processos terminarem; o arquivo pode ainda estar sendo escrito quando o script continua. Em scripts, sincronize (por exemplo, `wait` em versões recentes ou um fluxo alternativo).
- **Programas que fazem `seek`** no arquivo (que reabrem ou rebobinam) falham com pipes: o "arquivo" é sequencial e só pode ser lido uma vez.
- **Caminhos `/dev/fd/N`** só valem enquanto o comando principal roda; não guarde o caminho para depois.
- **`$(...)` ≠ `<(...)`:** a primeira captura **texto**; a segunda entrega um **caminho**.
- **Zsh:** também tem `=(cmd)`, que cria um arquivo temporário real (útil quando o programa precisa de `seek`).

## Exercícios

1. Compare, sem criar arquivos temporários, as listas de usuários de `/etc/passwd` e de `/etc/shadow` (apenas os nomes, ordenados). *(pode exigir sudo para ler o `shadow`; use dois outros arquivos se preferir)*
2. Por que `cmd | while read ...` não preserva variáveis, mas `while read ...; done < <(cmd)` sim?
3. O que o shell passa ao `diff` em `diff <(ls a) <(ls b)`?
4. Qual é a limitação da substituição de processos em scripts `#!/bin/sh`?

> [!tip]- Gabarito
> 1. `diff <(cut -d: -f1 a.txt | sort) <(cut -d: -f1 b.txt | sort)` com arquivos de laboratório (para `/etc/shadow`, use `sudo`).
> 2. No pipeline, o `while` roda em um subshell; com `< <(cmd)`, o laço roda no shell atual e só o `cmd` fica em outro processo.
> 3. Dois caminhos como `/dev/fd/63` e `/dev/fd/62`, que são lidos como arquivos.
> 4. Não é suportada (não é POSIX); falha em Dash.

## Veja também
- [[Subshells e escopo]]
- [[Pipes - Linux Shell Bash]]
- [[Here-docs e here-strings]]
- [[trap e limpeza]]
- [[MOC 05 - Bash Avançado]]
