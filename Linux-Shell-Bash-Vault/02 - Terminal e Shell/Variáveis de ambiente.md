---
titulo: "Variáveis de ambiente"
aliases: []
tags:
  - "linuxshellbash"
  - "scripting"
  - "terminal"
tipo: "conceito"
nivel: "iniciante"
relacionados:
  - "[[PATH e execução de comandos]]"
  - "[[Arquivos de inicialização]]"
  - "[[MOC 02 - Terminal e Shell]]"
  - "[[Aliases - Linux Shell Bash]]"
  - "[[MOC 04 - Bash Fundamentos]]"
---

# Variáveis de ambiente

## Objetivo
Criar, exportar e consultar variáveis, distinguindo **variáveis de shell** de **variáveis de ambiente**.

## Conceito
- **Variável de shell:** existe apenas no shell atual.
- **Variável de ambiente:** variável **exportada** (`export`), herdada pelos **processos filhos**.
- Um processo filho recebe uma **cópia**; alterá-la não afeta o pai.

Variáveis comuns:

| Variável | Conteúdo |
|---|---|
| `HOME` | Diretório pessoal |
| `USER` | Nome do usuário (`LOGNAME` também) |
| `PATH` | Onde procurar executáveis |
| `PWD` / `OLDPWD` | Diretório atual / anterior |
| `SHELL` | Shell de login |
| `LANG`, `LC_*` | Idioma e localização |
| `EDITOR`, `VISUAL` | Editor padrão |
| `TERM` | Tipo de terminal |
| `PS1` | Aparência do prompt (Bash) |

## Sintaxe / Exemplos comentados

```bash
# Definindo (sem espaços ao redor do =)
nome="Ana"
echo "Olá, $nome"            # use $ para ler; aspas protegem espaços
echo "Olá, ${nome}!"         # chaves evitam ambiguidade (${nome}s)

# Exportando para os filhos
export PROJETO="linux"
bash -c 'echo "no filho: $PROJETO"'     # vê a variável
nome2="só do shell"
bash -c 'echo "no filho: [$nome2]"'     # vazio: não foi exportada

# Exportar na própria definição
export EDITOR=nano

# Valor apenas para UM comando
LANG=C sort arquivo.txt                 # LANG=C só durante este sort
TZ=UTC date                             # data em UTC

# Consultando
printenv HOME                           # uma variável de ambiente
printenv | head                         # todas as exportadas (igual a env)
env | grep '^HOME='
set | head                              # variáveis e funções do shell (inclui não exportadas)

# Removendo
unset nome
unset -v PROJETO                        # -v: só variável

# Somente leitura
readonly CONST="fixo"
```

### Variáveis especiais do shell
```bash
echo "$$"        # PID do shell
echo "$?"        # código de saída do último comando
echo "$!"        # PID do último job em segundo plano
echo "$0"        # nome do shell/script
echo "$#"        # nº de argumentos (em scripts)
```

> [!example] O filho não altera o pai
> ```bash
> X=1; export X
> bash -c 'X=2; echo "filho: $X"'
> echo "pai: $X"        # continua 1
> ```

> [!tip] Distinção de maiúsculas
> Por convenção, variáveis de ambiente usam MAIÚSCULAS; variáveis locais de scripts usam minúsculas, evitando colisões com variáveis do sistema.

## Armadilhas comuns
- **Espaços ao redor do `=`:** `x = 1` executa um comando chamado `x`; o correto é `x=1`.
- **Esquecer aspas:** `echo $x` com espaços ou `*` no valor sofre divisão e globbing.
- **Achar que `export` persiste após fechar o terminal:** a persistência exige gravar em um arquivo de inicialização ([[Arquivos de inicialização]]).
- **Segredos em variáveis exportadas:** são visíveis a todos os filhos e, em alguns casos, em `/proc/PID/environ` (acessível ao dono e ao root).
- **Zsh:** em arrays e divisão de palavras o comportamento difere do Bash.

## Exercícios

1. Defina `CURSO="Bash"` sem exportar e confira que um `bash -c` não a enxerga; depois exporte e repita.
2. Execute `date` em UTC sem alterar o fuso do shell.
3. Qual é a diferença entre `env` e `set`?
4. Por que `x = 5` dá erro?

> [!tip]- Gabarito
> 1. `CURSO="Bash"; bash -c 'echo [$CURSO]'` imprime vazio; `export CURSO; bash -c 'echo [$CURSO]'` imprime `[Bash]`.
> 2. `TZ=UTC date`.
> 3. `env` mostra apenas variáveis exportadas; `set` mostra todas as variáveis e funções do shell.
> 4. O shell tenta executar o comando `x` com os argumentos `=` e `5`.

## Veja também
- [[PATH e execução de comandos]]
- [[Arquivos de inicialização]]
- [[Aliases - Linux Shell Bash]]
- [[MOC 04 - Bash Fundamentos]]
- [[MOC 02 - Terminal e Shell]]
