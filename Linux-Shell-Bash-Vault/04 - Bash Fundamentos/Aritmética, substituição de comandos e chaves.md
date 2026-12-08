---
titulo: "Aritmética, substituição de comandos e chaves"
aliases: []
tags:
  - "linuxshellbash"
  - "scripting"
tipo: "conceito"
nivel: "intermediario"
relacionados:
  - "[[Expansão de parâmetros]]"
  - "[[Aspas e quoting]]"
  - "[[MOC 04 - Bash Fundamentos]]"
---

# Aritmética, substituição de comandos e chaves

## Objetivo
Realizar cálculos inteiros, capturar a saída de comandos e gerar sequências com expansão de chaves.

## Conceito
O Bash executa as expansões em uma **ordem fixa**:

1. Expansão de **chaves** (`{a,b}`, `{1..3}`)
2. Expansão do **til** (`~`)
3. **Parâmetros**, **aritmética** e **substituição de comandos** (da esquerda para a direita)
4. **Divisão de palavras**
5. **Globbing** (nomes de arquivo)
6. Remoção de aspas

Entender essa ordem explica por que `{1..$n}` **não** funciona (as chaves são expandidas antes das variáveis).

### Aritmética (somente inteiros)
| Forma | Uso |
|---|---|
| `$(( expr ))` | Substitui pelo resultado |
| `(( expr ))` | Comando: status 0 se o resultado ≠ 0 (para `if`/`while`) |
| `let "expr"` | Avalia (menos usado) |

Operadores: `+ - * / % **` (potência), `++ --`, `+= -= *=`, comparações (`< <= > >= == !=`), lógicos (`&& || !`), bits (`& | ^ ~ << >>`), ternário `c ? a : b`.

### Substituição de comandos
- `$(comando)`: forma moderna, aninhável.
- `` `comando` ``: forma antiga (evite).
- Remove as quebras de linha **finais** da saída.

## Sintaxe / Exemplos comentados

```bash
#!/usr/bin/env bash

# Aritmética
a=7; b=3
echo $((a + b))        # 10
echo $((a / b))        # 2   (divisão inteira)
echo $((a % b))        # 1
echo $((2 ** 10))      # 1024
echo $((a > b ? a : b))   # 7 (ternário)

i=0
i=$((i + 1))           # incremento
((i++))                # também incrementa
((i += 5))
echo "$i"              # 7

if (( a > b )); then echo "a é maior"; fi
for ((n = 1; n <= 3; n++)); do echo "n=$n"; done    # laço aritmético (Bash/ksh; não POSIX)

# Bases e conversões
echo $((16#FF))        # 255 (hexadecimal)
echo $((010))          # 8   (octal! zero à esquerda); use 10#010 para forçar decimal
printf '%x\n' 255      # ff

# Números com casas decimais: use bc ou awk
echo "scale=2; 10 / 3" | bc          # 3.33
awk 'BEGIN { printf "%.2f\n", 10/3 }'

# Substituição de comandos
hoje=$(date +%F)
echo "Hoje é $hoje"
total=$(ls /etc | wc -l)
echo "Há $total itens em /etc"
echo "Aninhado: $(basename "$(pwd)")"
kernel=$(uname -r)

# Expansão de chaves
echo {a,b,c}                  # a b c
echo arquivo{1..3}.txt        # arquivo1.txt arquivo2.txt arquivo3.txt
echo {01..05}                 # 01 02 03 04 05 (zeros preservados)
echo {a..e}                   # a b c d e
echo {1..10..3}               # 1 4 7 10 (passo; Bash 4+)
echo /tmp/lab-linux/{docs,src}/{a,b}    # produto cartesiano

mkdir -p /tmp/lab-linux/proj/{src,docs,tests}   # cria vários diretórios
cp arquivo{,.bak}             # cp arquivo arquivo.bak  (truque de backup)

# Variáveis não funcionam dentro das chaves
n=3
echo {1..$n}                  # literal: {1..3}
echo $(seq 1 "$n")            # alternativa com seq
for i in $(seq 1 "$n"); do echo "$i"; done
```

> [!example] Contador e média simples
> ```bash
> soma=0; qtd=0
> for v in 10 20 30; do
>   ((soma += v, qtd++))
> done
> echo "Média: $((soma / qtd))"
> ```

> [!tip] Zsh e POSIX
> `$(( ))` e `$( )` são POSIX; `(( ))`, `{1..5}`, `**` em aritmética e o laço `for ((;;))` são extensões (existem no Bash, Zsh e ksh).

## Armadilhas comuns
- **Divisão inteira:** `$((7/2))` dá 3; para decimais use `bc` ou `awk`.
- **Zero à esquerda = octal:** `$((08))` gera erro; use `$((10#08))`.
- **`((i++))` com `i=0` retorna status 1** (porque o resultado da expressão é 0), o que derruba scripts com `set -e`. Prefira `i=$((i+1))` ou `((++i))` (retorna o valor novo).
- **`{1..$n}` não expande variáveis:** use `seq` ou um laço aritmético.
- **Substituição de comandos remove quebras de linha finais** e aspas ausentes causam divisão de palavras: `"$(comando)"`.
- **Crases aninhadas** exigem escapes confusos; use `$( )`.
- **Estouro de inteiro:** o Bash usa inteiros de 64 bits assinados e não avisa quando excede.

## Exercícios

1. Calcule o dobro de 21 com aritmética do Bash.
2. Crie os diretórios `a1 a2 a3 b1 b2 b3` com um comando.
3. Guarde em uma variável o número de arquivos de `/etc` e imprima uma frase.
4. Por que `n=3; echo {1..$n}` não imprime `1 2 3`?

> [!tip]- Gabarito
> 1. `echo $((21 * 2))` → 42.
> 2. `mkdir -p /tmp/lab-linux/{a,b}{1..3}`.
> 3. `n=$(ls /etc | wc -l); echo "Há $n itens"`.
> 4. A expansão de chaves ocorre **antes** da expansão de variáveis; use `seq 1 "$n"`.

## Veja também
- [[Expansão de parâmetros]]
- [[Aspas e quoting]]
- [[Laços for while e until]]
- [[Globbing]]
- [[MOC 04 - Bash Fundamentos]]
