---
titulo: "git push"
aliases:
  - "Enviar ao remoto"
tags:
  - "gitgithub"
  - "remoto"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[git pull]]"
  - "[[Branches de rastreamento e upstream]]"
  - "[[Reescrita segura do histórico]]"
  - "[[Sincronizar com Git]]"
  - "[[Obsidian Git]]"
---
# git push

> [!info] Para que serve
> **Envia** seus commits locais para o repositório remoto.

## Sintaxe
```bash
git push [<opções>] [<remoto> [<branch-local>[:<branch-remota>]]]
```

## Opções principais
| Opção | O que faz |
|---|---|
| `-u`, `--set-upstream` | Envia e **vincula** a branch local à remota (próximos `push`/`pull` sem argumentos) |
| `--force-with-lease` | Push forçado com proteção ([[Reescrita segura do histórico]]) |
| `--force`, `-f` | Push forçado **sem** proteção (evite) |
| `--delete <branch>` | Apaga uma branch no remoto |
| `--tags` | Envia todas as tags |
| `--follow-tags` | Envia commits + tags anotadas alcançáveis |
| `--all` | Envia todas as branches locais |
| `-n`, `--dry-run` | Simula |
| `origin local:remota` | Envia com nome diferente |

## Exemplos reais
**1. Primeiro push de uma branch**
```bash
$ git push -u origin main
Enumerating objects: 6, done.
Counting objects: 100% (6/6), done.
Delta compression using up to 8 threads
Compressing objects: 100% (3/3), done.
Writing objects: 100% (6/6), 612 bytes | 612.00 KiB/s, done.
Total 6 (delta 0), reused 0 (delta 0), pack-reused 0
To github.com:anasouza/meu-projeto.git
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.
```

**2. Pushes seguintes**
```bash
$ git push
To github.com:anasouza/meu-projeto.git
   7d1e4b2..a1b2c3d  main -> main
```

**3. Enviar para um nome diferente**
```bash
$ git push origin feature/local:feature/remoto
```

**4. Apagar branch remota**
```bash
$ git push origin --delete feature/antiga
To github.com:anasouza/meu-projeto.git
 - [deleted]         feature/antiga
```

**5. Enviar tags**
```bash
$ git push origin v1.0.0
$ git push --tags
```

**6. Simular**
```bash
$ git push --dry-run
```

## Erros comuns
> [!warning] Rejeitado: histórico divergente
> ```text
>  ! [rejected]        main -> main (fetch first)
> error: failed to push some refs to 'github.com:anasouza/meu-projeto.git'
> hint: Updates were rejected because the remote contains work that you do
> hint: not have locally. This is usually caused by another repository pushing
> hint: to the same ref. You may want to first integrate the remote changes
> hint: (e.g., 'git pull ...') before pushing again.
> ```
> Alguém enviou antes de você. Faça `git pull` (ou `fetch` + `rebase`), resolva possíveis conflitos e envie de novo. **Não** force.

> [!warning] Branch sem upstream
> ```text
> fatal: The current branch feature/login has no upstream branch.
> To push the current branch and set the remote as upstream, use
>
>     git push --set-upstream origin feature/login
> ```
> Use `git push -u origin feature/login` na primeira vez (ou ative `push.autoSetupRemote`, veja [[Branch padrão e opções iniciais]]).

> [!warning] Permissão negada
> `remote: Permission to usuario/repo.git denied to outra-pessoa.` ou `The requested URL returned error: 403`. Você não tem acesso de escrita, ou está autenticado com a conta errada. Veja [[Autenticação - HTTPS vs SSH]].

> [!warning] Branch protegida
> `remote: error: GH006: Protected branch update failed for refs/heads/main.` A `main` exige Pull Request. Crie uma branch e abra um PR ([[MOC 09 - Pull Requests e Code Review]]).

> [!warning] Arquivo grande demais
> `remote: error: File ... is 120.00 MB; this exceeds GitHub's file size limit of 100.00 MB`. Remova o arquivo do histórico ou use Git LFS ([[MOC 14 - Git Avançado]]).

## Dicas
> [!tip] Push frequente
> Enviar com regularidade é também um **backup**.

> [!tip] Nunca `--force` em branch compartilhada
> Prefira `--force-with-lease` apenas em branches suas.

## Veja também

- [[Sincronizar com Git]]
- [[Obsidian Git]]

Próximo: [[Branches de rastreamento e upstream]]

---
⬅️ Voltar ao MOC: [[MOC 07 - Repositórios Remotos]]
