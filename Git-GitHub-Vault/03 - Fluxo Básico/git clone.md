---
titulo: "git clone"
aliases:
  - "Clonar repositório"
tags:
  - "gitgithub"
  - "fluxo-basico"
  - "remoto"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[git init]]"
  - "[[Repositório local e remoto]]"
  - "[[MOC 07 - Repositórios Remotos]]"
---
# git clone

> [!info] Para que serve
> Copia um repositório remoto **inteiro** (todos os commits, branches e tags) para o seu computador e já configura o remoto `origin`.

## Sintaxe
```bash
git clone [<opções>] <url> [<diretório>]
```

## Opções principais
| Opção | O que faz |
|---|---|
| `<diretório>` | Nome da pasta de destino (padrão: nome do repositório) |
| `-b <branch>`, `--branch` | Faz checkout de uma branch específica |
| `--depth <n>` | Clone **raso**: só os últimos `n` commits |
| `--single-branch` | Baixa apenas uma branch |
| `--recurse-submodules` | Clona também os submódulos |
| `--filter=blob:none` | Clone parcial: baixa arquivos sob demanda |
| `-o <nome>` | Usa outro nome no lugar de `origin` |
| `--bare` / `--mirror` | Cópia sem diretório de trabalho / espelho completo |

## Formatos de URL
| Protocolo | Exemplo |
|---|---|
| HTTPS | `https://github.com/usuario/repo.git` |
| SSH | `git@github.com:usuario/repo.git` |
| Caminho local | `/caminho/para/repo` |

## Exemplos reais
**1. Clone simples**
```bash
$ git clone https://github.com/usuario/meu-projeto.git
Cloning into 'meu-projeto'...
remote: Enumerating objects: 13, done.
remote: Counting objects: 100% (13/13), done.
remote: Compressing objects: 100% (8/8), done.
remote: Total 13 (delta 1), reused 5 (delta 0), pack-reused 0
Receiving objects: 100% (13/13), done.
Resolving deltas: 100% (1/1), done.
$ cd meu-projeto
$ git remote -v
origin	https://github.com/usuario/meu-projeto.git (fetch)
origin	https://github.com/usuario/meu-projeto.git (push)
```

**2. Em outra pasta**
```bash
$ git clone https://github.com/usuario/meu-projeto.git estudo-git
```

**3. Clone raso (rápido, para CI ou projetos enormes)**
```bash
$ git clone --depth 1 https://github.com/usuario/projeto-grande.git
```

**4. Uma branch específica**
```bash
$ git clone -b develop --single-branch https://github.com/usuario/meu-projeto.git
```

## Erros comuns
> [!warning] `fatal: repository '...' not found`
> URL errada, repositório privado sem permissão, ou erro de digitação. Confira a URL e se você tem acesso.

> [!warning] `fatal: destination path 'meu-projeto' already exists and is not an empty directory.`
> A pasta de destino já existe e tem conteúdo. Escolha outro nome ou apague/mova a pasta.

> [!warning] `Authentication failed` ao usar HTTPS
> O GitHub **não aceita mais senha** da conta na linha de comando. Use um token pessoal (PAT) ou o Git Credential Manager, ou prefira SSH. Veja [[MOC 13 - Segurança]].

> [!warning] Clone raso limita o histórico
> Com `--depth 1`, comandos como `git log` e `git bisect` só veem o trecho baixado. Para recuperar tudo depois: `git fetch --unshallow`.

## Dicas
> [!tip] Convenção
> O clone sempre nomeia o remoto como `origin` e cria a branch local com o nome da branch padrão do remoto.

> [!tip] Clone vs fork
> *Clone* é cópia local; *fork* é cópia no GitHub, na sua conta. Veja [[MOC 08 - GitHub Fundamentos]].

Próximo: [[git status]]

---
⬅️ Voltar ao MOC: [[MOC 03 - Fluxo Básico]]
