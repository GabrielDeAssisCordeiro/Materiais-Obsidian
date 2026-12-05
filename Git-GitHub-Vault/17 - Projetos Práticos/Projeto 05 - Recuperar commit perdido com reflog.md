---
titulo: "Projeto 05: Recuperar commit perdido com reflog"
aliases:
  - "Praticar reflog"
tags:
  - "gitgithub"
  - "projetos"
  - "desfazer"
tipo: "projeto"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[MOC 06 - Desfazendo Mudanças]]"
  - "[[git reflog]]"
  - "[[Recuperar commits perdidos]]"
  - "[[git reset]]"
---
# Projeto 05: Recuperar commit perdido com reflog

> [!abstract] Resumo
> **Nível:** 🟡 intermediário · **Tempo:** 40 min · **Você vai praticar:** `reflog`, `reset --hard`, recuperar branch apagada, desfazer `amend` e resgatar commits de HEAD destacado e stash apagado.

## 🎯 Objetivo
Provocar cinco "desastres" controlados e **recuperar o trabalho** em todos, entendendo que o Git raramente apaga commits de verdade.

## ✅ Pré-requisitos
- [[git reset]] e [[git branch]]
- Leitura de [[git reflog]] e [[Recuperar commits perdidos]]

## 🪜 Passo a passo

### 1. Prepare o laboratório
```bash
$ git init -b main lab-reflog && cd lab-reflog
$ for i in 1 2 3 4; do echo "versão $i" > arquivo.txt; git add .; git commit -m "Commit $i"; done
$ git log --oneline
d4e5f6a (HEAD -> main) Commit 4
c3d4e5f Commit 3
b2c3d4e Commit 2
a1b2c3d Commit 1
```

---

### Desastre 1: `reset --hard` indevido
```bash
$ git reset --hard HEAD~2
HEAD is now at b2c3d4e Commit 2
$ git log --oneline
b2c3d4e (HEAD -> main) Commit 2
a1b2c3d Commit 1
```
Os commits 3 e 4 "sumiram". **Recupere:**
```bash
$ git reflog
b2c3d4e (HEAD -> main) HEAD@{0}: reset: moving to HEAD~2
d4e5f6a HEAD@{1}: commit: Commit 4
c3d4e5f HEAD@{2}: commit: Commit 3
b2c3d4e HEAD@{3}: commit: Commit 2
a1b2c3d HEAD@{4}: commit (initial): Commit 1
$ git reset --hard d4e5f6a
HEAD is now at d4e5f6a Commit 4
```
✅ Voltou tudo. (Também serviria `git reset --hard HEAD@{1}`.)

---

### Desastre 2: branch apagada
```bash
$ git switch -c feature/importante
$ echo "trabalho valioso" > importante.txt
$ git add . && git commit -m "Trabalho importante na feature"
[feature/importante 5e6f7a8] Trabalho importante na feature
$ git switch main
$ git branch -D feature/importante
Deleted branch feature/importante (was 5e6f7a8).
```
**Recupere:** o Git mostrou o hash ao apagar.
```bash
$ git branch feature/importante 5e6f7a8
$ git log --oneline feature/importante -1
5e6f7a8 Trabalho importante na feature
```
Se você perdeu o hash: `git reflog` e procure `commit: Trabalho importante na feature`.

---

### Desastre 3: `amend` que piorou tudo
```bash
$ echo "linha extra errada" >> arquivo.txt
$ git commit -am "Ajuste" 
$ git commit --amend -m "Mensagem errada sobrescrevendo"
$ git log --oneline -2
7a8b9c0 (HEAD -> main) Mensagem errada sobrescrevendo
d4e5f6a Commit 4
```
O commit original `Ajuste` foi **substituído**. **Recupere:**
```bash
$ git reflog -4
7a8b9c0 (HEAD -> main) HEAD@{0}: commit (amend): Mensagem errada sobrescrevendo
6f7a8b9 HEAD@{1}: commit: Ajuste
d4e5f6a HEAD@{2}: checkout: moving from feature/importante to main
...
$ git reset --hard 6f7a8b9
HEAD is now at 6f7a8b9 Ajuste
```
Atalho: `git reset --hard HEAD@{1}`.

