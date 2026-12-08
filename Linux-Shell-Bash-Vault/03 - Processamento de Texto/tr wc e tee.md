---
titulo: "tr, wc e tee"
aliases: []
tags:
  - "linuxshellbash"
  - "texto"
tipo: "ferramenta"
nivel: "iniciante"
relacionados:
  - "[[cut sort e uniq]]"
  - "[[cat less head e tail]]"
  - "[[MOC 03 - Processamento de Texto]]"
---

# tr, wc e tee

## Objetivo
Traduzir ou apagar caracteres com `tr`, contar linhas, palavras e bytes com `wc`, e duplicar fluxos com `tee`.

## Conceito
- **`tr`:** trabalha **caractere a caractere** e **só lê do stdin** (não aceita nome de arquivo).
- **`wc`:** conta linhas, palavras, caracteres e bytes.
- **`tee`:** copia o stdin para o stdout **e** para arquivos, como uma conexão em "T" no encanamento.

## Sintaxe / Exemplos comentados

### tr
```bash
echo "Linux é legal" | tr 'a-z' 'A-Z'          # maiúsculas (acentos podem não ser tratados)
echo "Linux é legal" | tr '[:lower:]' '[:upper:]'   # com classes POSIX (depende do locale)
echo "a1b2c3" | tr -d '0-9'                    # -d apaga: "abc"
echo "a1b2c3" | tr -cd '0-9'                   # -c complementa: mantém só dígitos: "123"
echo "muitos     espaços" | tr -s ' '          # -s comprime repetições: "muitos espaços"
echo "a,b,c" | tr ',' '\n'                     # vírgulas viram quebras de linha
printf 'linha\r\n' | tr -d '\r'                # remove o CR (arquivos do Windows)
echo "$PATH" | tr ':' '\n'                     # um diretório por linha
```

### wc
```bash
mkdir -p /tmp/lab-linux/texto && cd /tmp/lab-linux/texto || exit 1
printf 'um dois\ntrês quatro cinco\n' > frase.txt

wc frase.txt        # linhas, palavras, bytes, nome
wc -l frase.txt     # só linhas  (conta caracteres \n)
wc -w frase.txt     # só palavras
wc -c frase.txt     # bytes
wc -m frase.txt     # caracteres (depende do locale; difere de -c com UTF-8)
wc -l < frase.txt   # só o número, sem o nome do arquivo
ls /etc | wc -l     # quantos itens há em /etc
```

### tee
```bash
mkdir -p /tmp/lab-linux/texto && cd /tmp/lab-linux/texto || exit 1
ls /etc | tee lista.txt | wc -l      # grava e continua o pipeline
echo "novo" | tee -a lista.txt       # -a anexa em vez de sobrescrever
echo "x" | tee a.txt b.txt > /dev/null   # vários arquivos, sem eco na tela
echo "chave=valor" | sudo tee /etc/exemplo.conf >/dev/null   # escrever com privilégios
cmd 2>&1 | tee execucao.log          # guarda a saída (inclusive erros) e a mostra
```

> [!example] Registrar e acompanhar
> ```bash
> ping -c 3 127.0.0.1 2>&1 | tee ping.log
> ```
> Você vê a saída em tempo real e fica com o arquivo para consulta.

## Armadilhas comuns
- **`tr arquivo`:** não funciona; use `tr ... < arquivo`.
- **`tr` com UTF-8:** em muitos sistemas ele opera em **bytes**; para textos acentuados, prefira `sed`, `awk` ou `perl` para conversões de caixa.
- **`tr 'a-z' 'A-Z'` pode variar com o locale:** classes (`[:lower:]`) são mais seguras.
- **`wc -l` conta `\n`:** a última linha sem quebra final não é contada.
- **`tee` sem `-a`** sobrescreve o arquivo; **sem `> /dev/null`**, o texto aparece duas vezes (arquivo e tela).

## Exercícios

1. Converta `OlÁ mUnDo` para minúsculas com `tr` e classes POSIX.
2. Conte quantos arquivos existem em `/etc`.
3. Remova todos os dígitos de uma string.
4. Como escrever em um arquivo de `/etc` usando sudo e redirecionamento?

> [!tip]- Gabarito
> 1. `echo 'OlÁ mUnDo' | tr '[:upper:]' '[:lower:]'` (acentuadas podem não ser convertidas dependendo do sistema).
> 2. `ls /etc | wc -l`.
> 3. `echo 'abc123' | tr -d '0-9'`.
> 4. `echo texto | sudo tee /etc/arquivo >/dev/null`.

## Veja também
- [[cut sort e uniq]]
- [[cat less head e tail]]
- [[Redirecionamento]]
- [[sudo e privilégios]]
- [[MOC 03 - Processamento de Texto]]
