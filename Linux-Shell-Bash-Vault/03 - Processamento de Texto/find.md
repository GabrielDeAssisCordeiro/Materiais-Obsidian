---
titulo: "find"
aliases: []
tags:
  - "linuxshellbash"
  - "texto"
tipo: "ferramenta"
nivel: "intermediario"
relacionados:
  - "[[xargs]]"
  - "[[grep - Linux Shell Bash]]"
  - "[[MOC 03 - Processamento de Texto]]"
---

# find

## Objetivo
Localizar arquivos e diretórios por nome, tipo, tamanho, data e permissões, e executar ações sobre os resultados.

## Conceito
`find` percorre uma árvore de diretórios e avalia, para cada item, uma **expressão** composta de **testes** (filtros), **operadores** e **ações**.

```text
find [onde procurar] [testes e operadores] [ação]
```

Sem ação, o padrão é `-print`.

### Testes principais
| Teste | Significado |
|---|---|
| `-name 'padrão'` | Nome (globbing; **entre aspas**); `-iname` ignora a caixa |
| `-type f/d/l` | Arquivo / diretório / link simbólico |
| `-size +10M` / `-size -1k` | Maior que 10 MiB / menor que 1 KiB (`c` bytes, `k`, `M`, `G`) |
| `-mtime -7` / `+30` / `0` | Modificado há menos de 7 dias / mais de 30 / hoje (últimas 24h) |
| `-mmin -60` | Modificado há menos de 60 minutos |
| `-newer ref` | Mais novo que o arquivo `ref` |
| `-user ana`, `-group dev` | Dono / grupo |
| `-perm 644` / `-perm -u+x` | Permissão exata / com o bit presente |
| `-empty` | Arquivo ou diretório vazio |
| `-maxdepth N`, `-mindepth N` | Limita a profundidade |
| `-regex` | Casa o caminho completo com regex |

### Operadores
`-a` (E, implícito), `-o` (OU), `!` (NÃO) e parênteses `\( ... \)` (escapados para o shell).

### Ações
`-print`, `-ls`, `-print0`, `-exec comando {} \;`, `-exec comando {} +`, `-delete`, `-prune`.

## Sintaxe / Exemplos comentados

```bash
mkdir -p /tmp/lab-linux/busca/{docs,src,tmp} && cd /tmp/lab-linux/busca || exit 1
touch docs/leia-me.txt docs/notas.md src/main.sh src/util.sh tmp/lixo.log
echo "conteudo" > src/dados.txt

find . -name '*.sh'                      # por nome
find . -iname '*.TXT'                    # ignora a caixa
find . -type f                           # só arquivos
find . -type d                           # só diretórios
find . -maxdepth 1 -type f               # só o primeiro nível
find . -type f -size +0                  # não vazios
find . -type f -mmin -5                  # modificados nos últimos 5 minutos
find . -empty                            # vazios

# Combinando condições
find . -type f \( -name '*.sh' -o -name '*.md' \)    # .sh OU .md
find . -type f ! -name '*.log'                       # NÃO .log

# Podando diretórios (-prune)
find . -path ./tmp -prune -o -type f -print          # ignora ./tmp

# Ações
find . -name '*.sh' -exec chmod +x {} \;             # um comando por arquivo
find . -name '*.sh' -exec chmod +x {} +              # vários arquivos por chamada (mais rápido)
find . -type f -name '*.txt' -exec grep -l 'conteudo' {} +   # onde está o conteúdo
find . -name '*.log' -print0 | xargs -0 ls -l        # nomes seguros com espaços

# Limpeza (teste primeiro com -print!)
find /tmp/lab-linux/busca -name '*.log' -mtime +7 -print
find /tmp/lab-linux/busca -name '*.log' -mtime +7 -delete
```

> [!warning] `-delete` e `-exec rm`
> Sempre execute o mesmo comando com `-print` antes de trocar por `-delete`. O `-delete` deve vir **depois** dos testes; se colocado antes (ex.: `find . -delete -name x`), apaga tudo. Evite rodar em `/`, `~` ou diretórios não conferidos.

> [!example] Maiores arquivos de um diretório
> ```bash
> find /etc -type f -size +10k -exec ls -lh {} + 2>/dev/null | sort -k5 -h | tail -n 5
> ```

### `-exec ... \;` versus `-exec ... +`
- `\;` executa o comando **uma vez por arquivo** (`{}` é um nome).
- `+` junta **vários nomes** em cada execução (como `xargs`) e é mais eficiente, mas `{}` deve ser o último argumento antes do `+`.

## Armadilhas comuns
- **`-name *.txt` sem aspas:** o shell expande o padrão antes do `find`. Use `-name '*.txt'`.
- **Ordem dos testes e `-maxdepth`:** o GNU avisa se `-maxdepth` vier depois de outros testes; coloque-o logo após o caminho.
- **`-mtime +1`** significa "mais de **2** dias" (os dias são arredondados para baixo); use `-mmin` para precisão.
- **`-o` sem parênteses:** a precedência surpreende; agrupe com `\( \)`.
- **Mensagens "Permission denied":** redirecione `2>/dev/null` ou limite o caminho.
- **Nomes com espaços ou quebras de linha:** use `-print0 | xargs -0` ou `-exec`.
- **`-regex` casa o caminho inteiro** (`./dir/arquivo`), não apenas o nome.
- **Portabilidade:** `-maxdepth`, `-print0`, `-delete`, `-regex` e `-iname` são extensões comuns (GNU/BSD), mas não POSIX estrito.

## Exercícios

1. Liste todos os arquivos `.sh` do laboratório.
2. Encontre arquivos modificados nas últimas 24 horas.
3. Liste arquivos `.md` **ou** `.txt` somente no primeiro nível.
4. Qual é a diferença entre `-exec ... \;` e `-exec ... +`?

> [!tip]- Gabarito
> 1. `find /tmp/lab-linux -name '*.sh'`
> 2. `find /tmp/lab-linux -type f -mtime 0` (ou `-mmin -1440`).
> 3. `find . -maxdepth 1 -type f \( -name '*.md' -o -name '*.txt' \)`
> 4. `\;` roda o comando para cada arquivo; `+` agrupa vários arquivos em poucas execuções.

## Veja também
- [[xargs]]
- [[grep - Linux Shell Bash]]
- [[Globbing]]
- [[Permissões de arquivos - Linux Shell Bash]]
- [[MOC 03 - Processamento de Texto]]
