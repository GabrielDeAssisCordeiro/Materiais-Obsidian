---
titulo: "git branch"
aliases:
  - "Criar branches"
  - "Listar branches"
tags:
  - "gitgithub"
  - "branches"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[git switch]]"
  - "[[git merge]]"
  - "[[HEAD e detached HEAD]]"
---
# git branch

> [!info] Para que serve
> Lista, cria, renomeia e apaga **branches** (ramificações). Uma branch é apenas um ponteiro móvel para um commit — criar uma é instantâneo.

```mermaid
gitGraph
    commit id: "A"
    commit id: "B"
    branch feature
    checkout feature
    commit id: "C"
    checkout main
    commit id: "D"
```

## Sintaxe
```bash
git branch                          # listar
git branch <nome> [<ponto-de-partida>]   # criar (sem trocar para ela)
git branch -m [<antigo>] <novo>     # renomear
git branch -d|-D <nome>             # apagar
```

## Opções principais
| Opção | O que faz |
|---|---|
| (sem opção) | Lista as branches locais; `*` marca a atual |
| `-a` | Lista locais **e** remotas |
| `-r` | Lista só as remotas |
| `-v` / `-vv` | Mostra o último commit (e a branch remota rastreada) |
| `--show-current` | Imprime só o nome da branch atual |
| `-m <novo>` | Renomeia a branch atual |
| `-d <nome>` | Apaga se já foi integrada (merge) |
| `-D <nome>` | Apaga **forçadamente**, mesmo sem merge |
| `--merged` / `--no-merged` | Filtra por branches integradas ou não à atual |
| `-u <remota/branch>` | Define a branch remota rastreada (upstream) |

## Exemplos reais
**1. Listar**
```bash
$ git branch
  feature/login
* main
```

**2. Detalhado**
```bash
$ git branch -vv
  feature/login 9e8d7c6 Implementa busca
* main          7d1e4b2 [origin/main] Adiciona tela de login
```

**3. Criar a partir do commit atual (continua na branch atual)**
```bash
$ git branch feature/busca
$ git branch
  feature/busca
  feature/login
* main
```

**4. Criar a partir de outro ponto**
```bash
$ git branch hotfix/erro-pagamento 3f2a9c1
$ git branch correcao v1.0.0
```

**5. Renomear**
```bash
$ git branch -m feature/busca feature/pesquisa
$ git branch -m main principal    # renomeia a atual (raro)
```

**6. Apagar**
```bash
$ git branch -d feature/login
Deleted branch feature/login (was 9e8d7c6).
```

**7. Quais branches já foram integradas (candidatas a apagar)**
```bash
$ git branch --merged main
  feature/login
* main
```

**8. Apagar branch no remoto**
```bash
$ git push origin --delete feature/login
```

## Convenção de nomes
| Prefixo | Uso |
|---|---|
| `feature/` | Nova funcionalidade |
| `bugfix/` | Correção de bug |
| `hotfix/` | Correção urgente em produção |
| `release/` | Preparação de uma versão |
| `docs/`, `chore/` | Documentação e tarefas |

Use minúsculas, hífens e nomes descritivos: `feature/login-com-google`.

## Erros comuns
> [!warning] `error: the branch 'x' is not fully merged`
> `-d` recusa apagar branches com commits ainda não integrados. Se tiver certeza de que pode perdê-los, use `-D`; se não, faça o merge antes ([[git merge]]).

> [!warning] `fatal: a branch named 'x' already exists`
> Já existe uma branch com esse nome. Escolha outro ou renomeie/apague a antiga.

> [!warning] `error: Cannot delete branch 'x' checked out at ...`
> Você não pode apagar a branch em que está. Troque antes com [[git switch]].

> [!warning] `git branch nome` não troca de branch
> Ele só **cria**. Para criar e trocar de uma vez: `git switch -c nome`.

## Dicas
> [!tip] Branches são baratas
> Crie uma branch para cada tarefa; apague depois do merge. Isso mantém o repositório organizado.

> [!tip] Recuperar branch apagada
> Se apagou por engano, o commit ainda existe por um tempo: use `git reflog` para achar o hash e `git branch <nome> <hash>` (veja [[MOC 06 - Desfazendo Mudanças]]).

Próximo: [[git switch]]

---
⬅️ Voltar ao MOC: [[MOC 04 - Branches e Merge]]
