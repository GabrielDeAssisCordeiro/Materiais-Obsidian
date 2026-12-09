---
titulo: "Projeto 04 - Analisador de logs"
aliases:
  - "Projeto 4 - Analisador de logs"
tags:
  - "linuxshellbash"
  - "logs"
  - "texto"
  - "scripting"
tipo: "projeto"
nivel: "intermediario"
relacionados:
  - "[[awk - Linux Shell Bash]]"
  - "[[Logs do sistema]]"
  - "[[MOC 08 - Projetos]]"
  - "[[cut sort e uniq]]"
  - "[[Receitas de texto]]"
---

# Projeto 04 - Analisador de logs

## Objetivo
Criar um analisador de logs de acesso web (formato *Common/Combined Log Format*) que produz um relatório com totais, distribuição de status HTTP, principais IPs e URLs, erros e tráfego por hora.

## Conceito
O formato comum de um log de acesso é:

```text
IP ident usuário [data fuso] "MÉTODO URL PROTOCOLO" status bytes
192.168.0.10 - - [18/Nov/2026:10:00:01 -0300] "GET /index.html HTTP/1.1" 200 1500
```

Considerando a separação por espaços, os campos são: `$1` IP, `$4` data, `$6` método (com aspas), `$7` URL, `$9` status e `$10` bytes. O script combina [[awk - Linux Shell Bash]], [[cut sort e uniq]] e [[Pipes - Linux Shell Bash]], aceita **vários arquivos**, arquivos `.gz` e **stdin**, e descarta linhas malformadas (menos de 10 campos).

Conceitos usados: [[getopts]], [[trap e limpeza]], [[Receitas de texto]], [[Códigos de saída]].

## Sintaxe / Exemplos comentados

### Passo 1: dados de teste
```bash
mkdir -p /tmp/lab-linux/projeto4 && cd /tmp/lab-linux/projeto4 || exit 1
cat > acesso.log <<'EOF'
192.168.0.10 - - [18/Nov/2026:10:00:01 -0300] "GET /index.html HTTP/1.1" 200 1500
192.168.0.11 - - [18/Nov/2026:10:00:03 -0300] "GET /api/users HTTP/1.1" 200 320
192.168.0.10 - - [18/Nov/2026:10:00:07 -0300] "POST /api/login HTTP/1.1" 401 90
10.0.0.5 - - [18/Nov/2026:10:01:10 -0300] "GET /index.html HTTP/1.1" 200 1500
192.168.0.10 - - [18/Nov/2026:10:01:12 -0300] "GET /missing HTTP/1.1" 404 120
10.0.0.5 - - [18/Nov/2026:10:02:00 -0300] "GET /api/users HTTP/1.1" 500 45
192.168.0.11 - - [18/Nov/2026:11:02:30 -0300] "GET /index.html HTTP/1.1" 200 1500
10.0.0.5 - - [18/Nov/2026:11:03:00 -0300] "GET /api/users HTTP/1.1" 500 45
192.168.0.12 - - [18/Nov/2026:11:05:00 -0300] "GET /index.html HTTP/1.1" 304 -
linha malformada que deve ser ignorada
EOF
gzip -k acesso.log
```

### Passo 2: o script
Salve como `analisa_log.sh`.

```bash
#!/usr/bin/env bash
# arquivo: analisa_log.sh
# Relatório de logs de acesso (Common/Combined Log Format).
set -euo pipefail

readonly SCRIPT_NAME=${0##*/}
TOP=5

usage() {
  cat <<EOF
Uso: $SCRIPT_NAME [-n TOP] [ARQUIVO...]
  -n TOP   quantos itens mostrar nos rankings (padrão: 5)
  Aceita arquivos de texto e .gz; sem argumentos (ou com "-") lê do stdin.
EOF
}

die() { printf '%s: erro: %s\n' "$SCRIPT_NAME" "$1" >&2; exit "${2:-1}"; }

while getopts ':n:h' opt; do
  case $opt in
    n)  TOP=$OPTARG ;;
    h)  usage; exit 0 ;;
    :)  die "a opção -$OPTARG requer um argumento" 64 ;;
    \?) die "opção inválida: -$OPTARG" 64 ;;
  esac
done
shift $((OPTIND - 1))
[[ $TOP =~ ^[1-9][0-9]*$ ]] || die "TOP deve ser um inteiro positivo" 64

(( $# > 0 )) || set -- -

tmp=$(mktemp)
trap 'rm -f -- "$tmp"' EXIT

# Junta todas as entradas em um único arquivo temporário (e descompacta .gz)
for arq in "$@"; do
  if [[ $arq == - ]]; then
    cat
  elif [[ ! -r $arq ]]; then
    die "não consigo ler: $arq" 66
  elif [[ $arq == *.gz ]]; then
    gzip -dc -- "$arq"
  else
    cat -- "$arq"
  fi
done > "$tmp"

# Mantém somente linhas com pelo menos 10 campos (descarta malformadas)
validas=$(mktemp)
trap 'rm -f -- "$tmp" "$validas"' EXIT
awk 'NF >= 10' "$tmp" > "$validas"

total_lidas=$(wc -l < "$tmp")
total=$(wc -l < "$validas")
(( total > 0 )) || die "nenhuma linha válida encontrada" 65

echo "===== RELATÓRIO DE ACESSO ====="
printf 'Linhas lidas:      %d\n' "$total_lidas"
printf 'Linhas válidas:    %d\n' "$total"
printf 'Linhas ignoradas:  %d\n' $((total_lidas - total))
awk '$10 ~ /^[0-9]+$/ { s += $10 } END { printf "Bytes enviados:    %d (%.2f KiB)\n", s, s / 1024 }' "$validas"
echo

echo "--- Status HTTP por classe ---"
awk '{ classe = substr($9, 1, 1) "xx"; n[classe]++ }
     END { for (c in n) printf "%-4s %6d\n", c, n[c] }' "$validas" | sort
echo

echo "--- Top $TOP IPs ---"
awk '{ print $1 }' "$validas" | sort | uniq -c | sort -rn | head -n "$TOP"
echo

echo "--- Top $TOP URLs ---"
awk '{ print $7 }' "$validas" | sort | uniq -c | sort -rn | head -n "$TOP"
echo

echo "--- URLs com erro 5xx ---"
if awk '$9 ~ /^5/ { achou = 1 } END { exit !achou }' "$validas"; then
  awk '$9 ~ /^5/ { print $7 }' "$validas" | sort | uniq -c | sort -rn | head -n "$TOP"
else
  echo "(nenhum)"
fi
echo

echo "--- Requisições por hora ---"
awk '{ split($4, p, ":"); h[p[1] ":" p[2] "h"]++ }
     END { for (k in h) printf "%s %d\n", k, h[k] }' "$validas" | sort
```

