---
titulo: "git merge"
aliases:
  - "Mesclar branches"
  - "Integrar branches"
tags:
  - "gitgithub"
  - "branches"
  - "merge"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[git branch]]"
  - "[[Fast-forward vs merge commit]]"
  - "[[Resolvendo conflitos de merge]]"
  - "[[MOC 05 - Rebase e Histórico]]"
---
# git merge

> [!info] Para que serve
> Integra as mudanças de **outra branch** na branch em que você está. A branch atual é a que **recebe**.

## Sintaxe
```bash
git merge [<opções>] <branch>
git merge --abort | --continue
```

## Opções principais
| Opção | O que faz |
|---|---|
| `--no-ff` | Sempre cria um commit de merge (mesmo se um fast-forward fosse possível) |
| `--ff-only` | Só integra se for fast-forward; senão, aborta |
| `--squash` | Junta todas as mudanças em uma só, **sem** commitar nem registrar o merge |
| `--no-commit` | Faz o merge mas para antes de commitar, para você revisar |
| `-m "msg"` | Mensagem do commit de merge |
| `--abort` | Cancela um merge em andamento (com conflitos) |
| `--continue` | Conclui o merge após resolver conflitos |
| `-X ours` / `-X theirs` | Em conflitos de linha, prefere o nosso/o deles (use com cuidado) |

## Fluxo padrão
```bash
$ git switch main                 # vá para a branch que RECEBE
$ git merge feature/login         # traga a outra
```

## Exemplos reais
**1. Fast-forward (sem divergência)**
```bash
$ git switch main
$ git merge feature/login
Updating 3f2a9c1..9e8d7c6
Fast-forward
 login.py | 3 +++
 1 file changed, 3 insertions(+)
 create mode 100644 login.py
```

**2. Merge com commit (branches divergiram)**
```bash
$ git merge feature/busca
Merge made by the 'ort' strategy.
 busca.py | 2 ++
 1 file changed, 2 insertions(+)
 create mode 100644 busca.py
```
O Git abre o editor com a mensagem `Merge branch 'feature/busca'`; salve e feche.

**3. Forçar commit de merge**
```bash
$ git merge --no-ff feature/login -m "Integra login"
Merge made by the 'ort' strategy.
 login.py | 3 +++
 1 file changed, 3 insertions(+)
 create mode 100644 login.py
```

**4. Squash (um único commit depois)**
```bash
$ git merge --squash feature/busca
Squash commit -- not updating HEAD
Automatic merge went well; stopped before committing as requested
$ git commit -m "Adiciona busca"
```

**5. Já está integrado**
```bash
$ git merge feature/login
Already up to date.
```

**6. Conflito**
```bash
$ git merge feature/saudacao
Auto-merging app.py
CONFLICT (content): Merge conflict in app.py
Automatic merge failed; fix conflicts and then commit the result.
```
Resolva em [[Resolvendo conflitos de merge]]. Para desistir: `git merge --abort`.

## Erros comuns
> [!warning] Merge na branch errada
> Verifique `git branch --show-current` **antes**. Se errou e ainda não enviou: `git reset --hard ORIG_HEAD` desfaz o merge (veja [[MOC 06 - Desfazendo Mudanças]]).

> [!warning] `error: Your local changes to the following files would be overwritten by merge`
> Você tem alterações não commitadas nos mesmos arquivos. Faça commit ou `git stash` antes.

> [!warning] `fatal: refusing to merge unrelated histories`
> As duas branches não têm ancestral comum (ex.: repositórios criados separadamente). Se for intencional: `git merge --allow-unrelated-histories <branch>`.

> [!warning] `fatal: Not possible to fast-forward, aborting.`
> Você usou `--ff-only`, mas as branches divergiram. Faça rebase ou merge normal.

## Dicas
> [!tip] Atualize antes de integrar
> Traga as mudanças da `main` para a sua branch e teste lá; assim os conflitos aparecem na **sua** branch, e não na principal.

> [!tip] Revisar antes de commitar
> `git merge --no-commit --no-ff <branch>` deixa você inspecionar com `git diff --staged`.

Próximo: [[Fast-forward vs merge commit]]

---
⬅️ Voltar ao MOC: [[MOC 04 - Branches e Merge]]
