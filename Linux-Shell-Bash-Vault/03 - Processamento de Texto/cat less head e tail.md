---
titulo: "cat, less, head e tail"
aliases: []
tags:
  - "linuxshellbash"
  - "texto"
tipo: "ferramenta"
nivel: "iniciante"
relacionados:
  - "[[cut sort e uniq]]"
  - "[[tr wc e tee]]"
  - "[[MOC 03 - Processamento de Texto]]"
---

# cat, less, head e tail

## Objetivo
Visualizar arquivos de texto por inteiro, por páginas, pelo início, pelo fim e em tempo real.

## Conceito
Em Unix, a maior parte dos dados é texto, e estes quatro comandos são a porta de entrada para inspecioná-lo:

| Comando | Uso |
|---|---|
| `cat` | Concatena e imprime arquivos inteiros |
| `tac` | Como `cat`, mas na ordem inversa das linhas (GNU) |
| `less` | Paginador interativo (rolagem, busca) |
| `head` | Primeiras linhas |
| `tail` | Últimas linhas; acompanha arquivos que crescem |

Todos leem do **stdin** quando nenhum arquivo é informado, então funcionam em pipelines ([[Pipes - Linux Shell Bash]]).

## Sintaxe / Exemplos comentados

```bash
mkdir -p /tmp/lab-linux/texto && cd /tmp/lab-linux/texto || exit 1
seq 1 20 | sed 's/^/linha /' > numeros.txt     # cria "linha 1" ... "linha 20"

cat numeros.txt                # imprime tudo
cat -n numeros.txt | head -n 3 # numera as linhas
cat -A arquivo                 # mostra caracteres invisíveis (tabs como ^I, fim de linha como $)
cat a.txt b.txt > junto.txt    # concatena (o uso original do comando)
tac numeros.txt | head -n 3    # últimas linhas primeiro

head numeros.txt               # 10 primeiras (padrão)
head -n 3 numeros.txt          # 3 primeiras
head -c 20 numeros.txt         # 20 primeiros bytes
head -n -3 numeros.txt         # tudo, EXCETO as 3 últimas (GNU)

tail -n 3 numeros.txt          # 3 últimas
tail -n +18 numeros.txt        # a partir da linha 18 até o fim
tail -n +2 dados.csv           # pula o cabeçalho (começa na linha 2)

# Linhas 5 a 8: combinando head e tail
head -n 8 numeros.txt | tail -n 4

# Acompanhar um log em tempo real
tail -f /var/log/syslog        # Ctrl+C para sair (o caminho varia entre distros)
tail -F arquivo.log            # -F reabre o arquivo se for recriado (rotação de logs)
```

### less
```bash
less numeros.txt
```

| Tecla | Ação |
|---|---|
| `espaço` / `b` | Página adiante / atrás |
| `j` / `k` ou setas | Linha abaixo / acima |
| `g` / `G` | Início / fim |
| `/texto` | Busca adiante (`n` próxima, `N` anterior) |
| `?texto` | Busca para trás |
| `F` | Modo "seguir" (como `tail -f`; `Ctrl+C` volta) |
| `q` | Sai |

Opções úteis: `less -N` (numera linhas), `less -S` (não quebra linhas longas), `less -R` (preserva cores).

> [!example] Ver só o necessário
> ```bash
> ls -l /etc | less          # rolar uma saída longa
> journalctl -n 50 | less -R # (em sistemas com systemd)
> ```

## Armadilhas comuns
- **`cat arquivo | comando` desnecessário:** muitos programas aceitam o arquivo diretamente (`grep x arq`) ou `< arq`.
- **`cat` em arquivo binário** bagunça o terminal; use `file` antes e `reset` se acontecer.
- **`head -n -3` e `tail -n +N` têm sintaxes específicas:** `-n -3` é extensão do GNU (não funciona em BSD/macOS).
- **`tail -f` perde o arquivo após a rotação de logs:** use `tail -F`.
- **Arquivos com CRLF (Windows):** aparecem como `^M` em `cat -A`; remova com `tr -d '\r'` ([[tr wc e tee]]).

## Exercícios

1. Mostre as linhas 11 a 15 de `numeros.txt`.
2. Como ignorar a primeira linha de um CSV?
3. Qual comando mostra tabs e fins de linha de um arquivo?
4. Como acompanhar um log que sofre rotação?

> [!tip]- Gabarito
> 1. `head -n 15 numeros.txt | tail -n 5` (ou `sed -n '11,15p'`).
> 2. `tail -n +2 arquivo.csv`.
> 3. `cat -A arquivo`.
> 4. `tail -F arquivo.log`.

## Veja também
- [[cut sort e uniq]]
- [[tr wc e tee]]
- [[sed - Linux Shell Bash]]
- [[Pipes - Linux Shell Bash]]
- [[MOC 03 - Processamento de Texto]]
