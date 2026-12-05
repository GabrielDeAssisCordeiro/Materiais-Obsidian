---
titulo: "git worktree"
aliases:
  - "Worktrees"
  - "Vários diretórios de trabalho"
tags:
  - "gitgithub"
  - "git-avancado"
tipo: "conceito"
nivel: "avancado"
criado: "2026-11-18"
relacionados:
  - "[[git stash]]"
  - "[[git branch]]"
  - "[[Hotfixes e release branches]]"
---
# git worktree

> [!info] Para que serve
> Cria **vários diretórios de trabalho** ligados ao **mesmo repositório**, cada um com uma branch diferente. Você alterna entre tarefas **sem** `stash`, sem trocar de branch e sem clonar de novo.

```mermaid
flowchart LR
    R[("Repositório<br/>(.git compartilhado)")]
    R --- A["~/meu-projeto<br/>branch main"]
    R --- B["~/meu-projeto-hotfix<br/>branch hotfix/pagamento"]
    R --- C["~/meu-projeto-pr15<br/>branch feature/busca"]
```

## Sintaxe
```bash
git worktree add [-b <nova-branch>] <caminho> [<commit-ish>]
git worktree list
git worktree remove <caminho>
git worktree prune
```

## Opções principais
| Comando | O que faz |
|---|---|
| `add <caminho> <branch>` | Novo diretório com uma branch **existente** |
| `add -b <nova> <caminho> [<base>]` | Cria a branch e o diretório |
| `add --detach <caminho> <commit>` | Diretório em HEAD destacado (ex.: para uma tag) |
| `list` | Lista as worktrees |
| `remove <caminho>` | Remove (use `--force` se houver alterações) |
| `move <caminho> <novo>` | Move a worktree |
| `lock` / `unlock` | Protege contra `prune` (ex.: em disco externo) |
| `prune` | Limpa registros de worktrees apagadas manualmente |

## Exemplos reais
**1. Hotfix sem largar o trabalho atual**
```bash
$ git worktree add ../meu-projeto-hotfix -b hotfix/pagamento main
Preparing worktree (new branch 'hotfix/pagamento')
HEAD is now at 7d1e4b2 Adiciona tela de login
$ cd ../meu-projeto-hotfix
# corrige, commita, push, abre PR...
```

**2. Listar**
```bash
$ git worktree list
/home/ana/meu-projeto          7d1e4b2 [feature/busca]
/home/ana/meu-projeto-hotfix   7d1e4b2 [hotfix/pagamento]
```

**3. Revisar um PR em outro diretório**
```bash
$ git fetch origin pull/15/head:pr-15
$ git worktree add ../revisao-pr15 pr-15
```

**4. Testar uma versão antiga**
```bash
$ git worktree add --detach ../teste-v1 v1.0.0
```

**5. Limpar**
```bash
$ git worktree remove ../meu-projeto-hotfix
$ git branch -d hotfix/pagamento       # depois de mesclar
```

## Regras e limites
- **Uma branch só pode estar em uma worktree por vez.**
- `.git` é **compartilhado**: commits, branches e stashes valem para todas.
- Cada worktree tem seu próprio **index** e arquivos.

## Erros comuns
> [!warning] `fatal: 'main' is already checked out at '/home/ana/meu-projeto'`
> (Em versões recentes: `is already used by worktree at ...`.) A branch está em uso em outra worktree. Crie uma nova com `-b` ou use `--detach`.

> [!warning] `fatal: cannot remove a worktree with modified or untracked files`
> Há alterações. Faça commit, ou `git worktree remove --force`.

> [!warning] Apaguei a pasta manualmente
> Rode `git worktree prune` para limpar o registro.

## Dicas
> [!tip] Organização
> Crie as worktrees **ao lado** do repositório principal (`../nome-tarefa`), não dentro dele.

> [!tip] Dependências
> Cada worktree precisa de suas próprias dependências instaladas (`node_modules`, `venv`).

> [!tip] Worktree vs stash vs clone
> `stash`: pausa curta. `worktree`: tarefas paralelas no mesmo repo. `clone`: cópia independente.

Próximo: [[Submódulos do Git]]

---
⬅️ Voltar ao MOC: [[MOC 14 - Git Avançado]]
