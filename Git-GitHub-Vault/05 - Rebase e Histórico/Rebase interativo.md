---
titulo: "Rebase interativo"
aliases:
  - "git rebase -i"
  - "Rebase -i"
tags:
  - "gitgithub"
  - "rebase"
  - "historico"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[git rebase]]"
  - "[[Squash e fixup]]"
  - "[[git commit --amend]]"
  - "[[Reescrita segura do histórico]]"
---
# Rebase interativo

> [!info] Para que serve
> `git rebase -i` deixa você **editar, reordenar, juntar, dividir e apagar** commits antes de publicá-los. É a ferramenta para transformar um histórico bagunçado em uma sequência clara.

## Sintaxe
```bash
git rebase -i HEAD~<N>        # os últimos N commits
git rebase -i <commit>        # tudo depois de <commit>
git rebase -i --root          # desde o primeiro commit
git rebase -i --autosquash <base>
```

## A lista de tarefas
O Git abre o editor com os commits **do mais antigo (em cima) para o mais novo (embaixo)** — ordem inversa à de `git log`:

```text
pick 3f2a9c1 Adiciona README
pick 9e8d7c6 WIP busca
pick 5f4e3d2 Corrige typo
pick 7d1e4b2 Finalmente funciona a busca

# Rebase 4b5c6d7..7d1e4b2 onto 4b5c6d7 (4 commands)
#
# Commands:
# p, pick <commit> = use commit
# r, reword <commit> = use commit, but edit the commit message
# e, edit <commit> = use commit, but stop for amending
# s, squash <commit> = use commit, but meld into previous commit
# f, fixup [-C | -c] <commit> = like "squash" but keep only the previous
#                    commit's log message, unless -C is used
# x, exec <command> = run command (the rest of the line) using shell
# b, break = stop here (continue rebase later with 'git rebase --continue')
# d, drop <commit> = remove commit
# l, label <label> = label current HEAD with a name
# t, reset <label> = reset HEAD to a label
# m, merge [-C <commit> | -c <commit>] <label> [# <oneline>]
#
# These lines can be re-ordered; they are executed from top to bottom.
# If you remove a line here THAT COMMIT WILL BE LOST.
```
Edite os verbos no início das linhas, salve e feche o editor.

## Comandos mais usados
| Comando | Abrev. | O que faz |
|---|---|---|
| `pick` | `p` | Mantém o commit como está |
| `reword` | `r` | Mantém o conteúdo, permite **trocar a mensagem** |
| `edit` | `e` | Para no commit para você alterá-lo ou **dividi-lo** |
| `squash` | `s` | Junta ao commit anterior, **combinando as mensagens** |
| `fixup` | `f` | Junta ao anterior, **descartando** a mensagem deste |
| `drop` | `d` | Apaga o commit |
| `exec` | `x` | Roda um comando (ex.: testes) após o commit anterior |
| *(reordenar)* | — | Troque a posição das linhas |

## Exemplos reais
**1. Juntar commits "WIP" (squash/fixup)**
```text
pick 3f2a9c1 Adiciona README
pick 9e8d7c6 WIP busca
fixup 5f4e3d2 Corrige typo
fixup 7d1e4b2 Finalmente funciona a busca
```
Resultado:
```bash
Successfully rebased and updated refs/heads/feature/busca.
$ git log --oneline
b1c2d3e WIP busca
a0b9c8d Adiciona README
```
Para dar uma boa mensagem, use `reword` no commit que sobrou (ou `squash` em vez de `fixup`). Veja [[Squash e fixup]].

**2. Mudar a mensagem de um commit antigo**
```text
pick 3f2a9c1 Adiciona README
reword 9e8d7c6 WIP busca
```
O Git abre o editor de mensagem para esse commit.

**3. Reordenar**
Troque a ordem das linhas:
```text
pick 5f4e3d2 Corrige typo
pick 9e8d7c6 WIP busca
```
> [!warning] Reordenar pode gerar conflitos se os commits dependerem um do outro.

**4. Apagar um commit**
```text
drop 9e8d7c6 WIP busca
```

**5. Dividir um commit em dois**
```text
edit 9e8d7c6 Implementa busca e login
```
O rebase para nesse commit:
```bash
Stopped at 9e8d7c6...  Implementa busca e login
You can amend the commit now, with

  git commit --amend

Once you are satisfied with your changes, run

  git rebase --continue
```
Então:
```bash
$ git reset HEAD^                # desfaz o commit, mantém as edições
$ git add busca.py
$ git commit -m "Implementa busca"
$ git add login.py
$ git commit -m "Implementa login"
$ git rebase --continue
Successfully rebased and updated refs/heads/feature/busca.
```

**6. Rodar testes em cada commit**
```text
pick 3f2a9c1 Adiciona README
exec pytest
pick 9e8d7c6 Implementa busca
exec pytest
```

## Abortar ou editar a lista depois
```bash
$ git rebase --abort           # cancela tudo
$ git rebase --edit-todo       # reabre a lista durante o rebase
```

## Erros comuns
> [!warning] Apaguei uma linha sem querer
> Remover a linha **descarta o commit**. Se o rebase já terminou, recupere via `git reflog` e `git reset --hard <hash antigo>` ([[MOC 06 - Desfazendo Mudanças]]).

> [!warning] Lista vazia = rebase cancelado
> Se você apagar todas as linhas, o Git responde `Nothing to do` e aborta.

> [!warning] `error: cannot 'squash' without a previous commit`
> O primeiro commit da lista não pode ser `squash`/`fixup`: não há anterior para juntar. Deixe-o como `pick`.

> [!warning] Reescrever commits já publicados
> Veja a regra de ouro em [[Reescrita segura do histórico]].

## Dicas
> [!tip] Dar o rumo certo com `HEAD~N`
> Use `git log --oneline` para contar quantos commits quer reescrever. `HEAD~4` abre os 4 últimos.

> [!tip] Faça backup
> `git branch backup` antes de qualquer rebase interativo importante.

> [!tip] Editor
> O rebase interativo usa o editor configurado em [[Configurar o editor padrão]]. Para o VS Code, lembre do `--wait`.

Próximo: [[Squash e fixup]]

---
⬅️ Voltar ao MOC: [[MOC 05 - Rebase e Histórico]]
