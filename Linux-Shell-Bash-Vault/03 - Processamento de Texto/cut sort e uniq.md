---
titulo: "cut, sort e uniq"
aliases: []
tags:
  - "linuxshellbash"
  - "texto"
tipo: "ferramenta"
nivel: "iniciante"
relacionados:
  - "[[cat less head e tail]]"
  - "[[tr wc e tee]]"
  - "[[MOC 03 - Processamento de Texto]]"
---

# cut, sort e uniq

## Objetivo
Extrair colunas, ordenar linhas e contar ou remover duplicatas, a base de grande parte das análises em linha de comando.

## Conceito
- **`cut`:** corta partes de cada linha por **campo** (`-f`, com delimitador `-d`), **caractere** (`-c`) ou **byte** (`-b`).
- **`sort`:** ordena linhas; é capaz de ordenar por coluna e por tipo de dado.
- **`uniq`:** colapsa linhas **adjacentes** idênticas. Por isso quase sempre vem depois de `sort`.

> [!warning] `uniq` só enxerga duplicatas vizinhas
> Sem `sort` antes, linhas repetidas não consecutivas **não** são removidas. Para apenas remover duplicatas, `sort -u` resolve em um passo.

## Sintaxe / Exemplos comentados

Dados de exemplo:

```bash
mkdir -p /tmp/lab-linux/texto && cd /tmp/lab-linux/texto || exit 1
cat > pessoas.csv <<'EOF'
nome,cidade,idade
Ana,Recife,31
Bruno,Curitiba,25
Carla,Recife,42
Diego,Salvador,25
Elisa,Curitiba,31
EOF
```

### cut
```bash
cut -d, -f1 pessoas.csv          # 1º campo (delimitador vírgula)
cut -d, -f1,3 pessoas.csv        # campos 1 e 3
cut -d, -f2-3 pessoas.csv        # intervalo
cut -d, -f2- pessoas.csv         # do campo 2 até o fim
cut -c1-3 pessoas.csv            # 3 primeiros caracteres
cut -d, --complement -f2 pessoas.csv   # tudo, menos o campo 2 (GNU)
cut -d: -f1,7 /etc/passwd | head -n 3
```
O delimitador padrão do `cut` é o TAB, e `-d` aceita **um único caractere**.

### sort
```bash
tail -n +2 pessoas.csv | sort                     # ordem alfabética
tail -n +2 pessoas.csv | sort -r                  # reversa
tail -n +2 pessoas.csv | sort -t, -k3,3n          # por idade (campo 3, numérico)
tail -n +2 pessoas.csv | sort -t, -k3,3nr -k1,1   # idade decrescente e, em empate, nome
tail -n +2 pessoas.csv | sort -t, -k2,2 -u        # uma linha por cidade (a 1ª de cada)
du -sh /etc/* 2>/dev/null | sort -h               # ordena tamanhos humanos (1K, 2M) (GNU)
printf '10\n9\n100\n' | sort                      # texto: 10, 100, 9 (ordem de caracteres!)
printf '10\n9\n100\n' | sort -n                   # numérico: 9, 10, 100
printf 'v1.10\nv1.2\n' | sort -V                  # ordem de versões (GNU)
LC_ALL=C sort arquivo                             # ordem de bytes, rápida e previsível
```

| Opção | Efeito |
|---|---|
| `-n` | Numérica |
| `-h` | Numérica com sufixos (K, M, G) |
| `-r` | Inverte |
| `-k N,M` | Chave: do campo N ao M |
| `-t C` | Separador de campos |
| `-u` | Remove duplicatas (pela chave) |
| `-f` | Ignora maiúsculas/minúsculas |
| `-V` | Ordem de versões |
| `-s` | Ordenação estável |

### uniq
```bash
cut -d, -f2 pessoas.csv | tail -n +2 | sort | uniq        # cidades distintas
cut -d, -f2 pessoas.csv | tail -n +2 | sort | uniq -c     # com contagem
cut -d, -f2 pessoas.csv | tail -n +2 | sort | uniq -d     # só repetidas
cut -d, -f2 pessoas.csv | tail -n +2 | sort | uniq -u     # só únicas
cut -d, -f2 pessoas.csv | tail -n +2 | sort | uniq -c | sort -rn   # ranking
```

> [!example] Padrão clássico: ranking de frequências
> `... | sort | uniq -c | sort -rn | head` é a receita para "o que mais aparece".

## Armadilhas comuns
- **Esquecer o `sort` antes do `uniq`.**
- **`sort` sem `-n` em números:** `100` vem antes de `9`.
- **`cut` não trata CSV com aspas ou vírgulas dentro dos campos:** use `awk` com cuidado ou ferramentas específicas (csvkit, Miller, Python).
- **`cut -d' '` com vários espaços seguidos** gera campos vazios; prefira `awk`, que trata espaços repetidos como um separador ([[awk - Linux Shell Bash]]).
- **A ordem depende do *locale*:** `LC_ALL=C` dá resultados determinísticos.

## Exercícios

1. Liste as cidades distintas de `pessoas.csv` em ordem alfabética.
2. Ordene as pessoas da mais velha para a mais nova.
3. Conte quantas pessoas existem por idade.
4. Por que `uniq` sozinho não remove todas as duplicatas?

> [!tip]- Gabarito
> 1. `tail -n +2 pessoas.csv | cut -d, -f2 | sort -u`
> 2. `tail -n +2 pessoas.csv | sort -t, -k3,3nr`
> 3. `tail -n +2 pessoas.csv | cut -d, -f3 | sort | uniq -c`
> 4. Porque só colapsa linhas **consecutivas** iguais; é preciso ordenar antes.

## Veja também
- [[cat less head e tail]]
- [[tr wc e tee]]
- [[awk - Linux Shell Bash]]
- [[Pipes - Linux Shell Bash]]
- [[MOC 03 - Processamento de Texto]]
