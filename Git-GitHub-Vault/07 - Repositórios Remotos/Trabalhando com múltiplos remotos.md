---
titulo: "Trabalhando com múltiplos remotos"
aliases:
  - "upstream de fork"
  - "Sincronizar fork"
  - "Vários remotos"
tags:
  - "gitgithub"
  - "remoto"
  - "open-source"
tipo: "guia"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[git remote]]"
  - "[[git fetch]]"
  - "[[MOC 08 - GitHub Fundamentos]]"
  - "[[MOC 09 - Pull Requests e Code Review]]"
---
# Trabalhando com múltiplos remotos

Um repositório pode ter **vários remotos**, cada um com seu nome. Usos comuns: **forks** (você + projeto original), espelhos (GitHub + GitLab) e backups.

## Caso 1: fork e `upstream`
Você fez um *fork* de `original/projeto` para `anasouza/projeto`, clonou o seu fork e quer **acompanhar o projeto original**.

```mermaid
flowchart LR
    UP[(upstream<br/>original/projeto)] -- fetch --> L[Local]
    L -- push --> OR[(origin<br/>anasouza/projeto)]
    OR -. Pull Request .-> UP
```

```bash
$ git clone git@github.com:anasouza/projeto.git
$ cd projeto
$ git remote add upstream https://github.com/original/projeto.git
$ git remote -v
origin	git@github.com:anasouza/projeto.git (fetch)
origin	git@github.com:anasouza/projeto.git (push)
upstream	https://github.com/original/projeto.git (fetch)
upstream	https://github.com/original/projeto.git (push)
```

**Sincronizar o seu fork com o original**
```bash
$ git fetch upstream
From https://github.com/original/projeto
 * [new branch]      main       -> upstream/main
$ git switch main
$ git merge upstream/main          # ou: git rebase upstream/main
$ git push origin main
```
> [!tip] Pelo GitHub
> O botão **Sync fork** na página do seu fork faz o mesmo sem terminal. Depois rode `git pull` localmente.

**Evite empurrar para o upstream por engano**
```bash
$ git remote set-url --push upstream DISABLED
```

## Caso 2: publicar em dois serviços
```bash
$ git remote add github git@github.com:anasouza/projeto.git
$ git remote add gitlab git@gitlab.com:anasouza/projeto.git
$ git push github main
$ git push gitlab main
```

**Um único `push` para dois destinos**
```bash
$ git remote set-url --add --push origin git@github.com:anasouza/projeto.git
$ git remote set-url --add --push origin git@gitlab.com:anasouza/projeto.git
$ git push origin main
```
(Ao usar `--add --push`, adicione **todas** as URLs de push, inclusive a original.)

## Caso 3: backup local
```bash
$ git init --bare /mnt/disco/projeto-backup.git
$ git remote add backup /mnt/disco/projeto-backup.git
$ git push backup --all
```

## Comandos que aceitam o nome do remoto
```bash
git fetch --all
git push <remoto> <branch>
git pull <remoto> <branch>
git branch -r
```

> [!warning] Confusão de remoto
> Antes de `push`, confira para onde vai: `git remote -v`. Em caso de dúvida, informe o remoto e a branch explicitamente.

Próximo: [[MOC 08 - GitHub Fundamentos]]

---
⬅️ Voltar ao MOC: [[MOC 07 - Repositórios Remotos]]
