---
titulo: "grep - Linux Shell Bash"
aliases: []
tags:
  - "linuxshellbash"
  - "texto"
tipo: "ferramenta"
nivel: "iniciante"
relacionados:
  - "[[Expressões regulares BRE e ERE]]"
  - "[[find]]"
  - "[[MOC 03 - Processamento de Texto]]"
---

# grep - Linux Shell Bash

## Objetivo
Buscar padrões em arquivos e fluxos de texto, controlando o formato e o contexto da saída.

## Conceito
`grep` (*global regular expression print*) imprime as **linhas** que casam com um padrão. Por padrão, usa **BRE**; com `-E`, **ERE**; com `-F`, texto **fixo** (sem regex); com `-P`, PCRE (GNU). Veja [[Expressões regulares BRE e ERE]].

### Código de saída
| Código | Significado |
|---|---|
| `0` | Pelo menos uma linha casou |
| `1` | Nenhuma linha casou |
| `2` | Erro (arquivo inexistente, regex inválida…) |

Isso o torna ideal em condicionais: `if grep -q padrão arquivo; then ...`.

## Sintaxe / Exemplos comentados

```bash
mkdir -p /tmp/lab-linux/texto && cd /tmp/lab-linux/texto || exit 1
cat > app.log <<'EOF'
2026-11-18 10:00:01 INFO  iniciando serviço
2026-11-18 10:00:05 WARN  disco com 85% de uso
2026-11-18 10:01:12 ERROR falha ao conectar ao banco
2026-11-18 10:01:13 INFO  nova tentativa
2026-11-18 10:02:40 ERROR timeout na requisição /api/v1
2026-11-18 10:03:00 INFO  encerrando
EOF

grep ERROR app.log              # linhas com ERROR
grep -i error app.log           # -i ignora maiúsculas/minúsculas
grep -v INFO app.log            # -v inverte: linhas SEM INFO
grep -n ERROR app.log           # -n mostra o número da linha
grep -c ERROR app.log           # -c conta as linhas que casam
grep -w WARN app.log            # -w palavra inteira
grep -x 'x' arquivo             # -x linha inteira igual ao padrão
grep -o '[0-9]\+%' app.log      # -o só o trecho casado: 85%
grep -E 'ERROR|WARN' app.log    # alternância (ERE)
grep -F '/api/v1' app.log       # -F texto literal (sem interpretar '.' ou '/')
grep -e ERROR -e WARN app.log   # vários padrões
grep -f padroes.txt app.log     # padrões lidos de um arquivo

# Contexto
grep -A 1 ERROR app.log         # 1 linha DEPOIS (After)
grep -B 1 ERROR app.log         # 1 linha ANTES (Before)
grep -C 1 ERROR app.log         # 1 linha de cada lado (Context)

# Vários arquivos e diretórios
grep -r 'ERROR' /tmp/lab-linux                      # recursivo
grep -rn --include='*.log' ERROR /tmp/lab-linux     # só arquivos .log
grep -rl ERROR /tmp/lab-linux                       # só os nomes dos arquivos
grep -rL ERROR /tmp/lab-linux                       # arquivos SEM correspondência
grep -r --exclude-dir=.git 'TODO' .                 # ignora um diretório
grep -H padrão arquivo                              # força mostrar o nome do arquivo
grep -h padrão a.txt b.txt                          # oculta o nome

# Uso em scripts
if grep -q 'ERROR' app.log; then      # -q: silencioso, só o código de saída
  echo "há erros no log"
fi
grep -s padrão arquivo_que_pode_nao_existir   # -s suprime mensagens de erro de arquivos
```

> [!example] Receitas rápidas
> ```bash
> grep -v '^#' /etc/fstab | grep -v '^$'       # remove comentários e linhas vazias
> ps aux | grep '[s]shd'                       # evita casar com o próprio grep
> grep -oE '[0-9]{1,3}(\.[0-9]{1,3}){3}' arquivo | sort -u   # lista de IPs
> ```

## Armadilhas comuns
- **Aspas ausentes:** o shell pode expandir o padrão antes do `grep`.
- **Padrão que começa com `-`:** use `grep -e '-x' arquivo` ou `grep -- '-x' arquivo`.
- **`grep -r` sem diretório:** em algumas versões lê o stdin e "trava"; informe `.` explicitamente.
- **`-c` conta linhas, não ocorrências:** para contar ocorrências use `grep -o padrão | wc -l`.
- **Arquivos binários:** `grep` informa "Binary file matches"; use `-a` para tratá-los como texto.
- **`egrep` e `fgrep` são obsoletos:** use `grep -E` e `grep -F`.
- **`-P` não é portátil:** não existe em BSD/macOS ou em todas as builds do GNU grep.
- **Com `set -e` ou `pipefail`:** `grep` sem correspondência retorna 1, o que pode ser interpretado como falha.

## Exercícios

1. Mostre as linhas de erro com um contexto de uma linha antes e depois.
2. Conte quantas linhas **não** são `INFO`.
3. Liste os arquivos de um diretório que contêm a palavra `TODO`.
4. Como testar em um `if` se um padrão existe sem imprimir nada?

> [!tip]- Gabarito
> 1. `grep -C 1 ERROR app.log`.
> 2. `grep -vc INFO app.log`.
> 3. `grep -rl TODO diretório/`.
> 4. `if grep -q padrão arquivo; then ...; fi`.

## Veja também
- [[Expressões regulares BRE e ERE]]
- [[sed - Linux Shell Bash]]
- [[find]]
- [[Receitas de texto]]
- [[MOC 03 - Processamento de Texto]]
- [[grep]]
