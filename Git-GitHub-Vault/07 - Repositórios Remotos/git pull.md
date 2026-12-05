---
titulo: "git pull"
aliases:
  - "Atualizar do remoto"
tags:
  - "gitgithub"
  - "remoto"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[git fetch]]"
  - "[[git push]]"
  - "[[Merge vs rebase]]"
  - "[[Branches de rastreamento e upstream]]"
---
# git pull

> [!info] Para que serve
> Atualiza a **branch atual** com as novidades do remoto. É um atalho para **`git fetch` + integração** (merge ou rebase).

## Sintaxe
```bash
git pull [<remoto> <branch>] [--rebase | --no-rebase | --ff-only]
```

## Opções principais
| Opção | O que faz |
|---|---|
| (sem nada) | Busca e integra a branch remota rastreada |
| `--ff-only` | Só avança se for **fast-forward**; senão, falha (mais seguro) |
| `--rebase` | Em vez de merge, reaplica seus commits locais sobre os remotos |
| `--no-rebase` | Força merge |
| `--autostash` | Guarda e restaura suas edições não commitadas ao redor do pull |
| `--prune` | Como no `fetch` |

## Exemplos reais
**1. Fast-forward (sem commits locais novos)**
```bash
$ git pull
remote: Enumerating objects: 5, done.
...
From github.com:anasouza/meu-projeto
   7d1e4b2..a1b2c3d  main       -> origin/main
Updating 7d1e4b2..a1b2c3d
Fast-forward
 README.md | 2 ++
 1 file changed, 2 insertions(+)
```

**2. Já atualizado**
```bash
$ git pull
Already up to date.
```

**3. Com rebase (histórico linear)**
```bash
$ git pull --rebase
Successfully rebased and updated refs/heads/main.
```

**4. Pull de uma branch específica**
```bash
$ git pull origin feature/busca
```

**5. Preferência permanente**
```bash
$ git config --global pull.rebase false   # merge
$ git config --global pull.rebase true    # rebase
$ git config --global pull.ff only        # só fast-forward
```

## Erros comuns
> [!warning] Branches divergentes
> ```text
> hint: You have divergent branches and need to specify how to reconcile them.
> hint: You can do so by running one of the following commands sometime before
> hint: your next pull:
> hint:
> hint:   git config pull.rebase false  # merge
> hint:   git config pull.rebase true   # rebase
> hint:   git config pull.ff only       # fast-forward only
> fatal: Need to specify how to reconcile divergent branches.
> ```
> Você e o remoto têm commits novos diferentes. Escolha merge, rebase ou configure uma preferência (veja [[Merge vs rebase]]).

> [!warning] Sem rastreamento
> ```text
> There is no tracking information for the current branch.
> Please specify which branch you want to merge with.
>
>     git branch --set-upstream-to=origin/<branch> main
> ```
> Defina o upstream: [[Branches de rastreamento e upstream]].

> [!warning] Edições locais impedem o pull
> `error: Your local changes to the following files would be overwritten by merge`. Faça commit, `git stash` ou use `--autostash`.

> [!warning] Conflitos
> `CONFLICT (content): Merge conflict in ...`. Resolva como em [[Resolvendo conflitos de merge]].

## Dicas
> [!tip] Mais controle
> Em vez de `pull`, muita gente prefere `git fetch` + `git log main..origin/main` + `merge`/`rebase`. Você vê o que chega antes de integrar.

> [!tip] Antes de dar push
> Faça pull (ou fetch + rebase) para evitar o `push` rejeitado.

Próximo: [[git push]]

---
⬅️ Voltar ao MOC: [[MOC 07 - Repositórios Remotos]]