---

### Desastre 4: commit em HEAD destacado
```bash
$ git switch --detach HEAD~1
HEAD is now at d4e5f6a Commit 4
$ echo "experimento" > experimento.txt
$ git add . && git commit -m "Experimento em HEAD destacado"
[detached HEAD 8b9c0d1] Experimento em HEAD destacado
$ git switch main
Warning: you are leaving 1 commit behind, not connected to
any of your branches:

  8b9c0d1 Experimento em HEAD destacado

If you want to keep it by creating a new branch, this may be a good time
to do so with:

 git branch <new-branch-name> 8b9c0d1
```
**Recupere:**
```bash
$ git branch experimento 8b9c0d1
$ git log --oneline experimento -2
8b9c0d1 (experimento) Experimento em HEAD destacado
d4e5f6a Commit 4
```
(Se tivesse perdido o aviso, o `git reflog` mostraria `commit: Experimento em HEAD destacado`.)

---

### Desastre 5: stash apagado
```bash
$ echo "edição importante" >> arquivo.txt
$ git stash push -m "edicao-importante"
Saved working directory and index state On main: edicao-importante
$ git stash drop
Dropped refs/stash@{0} (9c0d1e2f3a4b5c6d7e8f9a0b1c2d3e4f5a6b7c8d)
```
O `drop` imprime o hash do stash. **Recupere:**
```bash
$ git stash apply 9c0d1e2f3a4b5c6d7e8f9a0b1c2d3e4f5a6b7c8d
```
Sem o hash:
```bash
$ git fsck --no-reflog | grep commit
dangling commit 9c0d1e2f3a4b5c6d7e8f9a0b1c2d3e4f5a6b7c8d
$ git show 9c0d1e2
$ git stash apply 9c0d1e2
```

---

### Resumo do que você usou
```mermaid
flowchart TD
    A[Perdi algo] --> B{O que foi?}
    B -- "reset / amend / rebase" --> C["git reflog → git reset --hard &lt;hash&gt;"]
    B -- "branch apagada" --> D["hash na mensagem ou reflog → git branch &lt;nome&gt; &lt;hash&gt;"]
    B -- "commit em HEAD destacado" --> E["git branch &lt;nome&gt; &lt;hash&gt;"]
    B -- "stash apagado" --> F["git stash apply &lt;hash&gt; ou git fsck"]
```

## 🏁 Resultado esperado
- Você recuperou **os cinco** cenários.
- Sabe ler `git reflog` e identifica entradas como `reset:`, `commit (amend):`, `checkout:`.
- Entende o limite: **edições nunca commitadas nem guardadas** não voltam.

## 🚀 Desafio extra
1. Faça uma **limpeza agressiva** e veja o limite do reflog: `git reflog expire --expire=now --all && git gc --prune=now`. Depois tente recuperar um commit apagado (e fracasse): entenda o prazo de retenção (90 e 30 dias).
2. Use `git reflog show main` e `git log -g` (reflog em formato de log).
3. Recupere um commit **perdido após um rebase interativo** do [[Projeto 04 - Limpar histórico com rebase interativo]] usando `ORIG_HEAD`.
4. Escreva um alias `git undo` (`reset --soft HEAD@{1}`) e discuta quando ele é seguro ([[Aliases do Git]]).
5. Simule um `git clean -fd` e tente recuperar os arquivos: perceba por que **não dá**.

## ❓ Se algo deu errado
- Não acho o commit no reflog → `git fsck --lost-found` ([[Recuperar commits perdidos]])
- Fiz `reset --hard` com edições soltas → essas não voltam ([[Guia - como desfazer cada situação]])

## ☑️ Checklist
- [ ] Recuperei um `reset --hard`
- [ ] Recuperei uma branch apagada
- [ ] Desfiz um `amend`
- [ ] Resgatei um commit de HEAD destacado
- [ ] Recuperei um stash apagado
- [ ] Sei os limites de tempo e escopo do reflog

Próximo projeto: [[Projeto 06 - SSH e commits assinados]]

---
⬅️ Voltar ao MOC: [[MOC 17 - Projetos Práticos]]
