---
titulo: "Recuperar commits perdidos"
aliases:
  - "Recuperar commit"
  - "Commit perdido"
  - "Recover lost commits"
tags:
  - "gitgithub"
  - "desfazer"
tipo: "guia"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[git reflog]]"
  - "[[git reset]]"
  - "[[git branch]]"
  - "[[MOC 16 - Solução de Problemas]]"
---
# Recuperar commits perdidos

> [!info] Princípio
> No Git, **commits raramente somem de verdade**. Eles ficam "soltos" (sem branch apontando) e continuam no banco de objetos até a coleta de lixo. O truque é **achar o hash** e dar a ele um nome (uma branch).

## Receita geral
```mermaid
flowchart LR
    A[Perdi um commit] --> B[git reflog]
    B --> C[Achei o hash]
    C --> D["git branch recuperada &lt;hash&gt;"]
    D --> E[Conferir e integrar]
```

1. `git reflog` → localize o estado em que o commit ainda existia.
2. `git branch recuperada <hash>` → cria uma branch no ponto encontrado (**não destrutivo**).
3. Confira com `git log recuperada` e traga o que precisa (merge, `cherry-pick`, `reset`).

## Cenário 1: `reset --hard` indevido
```bash
$ git reset --hard HEAD~2
HEAD is now at 3f2a9c1 Adiciona README
$ git reflog
3f2a9c1 (HEAD -> main) HEAD@{0}: reset: moving to HEAD~2
5f4e3d2 HEAD@{1}: commit: Corrige typo
7d1e4b2 HEAD@{2}: commit: Adiciona tela de login
$ git reset --hard 5f4e3d2
HEAD is now at 5f4e3d2 Corrige typo
```

## Cenário 2: branch apagada por engano
```bash
$ git branch -D feature/busca
Deleted branch feature/busca (was 9e8d7c6).
```
O Git **informa o hash** ao apagar. Recupere:
```bash
$ git branch feature/busca 9e8d7c6
```
Se perdeu a mensagem: `git reflog` e procure o último commit daquela branch.

## Cenário 3: commits feitos em HEAD destacado
```bash
$ git switch main
Warning: you are leaving 1 commit behind, not connected to
any of your branches:

  4a5b6c7 Experimento
$ git branch experimento 4a5b6c7
```

## Cenário 4: rebase ou amend que deu errado
```bash
$ git reflog
b1c2d3e HEAD@{0}: rebase (finish): returning to refs/heads/feature
9e8d7c6 HEAD@{6}: checkout: moving from main to feature
$ git reset --hard HEAD@{6}       # volta ao estado anterior ao rebase
```
Atalho para a última operação "grande": `git reset --hard ORIG_HEAD`.

## Cenário 5: stash perdido
```bash
$ git fsck --no-reflog | grep commit
dangling commit 6b7c8d9e0f1a2b3c4d5e6f7a8b9c0d1e2f3a4b5c
$ git show 6b7c8d9
```

## Quando o reflog não ajuda: `git fsck`
Procura objetos "soltos" (inclusive de repositórios sem reflog):
```bash
$ git fsck --lost-found
dangling commit 4a5b6c7d8e9f0a1b2c3d4e5f6a7b8c9d0e1f2a3b
```
Para cada candidato: `git show <hash>` e, se for o que procura, `git branch recuperada <hash>`.

## O que NÃO dá para recuperar
| Situação | Por quê |
|---|---|
| Edições nunca preparadas nem commitadas | O Git nunca soube delas |
| Arquivos ignorados (`.gitignore`) apagados | Não eram rastreados |
| `git clean -f` em arquivos não rastreados | Idem |
| Commits que passaram do prazo do reflog e sofreram `git gc` | Foram coletados |
| Reflog de outra máquina | O reflog é local |

> [!tip] Se você enviou (`push`) antes de perder
> O remoto (GitHub) provavelmente tem o commit: `git fetch` e procure em `origin/<branch>`.

> [!warning] Aja logo
> Não rode `git gc --prune=now` nem apague o repositório antes de recuperar.

> [!tip] Hábito defensivo
> Antes de reescrever histórico: `git branch backup/<nome>`. Custa um segundo e evita tudo isso. Veja [[Reescrita segura do histórico]].

Próximo: [[git clean]]

---
⬅️ Voltar ao MOC: [[MOC 06 - Desfazendo Mudanças]]
