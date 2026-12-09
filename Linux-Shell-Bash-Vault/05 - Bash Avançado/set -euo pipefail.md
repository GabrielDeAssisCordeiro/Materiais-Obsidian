---
titulo: "set -euo pipefail"
aliases: []
tags:
  - "linuxshellbash"
  - "scripting"
tipo: "conceito"
nivel: "avancado"
relacionados:
  - "[[trap e limpeza]]"
  - "[[Códigos de saída]]"
  - "[[Padrões de scripts robustos]]"
  - "[[MOC 05 - Bash Avançado]]"
  - "[[Depuração de scripts]]"
---

# set -euo pipefail

## Objetivo
Entender o que cada opção do "modo estrito" faz, **onde ela falha** e como combiná-la com tratamento explícito de erros.

## Conceito
Três opções do `set` aumentam a rigidez dos scripts:

| Opção | Nome | Efeito |
|---|---|---|
| `set -e` | `errexit` | Encerra o script quando um comando simples retorna status ≠ 0 |
| `set -u` | `nounset` | Trata variável **não definida** como erro |
| `set -o pipefail` | `pipefail` | O status de um pipeline é o do **último** comando com falha (e não só do último comando) |

Comumente escritas juntas: `set -euo pipefail`. `pipefail` é do Bash/Zsh/ksh (incorporado ao POSIX na edição 2024, mas ausente em versões antigas do Dash).

> [!warning] Não é uma rede de segurança completa
> `set -e` tem regras de exceção complexas e **comportamento diferente entre shells e versões**. Use o modo estrito como **camada extra**, e continue verificando erros dos comandos críticos explicitamente.

### Onde `set -e` **não** dispara
- Comando usado como **condição** de `if`, `while`, `until`, ou depois de `!`.
- Qualquer comando de uma lista `&&`/`||` **exceto o último**.
- Dentro de funções ou blocos **chamados em contexto condicional** (`if minha_funcao`, `minha_funcao || ...`): o `-e` fica suspenso lá dentro.
- Substituições de comando em certas posições (`local x=$(falha)`, `export y=$(falha)`).
- Em `$(...)`: por padrão, o subshell **não herda** `-e` (use `shopt -s inherit_errexit` no Bash 4.4+).

## Sintaxe / Exemplos comentados

```bash
#!/usr/bin/env bash
set -euo pipefail

# -u: variável indefinida vira erro
echo "${nao_definida:-padrão}"           # OK: com valor padrão
# echo "$nao_definida"                   # erro: unbound variable

# Argumentos opcionais com -u
nome="${1:-}"                            # vazio se ausente
[[ -n $nome ]] || echo "sem nome"

# Arrays vazios com -u (Bash < 4.4 dava erro)
lista=()
for item in "${lista[@]+"${lista[@]}"}"; do echo "$item"; done   # forma segura em Bash antigo
# Em Bash >= 4.4, "${lista[@]}" já é seguro com array vazio

# -e: falha derruba o script
cp /arquivo/inexistente /tmp 2>/dev/null || echo "falha tratada explicitamente"

# pipefail
false | true; echo "sem pipefail seria 0"   # com pipefail: o script encerra aqui (status 1)
```

### Casos que enganam o `set -e`

```bash
#!/usr/bin/env bash
set -e

# 1. Contexto condicional suspende o -e dentro da função
verificar() {
  false                  # deveria abortar...
  echo "mas continua se chamada em um if"
}
if verificar; then echo "ok"; fi   # imprime as duas mensagens!

# 2. local/declare/export mascaram o status
f() { local x=$(false); echo "chegou aqui"; }
f                                  # o status de "local" (0) substitui o do comando
g() { local x; x=$(false); echo "não chega"; }   # forma correta: declara e atribui separado

# 3. Aritmética que avalia como zero
i=0
# ((i++))                          # retorna status 1 quando o valor anterior é 0 → aborta com -e
i=$((i + 1))                       # forma segura
((++i))                            # também segura (resultado ≠ 0)

# 4. Listas && e ||
false && echo "x"                  # NÃO aborta: é a parte não final de uma lista
echo "continua"
```

### SIGPIPE e `pipefail`
```bash
set -o pipefail
yes | head -n 1                    # "yes" recebe SIGPIPE → pipeline retorna 141
echo "status: $?"                  # 141: falso positivo de erro
# Evite o padrão   comando_longo | grep -q padrão   com pipefail:
# o grep -q sai cedo e o produtor pode retornar 141.
```
Alternativas: capturar a saída em variável (`out=$(cmd)`; `grep -q x <<< "$out"`), ou tratar o status 141 explicitamente.

### Tratando falhas conscientemente
```bash
# Permitir que um comando falhe
grep -q padrão arquivo || true              # ignora o status
if ! comando; then echo "falhou" >&2; exit 1; fi

# Guardar o status sem abortar
set +e; comando; rc=$?; set -e
comando && rc=0 || rc=$?                    # forma compacta

# Mensagem útil ao abortar (ver [[trap e limpeza]])
trap 'echo "erro na linha $LINENO" >&2' ERR
```

> [!example] Esqueleto sugerido
> ```bash
> #!/usr/bin/env bash
> set -euo pipefail
> shopt -s inherit_errexit 2>/dev/null || true   # Bash 4.4+: -e dentro de $(...)
> trap 'echo "erro na linha $LINENO" >&2' ERR
> ```

> [!tip] Sobre `IFS=$'\n\t'`
> Alguns guias recomendam também redefinir `IFS`. Isso muda a divisão de palavras e pode **quebrar** código que depende dos espaços; só use se entender o impacto. A defesa correta é **colocar aspas** nas expansões.

## Armadilhas comuns
- **Confiar cegamente no `-e`:** ele não cobre `if`, `&&`/`||`, funções em contexto condicional nem `local x=$(...)`.
- **`-u` com `$1`, `$@` ou variáveis opcionais:** use `${1:-}`.
- **`pipefail` e SIGPIPE (141)** em pipelines que terminam cedo (`head`, `grep -q`).
- **`grep`, `diff`, `test`** retornam 1 sem ser erro de verdade; trate-os (`|| true`, `if`).
- **`((contador++))` em zero** aborta com `-e`.
- **Uso em shells interativos:** `set -e` no terminal fecha a sessão no primeiro erro.
- **`source` de scripts:** se o script de origem ativa `-e`/`-u`, o shell que o carregou herda.
- **Portabilidade:** `pipefail` pode não existir em `sh` antigos; `inherit_errexit` exige Bash 4.4+.

## Exercícios

1. Escreva um trecho que aborte se `$1` não for informado, usando `-u`.
2. Por que `local x=$(false)` não derruba um script com `set -e`?
3. Qual é o problema de `comando | grep -q x` com `pipefail`?
4. Como permitir que `grep` não encontre nada sem abortar o script?

> [!tip]- Gabarito
> 1. `set -u; arq=$1` (erro "unbound variable" se faltar) ou, melhor, `arq=${1:?uso: $0 arquivo}`.
> 2. O status de `local` (0) sobrescreve o de `$(false)`; declare e atribua em linhas separadas.
> 3. O `grep -q` encerra cedo e o produtor pode receber SIGPIPE (141), fazendo o pipeline falhar.
> 4. `grep padrão arq || true` ou `if grep -q ...; then ...; fi`.

## Veja também
- [[trap e limpeza]]
- [[Códigos de saída]]
- [[Padrões de scripts robustos]]
- [[Depuração de scripts]]
- [[MOC 05 - Bash Avançado]]
