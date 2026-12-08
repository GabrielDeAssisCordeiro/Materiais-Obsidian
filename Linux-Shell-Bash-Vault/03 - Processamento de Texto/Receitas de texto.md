---
titulo: "Receitas de texto"
aliases: []
tags:
  - "linuxshellbash"
  - "texto"
  - "redirecionamento"
tipo: "referencia"
nivel: "intermediario"
relacionados:
  - "[[grep - Linux Shell Bash]]"
  - "[[sed - Linux Shell Bash]]"
  - "[[awk - Linux Shell Bash]]"
  - "[[MOC 03 - Processamento de Texto]]"
---

# Receitas de texto

## Objetivo
Combinar `grep`, `sed`, `awk`, `sort`, `uniq`, `find` e `xargs` em soluções práticas para problemas reais.

## Conceito
Cada ferramenta resolve uma parte do problema; o pipeline ([[Pipes - Linux Shell Bash]]) costura tudo. Ao montar uma receita:

1. **Entenda o formato** dos dados (`head`, `cat -A`).
2. **Construa o pipeline aos poucos**, verificando a saída a cada etapa.
3. **Escolha a ferramenta certa:** `grep` filtra linhas, `cut`/`awk` pegam colunas, `sed` transforma, `sort | uniq -c` conta.

## Sintaxe / Exemplos comentados

### Dados de exemplo
```bash
mkdir -p /tmp/lab-linux/receitas && cd /tmp/lab-linux/receitas || exit 1
cat > acesso.log <<'EOF'
192.168.0.10 - - [18/Nov/2026:10:00:01] "GET /index.html HTTP/1.1" 200 1500
192.168.0.11 - - [18/Nov/2026:10:00:03] "GET /api/users HTTP/1.1" 200 320
192.168.0.10 - - [18/Nov/2026:10:00:07] "POST /api/login HTTP/1.1" 401 90
10.0.0.5 - - [18/Nov/2026:10:01:10] "GET /index.html HTTP/1.1" 200 1500
192.168.0.10 - - [18/Nov/2026:10:01:12] "GET /missing HTTP/1.1" 404 120
10.0.0.5 - - [18/Nov/2026:10:02:00] "GET /api/users HTTP/1.1" 500 45
192.168.0.11 - - [18/Nov/2026:10:02:30] "GET /index.html HTTP/1.1" 200 1500
EOF
```

### 1. IPs que mais acessam
```bash
awk '{ print $1 }' acesso.log | sort | uniq -c | sort -rn | head -n 3
```

### 2. Contagem por código de status HTTP
```bash
awk '{ print $9 }' acesso.log | sort | uniq -c | sort -k2n
```

### 3. Somente requisições com erro (4xx ou 5xx)
```bash
awk '$9 >= 400' acesso.log
# alternativa com regex sobre o campo
awk '$9 ~ /^[45]/' acesso.log
```

### 4. Bytes transferidos por IP
```bash
awk '{ b[$1] += $10 } END { for (ip in b) print ip, b[ip] }' acesso.log | sort -k2nr
```

### 5. URLs mais requisitadas
```bash
awk '{ print $7 }' acesso.log | sort | uniq -c | sort -rn
```

### 6. Frequência de palavras em um texto
```bash
cat > texto.txt <<'EOF'
O Linux é livre. O shell é poderoso, e o Bash é o shell mais usado.
EOF
tr -cs '[:alpha:]' '\n' < texto.txt | tr '[:upper:]' '[:lower:]' | sort | uniq -c | sort -rn | head
```
O primeiro `tr` troca tudo que não é letra por quebras de linha, produzindo uma palavra por linha.

### 7. Remover comentários e linhas vazias de uma configuração
```bash
grep -Ev '^[[:space:]]*(#|$)' /etc/fstab
```

### 8. Extrair e-mails de um texto
```bash
grep -Eo '[[:alnum:]._-]+@[[:alnum:].-]+\.[a-z]{2,}' arquivo | sort -u
```

### 9. Renomear extensões em lote (sem `rename`)
```bash
touch a.jpeg b.jpeg
for f in *.jpeg; do
  mv -n -- "$f" "${f%.jpeg}.jpg"     # ${f%.jpeg} remove o sufixo
done
ls
```

### 10. Arquivos maiores que 1 MiB, ordenados por tamanho
```bash
find /var/log -type f -size +1M -exec ls -lh {} + 2>/dev/null | sort -k5 -h
```

### 11. Contar linhas de código de projetos `.sh`
```bash
find . -name '*.sh' -print0 | xargs -0 cat | wc -l
```

### 12. Substituição em massa com backup
```bash
grep -rl 'antigo' . 2>/dev/null | xargs -r -d '\n' sed -i.bak 's/antigo/novo/g'
```
> [!warning] Alterações em massa
> Rode primeiro `grep -rl 'antigo' .` para ver **quais** arquivos serão modificados e mantenha os `.bak`.

### 13. Juntar linhas com um separador
```bash
printf 'a\nb\nc\n' | paste -sd, -       # a,b,c
printf 'a\nb\nc\n' | tr '\n' ',' | sed 's/,$/\n/'
```

### 14. Comparar duas listas
```bash
printf 'a\nb\nc\n' | sort > lista1.txt
printf 'b\nc\nd\n' | sort > lista2.txt
comm -12 lista1.txt lista2.txt   # comuns às duas: b c
comm -23 lista1.txt lista2.txt   # só na 1: a
comm -13 lista1.txt lista2.txt   # só na 2: d
```
`comm` exige as entradas **ordenadas**.

### 15. Conversão de CSV simples para tabela alinhada
```bash
printf 'nome,idade\nAna,31\nBruno,25\n' | column -s, -t
```

## Armadilhas comuns
- **Parsear a saída de `ls`:** use globbing (`for f in *`) ou `find`.
- **Esquecer de ordenar** antes de `uniq` ou `comm`.
- **Campos errados em logs com espaços** dentro de aspas (por exemplo, o *user agent*): `awk` por espaços fica impreciso.
- **Locale e ordenação:** defina `LC_ALL=C` para ordenação previsível em scripts.
- **Pipelines gigantes e ilegíveis:** quebre em etapas com variáveis intermediárias ou funções, comente cada linha com `\` e `|` no início.

## Exercícios

1. Descubra o código de status mais frequente no `acesso.log`.
2. Liste os IPs que receberam pelo menos um erro 4xx/5xx, sem repetições.
3. Calcule o total de bytes das respostas com status 200.
4. Mostre quantas requisições cada URL recebeu, da mais para a menos acessada.

> [!tip]- Gabarito
> 1. `awk '{print $9}' acesso.log | sort | uniq -c | sort -rn | head -n 1`
> 2. `awk '$9 >= 400 {print $1}' acesso.log | sort -u`
> 3. `awk '$9 == 200 {s += $10} END {print s}' acesso.log`
> 4. `awk '{print $7}' acesso.log | sort | uniq -c | sort -rn`

## Veja também
- [[grep - Linux Shell Bash]]
- [[sed - Linux Shell Bash]]
- [[awk - Linux Shell Bash]]
- [[find]]
- [[xargs]]
- [[MOC 03 - Processamento de Texto]]
