---
titulo: "Exercícios - Processamento de Texto - Linux Shell Bash"
aliases:
  - "Exercícios Processamento de Texto"
tags:
  - "linuxshellbash"
  - "exercicios"
  - "texto"
tipo: "exercicio"
nivel: "intermediario"
relacionados:
  - "[[MOC 03 - Processamento de Texto]]"
  - "[[MOC 07 - Exercícios]]"
  - "[[Exercícios - Bash Fundamentos - Linux Shell Bash]]"
  - "[[Receitas de texto]]"
  - "[[Exercícios - Terminal e Shell - Linux Shell Bash]]"
  - "[[Flashcards - Processamento de Texto]]"
---

# Exercícios - Processamento de Texto - Linux Shell Bash

## Objetivo
Praticar `cut`, `sort`, `uniq`, `grep`, `sed`, `awk`, `find` e `xargs` com dados de exemplo, em dificuldade crescente.

## Conceito
Revise antes: [[cut sort e uniq]], [[tr wc e tee]], [[Expressões regulares BRE e ERE]], [[grep - Linux Shell Bash]], [[sed - Linux Shell Bash]], [[awk - Linux Shell Bash]], [[find]], [[xargs]] e [[Receitas de texto]].

## Sintaxe / Exemplos comentados

### Preparação: dados de vendas e log
```bash
mkdir -p /tmp/lab-linux/ex-texto && cd /tmp/lab-linux/ex-texto || exit 1

cat > vendas.csv <<'EOF'
data,produto,qtd,preco,cidade
2026-11-01,caneta,10,2.50,Recife
2026-11-01,caderno,3,15.00,Curitiba
2026-11-02,lapis,25,0.80,Recife
2026-11-02,caneta,5,2.50,Salvador
2026-11-03,caderno,2,15.00,Recife
2026-11-03,borracha,8,1.20,Curitiba
2026-11-04,caneta,12,2.50,Curitiba
2026-11-04,lapis,10,0.80,Salvador
EOF

cat > app.log <<'EOF'
2026-11-18 10:00:01 INFO  iniciando serviço
2026-11-18 10:00:05 WARN  disco com 85% de uso
2026-11-18 10:01:12 ERROR falha ao conectar ao banco
2026-11-18 10:01:13 INFO  nova tentativa
2026-11-18 10:02:40 ERROR timeout na requisição /api/v1
2026-11-18 10:03:00 INFO  encerrando
EOF

printf '# configuração\nhost = localhost\nporta = 8080\n\nmodo = teste\nusuario = ana  \n' > config.ini
```

## Armadilhas comuns
- Esquecer de pular o cabeçalho do CSV (`tail -n +2` ou `NR > 1`).
- Usar `uniq` sem `sort` antes.
- Esquecer as aspas simples em padrões e programas `awk`.

## Exercícios

### Exercício 1 — cut, sort e uniq (básico)
Usando `vendas.csv`:
a) Liste as cidades **distintas**, em ordem alfabética.
b) Mostre quantas vendas (linhas) cada produto teve, do mais para o menos frequente.
c) Mostre as vendas ordenadas pela **quantidade** (campo 3), da maior para a menor, sem o cabeçalho.
d) Conte quantas linhas de dados o arquivo tem.

> [!tip]- Gabarito
> a) `tail -n +2 vendas.csv | cut -d, -f5 | sort -u` → Curitiba, Recife, Salvador.
> b) `tail -n +2 vendas.csv | cut -d, -f2 | sort | uniq -c | sort -rn` → `caneta` (3) primeiro; `caderno` e `lapis` com 2 e `borracha` com 1.
> c) `tail -n +2 vendas.csv | sort -t, -k3,3nr`
> d) `tail -n +2 vendas.csv | wc -l` → 8.

### Exercício 2 — grep e expressões regulares (básico a intermediário)
Usando `app.log` e `vendas.csv`:
a) Conte as linhas com `ERROR`.
b) Mostre cada `ERROR` com uma linha de contexto antes e depois.
c) Extraia apenas o horário (campo 2) das linhas de erro.
d) Com uma ERE, extraia as datas `AAAA-MM-DD` de `vendas.csv` sem repetições e informe quantas são distintas.

> [!tip]- Gabarito
> a) `grep -c ERROR app.log` → 2.
> b) `grep -C 1 ERROR app.log`
> c) `grep ERROR app.log | cut -d' ' -f2` → `10:01:12` e `10:02:40`. (O log separa data e hora por **um** espaço, então o campo 2 é a hora.)
> d) `grep -oE '[0-9]{4}-[0-9]{2}-[0-9]{2}' vendas.csv | sort -u` → 4 datas (01, 02, 03 e 04 de novembro); `| wc -l` confirma 4.

### Exercício 3 — sed (intermediário)
Usando `config.ini`:
a) Mostre o arquivo com `localhost` trocado por `127.0.0.1`, **sem** alterá-lo.
b) Mostre-o sem comentários e sem linhas em branco.
c) Remova os espaços do final das linhas **in-place**, guardando um backup com a extensão `.bak`.
d) Mostre somente as linhas 2 a 3 e, depois, apenas as que contêm `porta`.

> [!tip]- Gabarito
> a) `sed 's/localhost/127.0.0.1/' config.ini`
> b) `sed '/^#/d;/^$/d' config.ini`
> c) `sed -i.bak 's/[[:space:]]*$//' config.ini` (GNU; no BSD/macOS use `sed -i .bak ...`).
> d) `sed -n '2,3p' config.ini` e `sed -n '/porta/p' config.ini`.

### Exercício 4 — awk, find e xargs (intermediário a avançado)
a) Com `awk`, calcule o **faturamento por produto** (`qtd × preco`) de `vendas.csv`, ordenado por produto.
b) Calcule o faturamento **total** com duas casas decimais.
c) Crie três arquivos `.log` em `logs/` (um com espaço no nome) e use `find` e `xargs` para contar as linhas de todos de forma segura.
d) Liste os `.log` com mais de 7 dias (crie um com `touch -d '10 days ago'`) **sem** apagá-los.

> [!tip]- Gabarito
> a) `awk -F, 'NR>1 {r[$2]+=$3*$4} END {for (p in r) printf "%s %.2f\n", p, r[p]}' vendas.csv | sort` → borracha 9.60, caderno 75.00, caneta 67.50, lapis 28.00.
> b) `awk -F, 'NR>1 {t+=$3*$4} END {printf "%.2f\n", t}' vendas.csv` → 180.10.
> c) `mkdir -p logs && printf 'a\nb\n' > logs/um.log && printf 'c\n' > "logs/dois logs.log" && printf 'd\ne\nf\n' > logs/tres.log` e depois `find logs -name '*.log' -print0 | xargs -0 wc -l`.
> d) `touch -d '10 days ago' logs/um.log; find logs -name '*.log' -mtime +7 -print`.

## Veja também
- [[MOC 03 - Processamento de Texto]]
- [[Receitas de texto]]
- [[Exercícios - Terminal e Shell - Linux Shell Bash]]
- [[Exercícios - Bash Fundamentos - Linux Shell Bash]]
- [[Flashcards - Processamento de Texto]]
- [[MOC 07 - Exercícios]]
