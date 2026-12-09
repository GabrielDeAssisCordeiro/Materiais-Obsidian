---
titulo: "shellcheck"
aliases: []
tags:
  - "linuxshellbash"
  - "scripting"
  - "boas-praticas"
tipo: "ferramenta"
nivel: "intermediario"
relacionados:
  - "[[Depuração de scripts]]"
  - "[[Guia de estilo]]"
  - "[[MOC 05 - Bash Avançado]]"
  - "[[Portabilidade de scripts]]"
  - "[[Segurança em scripts]]"
---

# shellcheck

## Objetivo
Usar o `shellcheck`, analisador estático de scripts shell, para detectar erros de aspas, portabilidade e más práticas antes de executar.

## Conceito
O **ShellCheck** é um *linter* que lê o script (sem executá-lo) e emite avisos com códigos do tipo `SC2086`. Cada código tem uma página de explicação na wiki do projeto (`https://www.shellcheck.net/wiki/SC2086`).

- Reconhece o dialeto pelo **shebang** (`bash`, `sh`, `dash`, `ksh`) ou pela diretiva `# shellcheck shell=bash`.
- Níveis de gravidade: `error`, `warning`, `info`, `style`.
- Disponível como pacote `shellcheck` nas principais distribuições (`apt`, `dnf`, `pacman`), em um serviço web (shellcheck.net) e em integrações de editores (VS Code, Vim, etc.) e CI.

> [!tip] Instalação
> Debian/Ubuntu: `sudo apt install shellcheck` · Fedora: `sudo dnf install ShellCheck` · Arch: `sudo pacman -S shellcheck`. (O nome do pacote varia entre distribuições.) Veja [[MOC 06 - Administração]].

## Sintaxe / Exemplos comentados

```bash
mkdir -p /tmp/lab-linux/lint && cd /tmp/lab-linux/lint || exit 1

cat > ruim.sh <<'EOF'
#!/bin/bash
arquivo=$1
for f in $(ls $arquivo); do
  cd $f
  rm *.tmp
  echo $f
done
read linha
conteudo=`cat $arquivo`
[ $linha == "sim" ] && echo ok
EOF

shellcheck ruim.sh                    # análise padrão
shellcheck -s bash ruim.sh            # força o dialeto
shellcheck -f gcc ruim.sh             # formato "arquivo:linha:coluna" (para editores/CI)
shellcheck -S warning ruim.sh         # só mostra warning ou pior
shellcheck -e SC2034 ruim.sh          # ignora um código
shellcheck -x principal.sh            # segue arquivos carregados com `source`
```

### Alguns avisos clássicos
| Código | Problema | Correção |
|---|---|---|
| SC2086 | Variável **sem aspas** (divisão de palavras/globbing) | `"$var"` |
| SC2046 | `$(...)` sem aspas | `"$(cmd)"` |
| SC2012 | Uso de `ls` para listar arquivos | globbing ou `find` |
| SC2164 | `cd` sem tratar falha | `cd dir \|\| exit 1` |
| SC2162 | `read` sem `-r` | `read -r` |
| SC2006 | Crases (`` `...` ``) | `$(...)` |
| SC2155 | `local x=$(cmd)` mascara o status | declare e atribua separadamente |
| SC2034 | Variável atribuída e não usada | remover ou exportar |
| SC2181 | Teste de `$?` indireto | `if comando; then` |
| SC2039 / SC3xxx | Recursos não POSIX em `#!/bin/sh` | usar `bash` ou remover o recurso |
| SC2128 | Array usado sem índice | `"${arr[@]}"` |
| SC2068 | `$@` sem aspas | `"$@"` |

### Versão corrigida do exemplo
```bash
#!/usr/bin/env bash
arquivo=${1:?uso: $0 arquivo}
shopt -s nullglob
for f in "$arquivo"/*/; do
  cd -- "$f" || exit 1
  rm -f -- ./*.tmp
  printf '%s\n' "$f"
  cd .. || exit 1
done
read -r linha
conteudo=$(cat -- "$arquivo")
[[ $linha == "sim" ]] && echo ok
```

### Diretivas no código
```bash
# shellcheck shell=bash                    (no topo, se não houver shebang)

# shellcheck disable=SC2086                (só para o próximo comando)
rm $arquivos_sem_aspas_de_proposito

# shellcheck source=lib/funcoes.sh         (indica onde está o arquivo carregado)
source "$DIR/lib/funcoes.sh"
```
Use `disable` apenas quando entender o aviso e tiver uma boa razão; comente o motivo.

### Integração
```bash
# Pré-commit simples (arquivo .git/hooks/pre-commit)
git diff --cached --name-only --diff-filter=ACM -z -- '*.sh' | xargs -0 -r shellcheck

# Em CI: falhar a pipeline se houver avisos
find . -name '*.sh' -print0 | xargs -0 shellcheck -S warning
```

> [!example] Ferramentas complementares
> - **`shfmt`:** formata scripts (indentação e estilo consistentes).
> - **`checkbashisms`:** aponta "bashismos" em scripts `#!/bin/sh` ([[Portabilidade de scripts]]).
> - **`bats`:** framework de testes para scripts Bash.

## Armadilhas comuns
- **Silenciar avisos em massa** (`disable=all`) sem entender: apaga o benefício da ferramenta.
- **Ignorar o shebang:** com `#!/bin/sh`, o ShellCheck avisa sobre recursos do Bash que falham em Dash.
- **Falsos positivos:** raros, mas existem (por exemplo, variáveis definidas em arquivos carregados dinamicamente); use `source=` ou `disable` com comentário.
- **Confiar só no linter:** ele **não executa** o script nem verifica a lógica; combine com testes e [[Depuração de scripts]].
- **Versões diferentes** emitem códigos ligeiramente diferentes; fixe a versão no CI.
- **Sem acesso à rede ou ao pacote:** use o serviço web como alternativa (não envie scripts com segredos).

## Exercícios

1. Execute o `shellcheck` em um script seu e corrija todos os avisos `SC2086`.
2. O que significa `SC2164` e como corrigi-lo?
3. Como indicar ao `shellcheck` que o script é Bash se não houver shebang?
4. Por que `local x=$(cmd)` gera aviso (SC2155)?

> [!tip]- Gabarito
> 1. Coloque aspas duplas em expansões de variáveis (`"$var"`).
> 2. `cd` sem tratar falha; use `cd dir || exit 1` (ou `cd dir && ...`).
> 3. `# shellcheck shell=bash` na primeira linha do arquivo ou `shellcheck -s bash`.
> 4. Porque o status de `local` (0) mascara o de `cmd`; declare e atribua separado.

## Veja também
- [[Depuração de scripts]]
- [[Guia de estilo]]
- [[Portabilidade de scripts]]
- [[Segurança em scripts]]
- [[MOC 05 - Bash Avançado]]
