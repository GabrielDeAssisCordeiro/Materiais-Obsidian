---
titulo: "git init"
aliases:
  - "Inicializar repositório"
tags:
  - "gitgithub"
  - "fluxo-basico"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[git clone]]"
  - "[[git status]]"
  - "[[Anatomia da pasta .git]]"
---
# git init

> [!info] Para que serve
> Transforma uma pasta comum em um **repositório Git**, criando a subpasta oculta `.git`.

## Sintaxe
```bash
git init [-b <branch>] [<diretório>]
```

## Opções principais
| Opção | O que faz |
|---|---|
| `-b <nome>`, `--initial-branch=<nome>` | Define o nome da branch inicial (ex.: `main`) |
| `<diretório>` | Cria a pasta (se não existir) e inicializa lá |
| `--bare` | Cria repositório sem diretório de trabalho (para servidores) |
| `--template=<dir>` | Usa um modelo de conteúdo para `.git` |
| `--object-format=sha256` | Usa SHA-256 em vez de SHA-1 (experimental) |

## Exemplos reais
**1. Em uma pasta existente**
```bash
$ mkdir meu-projeto && cd meu-projeto
$ git init
Initialized empty Git repository in /home/ana/meu-projeto/.git/
```

**2. Criando a pasta e definindo a branch**
```bash
$ git init -b main novo-projeto
Initialized empty Git repository in /home/ana/novo-projeto/.git/
$ cd novo-projeto
$ git status
On branch main

No commits yet

nothing to commit (create/copy files and use "git add" to track)
```

**3. Rodar `git init` de novo é seguro**
```bash
$ git init
Reinitialized existing Git repository in /home/ana/meu-projeto/.git/
```
Nada é apagado; o Git apenas atualiza modelos e configurações.

**4. Repositório "nu" para servidor**
```bash
$ git init --bare servidor.git
Initialized empty Git repository in /home/ana/servidor.git/
```

## Erros comuns
> [!warning] Repositório dentro de repositório
> Rodar `git init` dentro de uma pasta que já está dentro de outro repositório cria um repositório **aninhado**, o que confunde o repositório externo. Antes de iniciar, confira com `git status`: se aparecer `On branch ...`, você já está em um repositório.

> [!warning] `git init` na pasta pessoal
> Fazer `git init` em `~` ou em `C:\Users\voce` faz o Git acompanhar sua pasta inteira. Se isso acontecer, apague a pasta `.git` criada ali (`rm -rf ~/.git`) — confirmando antes que ela foi criada por engano.

> [!warning] Branch `master` em vez de `main`
> Em versões antigas ou sem configuração, a branch inicial é `master`. Use `git init -b main` ou configure `init.defaultBranch` ([[Branch padrão e opções iniciais]]).

## Dicas
> [!tip] Primeiro commit
> Um repositório recém-criado não tem commits. A branch só "existe de verdade" depois do primeiro commit.

> [!tip] Já criou o repositório no GitHub?
> Então prefira [[git clone]]: ele já traz o remoto configurado.

Próximo: [[git clone]]

---
⬅️ Voltar ao MOC: [[MOC 03 - Fluxo Básico]]
