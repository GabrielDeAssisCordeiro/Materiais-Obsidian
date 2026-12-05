---
titulo: "Reescrita segura do histórico"
aliases:
  - "Reescrever histórico"
  - "force push"
  - "--force-with-lease"
tags:
  - "gitgithub"
  - "rebase"
  - "historico"
tipo: "guia"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[git rebase]]"
  - "[[git commit --amend]]"
  - "[[Merge vs rebase]]"
  - "[[MOC 07 - Repositórios Remotos]]"
---
# Reescrita segura do histórico

Comandos como `rebase`, `commit --amend` e `reset` **substituem** commits. Isso é ótimo para limpar o histórico **antes** de compartilhar, e perigoso **depois**.

## Regras
1. **Local e não publicado?** Reescreva à vontade.
2. **Branch pessoal já publicada (PR aberto, só você trabalha)?** Pode reescrever e dar push forçado — com cuidado.
3. **Branch compartilhada (`main`, `develop`, branch de equipe)?** **Nunca** reescreva. Use `merge` e `revert`.

```mermaid
flowchart TD
    Q1{Já fez push?} -- Não --> OK[✅ Reescreva livremente]
    Q1 -- Sim --> Q2{Mais alguém<br/>usa a branch?}
    Q2 -- Não --> F[⚠️ Reescreva e use<br/>--force-with-lease]
    Q2 -- Sim --> NO[⛔ Não reescreva<br/>use merge ou revert]
```

## Por que o push é rejeitado
Depois de reescrever, seu histórico local diverge do remoto:
```bash
$ git push
To github.com:anasouza/meu-projeto.git
 ! [rejected]        feature/login -> feature/login (non-fast-forward)
error: failed to push some refs to 'github.com:anasouza/meu-projeto.git'
hint: Updates were rejected because the tip of your current branch is behind
hint: its remote counterpart.
```

## `--force-with-lease`: o push forçado mais seguro
`git push --force` **sobrescreve** o remoto sem perguntar. `--force-with-lease` só sobrescreve se o remoto ainda estiver **exatamente como você viu na última vez**:

```bash
$ git push --force-with-lease origin feature/login
Enumerating objects: 7, done.
...
 + 9e8d7c6...b1c2d3e feature/login -> feature/login (forced update)
```
Se alguém tiver enviado algo novo nesse meio tempo:
```text
 ! [rejected]        feature/login -> feature/login (stale info)
error: failed to push some refs to 'github.com:anasouza/meu-projeto.git'
```
Nesse caso, faça `git fetch`, veja o que mudou e decida.

| Comando | Comportamento |
|---|---|
| `git push --force` | Sobrescreve **sempre** (perigoso) |
| `git push --force-with-lease` | Sobrescreve **se ninguém mais enviou nada** |
| `git push --force-with-lease --force-if-includes` | Ainda mais cauteloso (Git 2.30+) |

> [!warning] `fetch` automático no editor
> Ferramentas que rodam `git fetch` em segundo plano (como o VS Code) podem "atualizar" sua visão do remoto sem você ver as mudanças, enfraquecendo a proteção do `--force-with-lease`. Confira o `git log origin/feature..` antes de forçar.

## Rede de segurança antes de reescrever
```bash
$ git branch backup/feature-login        # marca o estado atual
# ... rebase, amend, etc.
# Se algo der errado:
$ git reset --hard backup/feature-login
```
O **reflog** também guarda o estado anterior por pelo menos algumas semanas:
```bash
$ git reflog
b1c2d3e HEAD@{0}: rebase (finish): returning to refs/heads/feature/login
9e8d7c6 HEAD@{5}: checkout: moving from main to feature/login
$ git reset --hard HEAD@{5}
```
Veja [[MOC 06 - Desfazendo Mudanças]].

## Alternativa que não reescreve: `git revert`
Para desfazer algo **já publicado**, crie um commit que reverte o efeito:
```bash
$ git revert 7d1e4b2
[main e5f6a7b] Revert "Adiciona tela de login"
 1 file changed, 3 deletions(-)
```

## Proteção no GitHub
Em branches importantes, ative **branch protection** para bloquear *force push* e exigir PRs. Veja [[MOC 09 - Pull Requests e Code Review]].

## Resumo
> [!tip] Checklist antes de um push forçado
> - [ ] Só eu uso esta branch?
> - [ ] Fiz `git fetch` e conferi `origin/<branch>`?
> - [ ] Tenho um backup (`branch` ou hash do reflog)?
> - [ ] Estou usando `--force-with-lease`, não `--force`?

Próximo: [[MOC 06 - Desfazendo Mudanças]]

---
⬅️ Voltar ao MOC: [[MOC 05 - Rebase e Histórico]]
