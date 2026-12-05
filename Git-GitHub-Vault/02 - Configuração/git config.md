---
titulo: "git config"
aliases:
  - "git config --global"
  - "Comando git config"
tags:
  - "gitgithub"
  - "configuracao"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[Níveis de configuração]]"
  - "[[Configurar identidade]]"
  - "[[O arquivo .gitconfig]]"
  - "[[Aliases do Git]]"
---
# git config

> [!info] Para que serve
> Lê e grava opções de configuração do Git: identidade, editor, aliases, comportamento de comandos e muito mais.

## Sintaxe
```bash
git config [<nível>] <chave> [<valor>]       # ler ou gravar
git config [<nível>] --list                  # listar tudo
git config [<nível>] --unset <chave>         # remover
git config [<nível>] --edit                  # abrir o arquivo no editor
```
Níveis: `--system`, `--global`, `--local` (padrão dentro de um repositório) e `--worktree`. Veja [[Níveis de configuração]].

## Opções principais
| Opção | O que faz |
|---|---|
| `--global` | Grava em `~/.gitconfig` (vale para o seu usuário) |
| `--local` | Grava em `.git/config` (vale só para o repositório atual) |
| `--system` | Grava na configuração do sistema (todos os usuários) |
| `--list`, `-l` | Lista as opções ativas |
| `--show-origin` | Mostra de qual arquivo vem cada valor |
| `--show-scope` | Mostra o nível (system, global, local) |
| `--get <chave>` | Lê o valor efetivo de uma chave |
| `--get-all <chave>` | Lê todos os valores de uma chave repetida |
| `--unset <chave>` | Remove a chave |
| `--edit`, `-e` | Abre o arquivo de configuração no editor |
| `--type=bool` | Valida/converte o valor (`bool`, `int`, `path`) |

## Exemplos reais
**1. Definir identidade**
```bash
$ git config --global user.name "Ana Souza"
$ git config --global user.email "ana@exemplo.com"
```
(Sem saída: o Git é silencioso quando dá certo.)

**2. Ler um valor**
```bash
$ git config user.name
Ana Souza
```

**3. Listar tudo, com a origem**
```bash
$ git config --list --show-origin
file:/home/ana/.gitconfig	user.name=Ana Souza
file:/home/ana/.gitconfig	user.email=ana@exemplo.com
file:.git/config	core.repositoryformatversion=0
file:.git/config	core.filemode=true
file:.git/config	core.bare=false
```

**4. Mostrar o nível de cada valor**
```bash
$ git config --list --show-scope
global	user.name=Ana Souza
global	user.email=ana@exemplo.com
local	core.repositoryformatversion=0
```

**5. Remover uma chave**
```bash
$ git config --global --unset core.editor
```

**6. Valor só para um projeto**
```bash
$ cd projeto-da-empresa
$ git config user.email "ana@empresa.com.br"     # nível local
```

## Erros comuns
> [!warning] `error: key does not contain a section`
> Você esqueceu a seção. O formato é `secao.chave` (ex.: `user.name`), não apenas `name`.

> [!warning] `fatal: --local can only be used inside a git repository`
> Você usou `--local` (ou rodou `git config` sem nível para gravar) fora de um repositório. Entre em um repositório ou use `--global`.

> [!warning] Aspas esquecidas
> `git config --global user.name Ana Souza` grava só "Ana" e o resto vira erro de argumento. Use aspas quando o valor tiver espaços.

## Dicas
> [!tip] Descubra de onde vem um valor
> Quando algo se comporta de forma inesperada, rode `git config --show-origin --get <chave>`.

> [!tip] Valores booleanos
> Aceitam `true/false`, `yes/no`, `on/off`, `1/0`.

> [!tip] Documentação completa das opções
> `git help config` lista todas as chaves possíveis.

Próximo: [[Níveis de configuração]]

---
⬅️ Voltar ao MOC: [[MOC 02 - Configuração]]
