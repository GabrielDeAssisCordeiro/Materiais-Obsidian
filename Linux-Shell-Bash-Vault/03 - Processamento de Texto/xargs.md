---
titulo: "xargs"
aliases: []
tags:
  - "linuxshellbash"
  - "texto"
tipo: "ferramenta"
nivel: "intermediario"
relacionados:
  - "[[find]]"
  - "[[Pipes - Linux Shell Bash]]"
  - "[[MOC 03 - Processamento de Texto]]"
---

# xargs

## Objetivo
Transformar a saída de um comando em **argumentos** de outro, de forma segura e, se desejado, em paralelo.

## Conceito
Alguns comandos leem **argumentos** (como `rm`, `cp`, `chmod`), não o stdin. O pipe entrega texto ao stdin; o `xargs` lê esse texto e monta uma ou mais chamadas do comando com os itens como argumentos.

```text
printf 'a\nb\nc\n' | xargs echo   →   echo a b c
```

- Por padrão, os itens são separados por **espaços e quebras de linha**, e aspas/barras têm tratamento especial (problemático com nomes "difíceis").
- Para nomes arbitrários, use delimitador **nulo**: `find ... -print0 | xargs -0 ...`.
- O `xargs` divide a lista em **vários lotes** quando ela excede o limite de argumentos do sistema.

### Opções importantes
| Opção | Efeito |
|---|---|
| `-0` | Itens separados por byte nulo (par de `find -print0`) |
| `-n N` | No máximo N argumentos por execução |
| `-I{}` | Substitui `{}` por cada item (uma execução por item) |
| `-P N` | Até N processos em paralelo |
| `-r` | Não executa se a entrada estiver vazia (GNU; `--no-run-if-empty`) |
| `-t` | Mostra cada comando antes de executar |
| `-p` | Pede confirmação |
| `-d '\n'` | Define o delimitador (GNU), útil para nomes com espaços sem `-0` |

## Sintaxe / Exemplos comentados

```bash
mkdir -p /tmp/lab-linux/xargs && cd /tmp/lab-linux/xargs || exit 1
touch a.txt b.txt c.txt "arquivo com espaco.txt"

printf '1\n2\n3\n' | xargs echo             # echo 1 2 3
printf '1\n2\n3\n4\n' | xargs -n 2 echo     # echo 1 2 ; echo 3 4
printf 'a\nb\n' | xargs -I{} echo "item: {}"   # uma execução por item

# Nomes seguros com find -print0 e xargs -0
find . -name '*.txt' -print0 | xargs -0 ls -l
find . -name '*.txt' -print0 | xargs -0 -n 1 echo "arquivo:"
find . -name '*.txt' -print0 | xargs -0 rm -v      # ATENÇÃO: apaga; apenas no laboratório

# Sem -0, nomes com espaços quebram
find . -name '*.txt' | xargs ls -l          # "arquivo com espaco.txt" vira 3 argumentos → erros

# Alternativa GNU para nomes com espaços (sem aspas/barras no nome)
find . -name '*.txt' | xargs -d '\n' ls -l

# Paralelismo
printf '1\n2\n3\n4\n' | xargs -P 2 -I{} sh -c 'sleep 1; echo "fim {}"'   # 2 por vez

# Sem entrada: -r evita executar o comando à toa
printf '' | xargs -r echo "não deve aparecer"

# Pré-visualizar o que seria executado
printf 'x\ny\n' | xargs -t echo
```

> [!example] Padrões comuns
> ```bash
> grep -rl 'TODO' . | xargs -d '\n' wc -l          # contar linhas nos arquivos que têm TODO
> find . -name '*.sh' -print0 | xargs -0 chmod +x  # tornar scripts executáveis
> ls *.jpg | xargs -I{} convert {} {}.png          # evite ler `ls`; prefira find -print0
> ```

> [!tip] `find -exec ... +` ou `xargs`?
> `find ... -exec cmd {} +` resolve o mesmo problema sem pipe e sem o risco de nomes problemáticos. Use `xargs` quando precisar de paralelismo (`-P`), de controle de lotes (`-n`) ou quando a lista vier de outro comando.

## Armadilhas comuns
- **Usar `find | xargs` sem `-print0`/`-0`:** quebra com espaços, aspas e quebras de linha nos nomes.
- **Entrada vazia no GNU `xargs`** executa o comando mesmo assim (ex.: `rm` sem args); use `-r`. BSD/macOS já não executa.
- **`-I` implica uma execução por item** (mais lento) e limita o tamanho das linhas.
- **Comandos interativos** (`vim`, `less`) não funcionam bem, pois o stdin está ocupado com o pipe.
- **Parar no primeiro erro:** `xargs` retorna 123 se alguma execução falhar, mas continua nas demais; 255 se um comando sair com 255 (interrompe).
- **Saída intercalada em `-P`:** processos paralelos podem misturar linhas.

## Exercícios

1. Escreva um comando que apague todos os arquivos `.log` de um diretório de laboratório, lidando com espaços nos nomes.
2. Como executar `echo` com no máximo 3 argumentos por chamada?
3. Qual a vantagem do `-P`?
4. Por que usar `-r` com o GNU `xargs`?

> [!tip]- Gabarito
> 1. `find dir -name '*.log' -print0 | xargs -0 rm -v` (ou `find dir -name '*.log' -delete`).
> 2. `... | xargs -n 3 echo`.
> 3. Executa várias tarefas simultaneamente, aproveitando múltiplos núcleos.
> 4. Para evitar rodar o comando sem argumentos quando a entrada está vazia.

## Veja também
- [[find]]
- [[Pipes - Linux Shell Bash]]
- [[grep - Linux Shell Bash]]
- [[Receitas de texto]]
- [[MOC 03 - Processamento de Texto]]
