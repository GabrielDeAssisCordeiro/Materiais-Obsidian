---
titulo: "Guia: como desfazer cada situação"
aliases:
  - "Como desfazer"
  - "Cheatsheet de desfazer"
  - "Guia: como desfazer cada situação"
tags:
  - "gitgithub"
  - "desfazer"
  - "referencia"
tipo: "guia"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[git restore]]"
  - "[[git reset]]"
  - "[[git revert]]"
  - "[[git reflog]]"
  - "[[git commit --amend]]"
---
# Guia: como desfazer cada situação

> [!abstract] Como usar
> Localize a **situação** na tabela e siga o comando indicado. Todos os comandos estão detalhados nas notas ligadas.

## Fluxograma
```mermaid
flowchart TD
    S[O que quero desfazer?] --> A{Já fiz commit?}
    A -- Não --> B{Está no staging?}
    B -- Sim --> B1["git restore --staged arquivo"]
    B -- Não --> B2["git restore arquivo<br/>(perde edições!)"]
    A -- Sim --> C{Já fiz push?}
    C -- Não --> D{O que quero?}
    D -- Só corrigir o último --> D1["git commit --amend"]
    D -- Desfazer, mantendo o trabalho --> D2["git reset --soft HEAD~1"]
    D -- Desfazer e descartar --> D3["git reset --hard HEAD~1"]
    C -- Sim --> E["git revert &lt;hash&gt;"]
```

## Tabela por situação
| Situação | Comando | Nota |
|---|---|---|
| Editei um arquivo e quero **descartar** a edição | `git restore arquivo` | [[git restore]] |
| Dei `git add` sem querer | `git restore --staged arquivo` | [[git restore]] |
| Apaguei um arquivo rastreado sem querer | `git restore arquivo` | [[git restore]] |
| Quero a versão antiga de um arquivo | `git restore --source=<commit> arquivo` | [[git restore]] |
| Mensagem do último commit está errada | `git commit --amend -m "nova"` | [[git commit --amend]] |
| Esqueci um arquivo no último commit | `git add arq && git commit --amend --no-edit` | [[git commit --amend]] |
| Desfazer o último commit **mantendo** o trabalho | `git reset --soft HEAD~1` | [[git reset]] |
| Desfazer o último commit e **descartar** | `git reset --hard HEAD~1` | [[git reset]] |
| Desfazer commit **já publicado** | `git revert <hash>` | [[git revert]] |
| Merge errado, **não publicado** | `git reset --hard ORIG_HEAD` | [[git reset]] |
| Merge errado, **publicado** | `git revert -m 1 <hash-do-merge>` | [[git revert]] |
| Cancelar merge com conflitos | `git merge --abort` | [[Resolvendo conflitos de merge]] |
| Cancelar rebase | `git rebase --abort` | [[git rebase]] |
| Apagar arquivos novos não rastreados | `git clean -nd` e depois `-fd` | [[git clean]] |
| Perdi commits / branch | `git reflog` | [[Recuperar commits perdidos]] |
| Troquei de branch com edições pendentes | `git stash` | [[MOC 14 - Git Avançado]] |

## Receita: commitei na branch errada
Você fez um commit na `main` que deveria estar em uma branch de feature (ainda sem push):
```bash
$ git branch feature/nova          # a nova branch aponta para o commit
$ git reset --hard HEAD~1          # a main volta um commit
HEAD is now at 3f2a9c1 Adiciona README
$ git switch feature/nova          # o commit está aqui
```
Se **tiver** havido push, não reescreva a `main`: use `git revert` e crie o commit na branch correta com `cherry-pick` ([[MOC 14 - Git Avançado]]).

## Receita: desfazer vários commits publicados
```bash
$ git revert --no-edit HEAD~3..HEAD
```

## Receita: voltar o repositório ao estado do remoto
```bash
$ git fetch origin
$ git reset --hard origin/main
$ git clean -fd
```
> [!warning] Isso descarta **todo** o trabalho local não publicado.

## Escala de segurança
| Segurança | Comandos |
|---|---|
| ✅ Seguro (não perde nada) | `restore --staged`, `reset --soft`, `revert`, `switch`, `branch` |
| ⚠️ Cuidado (reescreve histórico, recuperável via reflog) | `commit --amend`, `rebase`, `reset --mixed` em commits |
| ⛔ Destrutivo (pode perder edições soltas) | `restore arquivo`, `reset --hard`, `clean -f`, `checkout -- arquivo` |

> [!tip] Regra de ouro
> Na dúvida, **crie uma branch de backup** (`git branch backup`) antes de qualquer comando da última linha.

Próximo: [[MOC 07 - Repositórios Remotos]]

---
⬅️ Voltar ao MOC: [[MOC 06 - Desfazendo Mudanças]]
