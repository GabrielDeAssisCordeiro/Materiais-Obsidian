---
titulo: "HEAD e detached HEAD"
aliases:
  - "HEAD"
  - "Detached HEAD"
  - "HEAD destacado"
tags:
  - "gitgithub"
  - "branches"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[git switch]]"
  - "[[git branch]]"
  - "[[Anatomia da pasta .git]]"
---
# HEAD e detached HEAD

## O que é HEAD
**HEAD** é o ponteiro que indica **onde você está** no histórico — o commit que está "aberto" no diretório de trabalho e que será o **pai do próximo commit**.

Normalmente HEAD aponta para uma **branch**, e a branch aponta para um commit:

```mermaid
flowchart LR
    HEAD --> main
    main --> C3["commit C3"]
    C3 --> C2["commit C2"] --> C1["commit C1"]
```

```bash
$ cat .git/HEAD
ref: refs/heads/main
```
Quando você faz um commit, a branch `main` avança e HEAD (que aponta para ela) vai junto.

## Detached HEAD (HEAD destacado)
Acontece quando HEAD aponta **diretamente para um commit**, e não para uma branch. Exemplos: `git switch --detach <commit>`, `git checkout <hash>`, `git checkout v1.0.0`, durante um rebase.

```mermaid
flowchart LR
    main --> C3["C3"]
    HEAD -.-> C2["C2"]
    C3 --> C2 --> C1["C1"]
```

```bash
$ git switch --detach 3f2a9c1
HEAD is now at 3f2a9c1 Adiciona README
$ cat .git/HEAD
3f2a9c1d8e7b6a5f4e3d2c1b0a9f8e7d6c5b4a39
```

Com o antigo `checkout`, o Git imprime um aviso longo:
```text
Note: switching to '3f2a9c1'.

You are in 'detached HEAD' state. You can look around, make experimental
changes and commit them, and you can discard any commits you make in this
state without impacting any branches by switching back to a branch.

If you want to create a new branch to retain commits you create, you may
do so (now or later) by using -c with the switch command. Example:

  git switch -c <new-branch-name>

Or undo this operation with:

  git switch -

Turn off this advice by setting config variable advice.detachedHead to false
```

## Quando é útil
- Inspecionar ou testar uma versão antiga.
- Executar o projeto em uma tag de release.
- Experimentos descartáveis.

## O perigo
Commits feitos em HEAD destacado **não pertencem a nenhuma branch**. Se você trocar de branch, eles ficam "órfãos" e, com o tempo, o Git os remove (coleta de lixo).

```bash
$ git switch --detach 3f2a9c1
$ echo "teste" >> README.md && git commit -am "Experimento"
[detached HEAD 4a5b6c7] Experimento
$ git switch main
Warning: you are leaving 1 commit behind, not connected to
any of your branches:

  4a5b6c7 Experimento

If you want to keep it by creating a new branch, this may be a good time
to do so with:

 git branch <new-branch-name> 4a5b6c7
```

## Como salvar o trabalho
**Antes** de sair do HEAD destacado:
```bash
$ git switch -c experimento
Switched to a new branch 'experimento'
```
**Depois** de sair (já recebeu o aviso):
```bash
$ git branch experimento 4a5b6c7
```
Se perdeu o hash, use `git reflog` ([[MOC 06 - Desfazendo Mudanças]]).

## Outras formas de referenciar
| Notação | Significado |
|---|---|
| `HEAD` | Onde você está |
| `HEAD~1` / `HEAD^` | Commit anterior |
| `HEAD~3` | Três commits antes |
| `@` | Atalho para `HEAD` |
| `ORIG_HEAD` | Onde HEAD estava antes da última operação "grande" |

> [!tip] Descubra se está destacado
> `git status` mostra `HEAD detached at 3f2a9c1`; `git branch --show-current` não imprime nada.

Próximo: [[git merge]]

---
⬅️ Voltar ao MOC: [[MOC 04 - Branches e Merge]]
