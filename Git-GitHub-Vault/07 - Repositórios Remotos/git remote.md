---
titulo: "git remote"
aliases:
  - "Gerenciar remotos"
tags:
  - "gitgithub"
  - "remoto"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[Repositório local e remoto]]"
  - "[[git push]]"
  - "[[git fetch]]"
  - "[[Trabalhando com múltiplos remotos]]"
---
# git remote

> [!info] Para que serve
> Gerencia a lista de **repositórios remotos** associados ao seu repositório local: cada um tem um **nome curto** (como `origin`) e uma **URL**.

## Sintaxe
```bash
git remote [-v]
git remote add <nome> <url>
git remote remove <nome>
git remote rename <antigo> <novo>
git remote set-url <nome> <nova-url>
git remote show <nome>
```

## Opções principais
| Comando | O que faz |
|---|---|
| `git remote` | Lista os nomes dos remotos |
| `git remote -v` | Lista nomes **e URLs** |
| `git remote add <nome> <url>` | Adiciona um remoto |
| `git remote remove <nome>` (ou `rm`) | Remove o remoto (e suas branches de rastreamento) |
| `git remote rename <a> <b>` | Renomeia |
| `git remote set-url <nome> <url>` | Troca a URL (ex.: HTTPS → SSH) |
| `git remote get-url <nome>` | Mostra a URL |
| `git remote show <nome>` | Detalhes: branches, rastreamento, estado |
| `git remote prune <nome>` | Limpa referências a branches já apagadas no remoto |

## Exemplos reais
**1. Listar**
```bash
$ git remote -v
origin	git@github.com:anasouza/meu-projeto.git (fetch)
origin	git@github.com:anasouza/meu-projeto.git (push)
```

**2. Adicionar**
```bash
$ git remote add origin git@github.com:anasouza/meu-projeto.git
$ git remote add upstream https://github.com/original/meu-projeto.git
```

**3. Trocar HTTPS por SSH**
```bash
$ git remote set-url origin git@github.com:anasouza/meu-projeto.git
```

**4. Detalhes**
```bash
$ git remote show origin
* remote origin
  Fetch URL: git@github.com:anasouza/meu-projeto.git
  Push  URL: git@github.com:anasouza/meu-projeto.git
  HEAD branch: main
  Remote branches:
    feature/login tracked
    main          tracked
  Local branch configured for 'git pull':
    main merges with remote main
  Local ref configured for 'git push':
    main pushes to main (up to date)
```

**5. Renomear e remover**
```bash
$ git remote rename origin github
$ git remote remove github
```

## Erros comuns
> [!warning] `error: remote origin already exists.`
> Já existe um remoto com esse nome. Use `git remote set-url origin <url>` para trocar a URL.

> [!warning] `fatal: 'origin' does not appear to be a git repository` / `Could not read from remote repository.`
> O remoto `origin` não existe ou a URL está errada. Confira com `git remote -v`.

> [!warning] `error: No such remote: 'x'`
> Nome incorreto. Veja os nomes com `git remote`.

## Dicas
> [!tip] Nome é só convenção
> `origin` não é especial para o Git; é apenas o nome que o `clone` dá por padrão.

> [!tip] Remotos podem ser pastas locais
> `git remote add backup /mnt/disco/backup.git` funciona (útil para backup).

Próximo: [[git fetch]]

---
⬅️ Voltar ao MOC: [[MOC 07 - Repositórios Remotos]]
