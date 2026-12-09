---
titulo: "Redirecionamento"
aliases: []
tags:
  - "linuxshellbash"
  - "redirecionamento"
tipo: "conceito"
nivel: "iniciante"
relacionados:
  - "[[Pipes - Linux Shell Bash]]"
  - "[[Globbing]]"
  - "[[MOC 02 - Terminal e Shell]]"
  - "[[Variáveis de ambiente]]"
---

# Redirecionamento

## Objetivo
Controlar de onde um comando lê e para onde escreve: stdin, stdout e stderr.

## Conceito
Todo processo nasce com três **descritores de arquivo** abertos:

| FD | Nome | Padrão | Uso |
|---|---|---|---|
| `0` | stdin | teclado | entrada |
| `1` | stdout | tela | saída normal |
| `2` | stderr | tela | mensagens de erro e diagnóstico |

O **shell** configura os redirecionamentos antes de executar o comando. Separar stdout de stderr permite guardar resultados e erros em lugares distintos.

| Operador | Efeito |
|---|---|
| `> arq` | stdout para `arq` (cria/**sobrescreve**) |
| `>> arq` | stdout anexado ao final de `arq` |
| `< arq` | stdin lido de `arq` |
| `2> arq` | stderr para `arq` |
| `2>&1` | stderr vai para onde stdout aponta **agora** |
| `&> arq` / `&>> arq` | stdout e stderr para `arq` (Bash e Zsh; **não** POSIX) |
| `> /dev/null` | descarta |
| `>\| arq` | sobrescreve mesmo com `noclobber` ativo |

## Sintaxe / Exemplos comentados

```bash
mkdir -p /tmp/lab-linux/redir && cd /tmp/lab-linux/redir || exit 1

echo "linha 1" > saida.txt         # cria/sobrescreve
echo "linha 2" >> saida.txt        # anexa
cat saida.txt

wc -l < saida.txt                  # stdin vem do arquivo (sem imprimir o nome)

ls /existe /nao-existe > ok.txt 2> erro.txt   # separa saída e erro
cat erro.txt

# Tudo no mesmo arquivo (forma portátil, ordem importa!)
ls /existe /nao-existe > tudo.txt 2>&1
# Forma curta (Bash/Zsh)
ls /existe /nao-existe &> tudo2.txt

# Descartar erros
find /etc -name 'passwd' 2>/dev/null

# Descartar tudo
comando_ruidoso > /dev/null 2>&1

# Redirecionar apenas para uma mensagem de erro em scripts
echo "erro: arquivo ausente" >&2
```

### A ordem importa
Os redirecionamentos são processados da esquerda para a direita:

```bash
ls /nao-existe > a.txt 2>&1    # stdout → a.txt; depois stderr → onde stdout está (a.txt)  ✔ ambos em a.txt
ls /nao-existe 2>&1 > b.txt    # stderr → onde stdout estava (tela); depois stdout → b.txt ✘ erro continua na tela
```

### Here-doc e here-string (introdução)
```bash
cat <<EOF
Olá, $USER!
Hoje é $(date +%F)
EOF

grep -c "linha" <<< "uma linha só"
```
Veja os detalhes em [[MOC 05 - Bash Avançado]].

### Proteção contra sobrescrita
```bash
set -o noclobber          # > passa a recusar sobrescrever arquivos existentes
echo x > saida.txt        # erro: cannot overwrite existing file
echo x >| saida.txt       # força a sobrescrita
set +o noclobber          # desativa
```

> [!warning] `>` destrói o conteúdo
> `comando > arquivo` **trunca** o arquivo antes de o comando rodar. O clássico erro é `sort arq > arq`, que esvazia `arq` antes da leitura. Use um arquivo temporário ou o `sponge` (do `moreutils`), ou `sort -o arq arq`.

## Armadilhas comuns
- **`cmd 2>&1 > arq`** não faz o que parece (veja a ordem acima).
- **`sudo cmd > /etc/arq`:** o redirecionamento usa o seu usuário; use `| sudo tee`. Veja [[sudo e privilégios]].
- **`&>` não existe no POSIX `sh`/Dash:** use `> arq 2>&1` em scripts portáveis.
- **Ler e escrever no mesmo arquivo** no mesmo comando corrompe os dados.
- **`echo -n`, `echo -e`** variam entre shells; prefira `printf` para saída previsível.

## Exercícios

1. Grave a saída de `ls /etc` em `lista.txt` e depois anexe a data atual.
2. Execute `ls /etc /inexistente` guardando a saída normal em `ok.txt` e o erro em `erro.txt`.
3. Qual é a diferença entre `cmd > f 2>&1` e `cmd 2>&1 > f`?
4. Como enviar uma mensagem de erro para stderr dentro de um script?

> [!tip]- Gabarito
> 1. `ls /etc > lista.txt; date >> lista.txt`.
> 2. `ls /etc /inexistente > ok.txt 2> erro.txt`.
> 3. No primeiro, ambos vão para `f`; no segundo, o stderr vai para onde o stdout apontava antes (a tela) e só o stdout vai para `f`.
> 4. `echo "mensagem" >&2`.

## Veja também
- [[Pipes - Linux Shell Bash]]
- [[Globbing]]
- [[Variáveis de ambiente]]
- [[MOC 02 - Terminal e Shell]]