### Passo 3: usar
```bash
chmod +x analisa_log.sh
./analisa_log.sh acesso.log                 # um arquivo
./analisa_log.sh -n 3 acesso.log.gz         # arquivo compactado, top 3
./analisa_log.sh acesso.log acesso.log.gz   # vários arquivos juntos
cat acesso.log | ./analisa_log.sh -n 2      # via stdin
./analisa_log.sh /nao/existe; echo "código: $?"   # 66
```

Saída esperada (trecho):
```text
Linhas lidas:      10
Linhas válidas:    9
Linhas ignoradas:  1
--- Status HTTP por classe ---
2xx       4
3xx       1
4xx       2
5xx       2
```

> [!example] Verificando manualmente
> `awk '{print $9}' acesso.log | sort | uniq -c` deve confirmar a distribuição de status do relatório.

> [!tip] Extensões sugeridas
> - Filtrar por intervalo de horário ou por IP (`-i IP`).
> - Saída em CSV/JSON.
> - Detectar IPs com muitos `401`/`404` (possível varredura).
> - Adaptar a outros formatos (`auth.log`, `syslog`; veja [[Logs do sistema]]).

## Armadilhas comuns
- **Campos com espaços entre aspas** (o *user agent* do formato Combined) deslocam colunas **após** o `$10`; as colunas usadas aqui vêm antes e não são afetadas.
- **Bytes `-`** (resposta sem corpo): por isso o filtro `$10 ~ /^[0-9]+$/`.
- **Ordem de `for (k in array)` em awk é indefinida:** use `sort` na saída.
- **Arquivos grandes:** o script lê tudo em arquivos temporários; para logs de GB, processe com `awk` em uma única passada e evite cópias.
- **Fusos e datas:** a contagem por hora usa o texto da data do log, não converte fusos.
- **`set -o pipefail` e `head`:** o `head` pode encerrar o pipeline cedo e causar SIGPIPE (141) em `sort | uniq -c | sort | head`; com poucos dados não aparece, mas pode ocorrer em volumes grandes. Mitigação: capturar a saída antes de truncar ou tratar o status 141.
- **Dois `trap EXIT`:** o segundo substitui o primeiro; por isso o script redefine incluindo os dois arquivos.

## Exercícios

1. Adicione a opção `-s STATUS` para filtrar apenas as requisições com aquele código antes do relatório.
2. Acrescente a seção "Top IPs com 4xx".
3. Mostre o método HTTP mais usado (`GET`, `POST`…).
4. Por que as linhas são filtradas com `NF >= 10`?

> [!tip]- Gabarito
> 1. Após validar, filtre: `awk -v s="$STATUS" '$9 == s' "$validas" > "$filtrada"` e use esse arquivo no restante.
> 2. `awk '$9 ~ /^4/ { print $1 }' "$validas" | sort | uniq -c | sort -rn | head -n "$TOP"`
> 3. `awk '{ gsub(/"/, "", $6); print $6 }' "$validas" | sort | uniq -c | sort -rn | head -n 1`
> 4. Para descartar linhas malformadas que não têm todos os campos usados (IP, data, URL, status, bytes).

## Veja também
- [[awk - Linux Shell Bash]]
- [[cut sort e uniq]]
- [[Receitas de texto]]
- [[Logs do sistema]]
- [[MOC 08 - Projetos]]
