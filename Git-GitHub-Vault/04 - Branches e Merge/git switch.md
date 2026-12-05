---
titulo: "git switch"
aliases:
  - "Trocar de branch"
tags:
  - "gitgithub"
  - "branches"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[git branch]]"
  - "[[git checkout - legado]]"
  - "[[HEAD e detached HEAD]]"
---
# git switch

> [!info] Para que serve
> Troca de branch (ou cria uma nova e troca). Introduzido no Git 2.23 para separar a função de "mudar de branch" da de "restaurar arquivos" (que ficou com [[MOC 06 - Desfazendo Mudanças|git restore]]).

## Sintaxe
```bash
git switch <branch>
git switch -c <nova-branch> [<ponto-de-partida>]
git switch --detach <commit>
git switch -
```

## Opções principais
| Opção | O que faz |
|---|---|
| `<branch>` | Troca para uma branch existente |
| `-c <nome>`, `--create` | Cria a branch e troca para ela |
| `-C <nome>` | Cria (ou **reseta**, se já existir) e troca |
| `-` | Volta para a branch anterior |
| `-d`, `--detach` | Vai para um commit sem branch (HEAD destacado) |
| `-t`, `--track` | Cria branch local rastreando uma remota |
| `--discard-changes` | Descarta alterações locais ao trocar |
| `--orphan <nome>` | Cria branch sem histórico |

## Exemplos reais
**1. Trocar**
```bash
$ git switch feature/login
Switched to branch 'feature/login'
```

**2. Criar e trocar**
```bash
$ git switch -c feature/busca
Switched to a new branch 'feature/busca'
```

**3. Criar a partir de outra branch ou tag**
```bash
$ git switch -c hotfix/pagamento origin/main
branch 'hotfix/pagamento' set up to track 'origin/main'.
Switched to a new branch 'hotfix/pagamento'
```

**4. Alternar entre as duas últimas**
```bash
$ git switch -
Switched to branch 'main'
```

**5. Ir para uma branch que só existe no remoto**
```bash
$ git switch feature/remota
branch 'feature/remota' set up to track 'origin/feature/remota'.
Switched to a new branch 'feature/remota'
```
(Funciona quando o nome existe em apenas um remoto; rode `git fetch` antes.)

**6. Olhar uma versão antiga (HEAD destacado)**
```bash
$ git switch --detach v1.0.0
HEAD is now at 3f2a9c1 Adiciona README
```
Veja [[HEAD e detached HEAD]].

## Erros comuns
> [!warning] Alterações locais impedem a troca
> ```text
> error: Your local changes to the following files would be overwritten by checkout:
> 	app.py
> Please commit your changes or stash them before you switch branches.
> Aborting
> ```
> **Soluções:** faça commit, guarde com `git stash` ([[MOC 14 - Git Avançado]]) ou descarte (`--discard-changes`, **perde as edições**).

> [!warning] `fatal: invalid reference: feature/x`
> A branch não existe (erro de nome ou ainda não baixada). Confira com `git branch -a` e rode `git fetch`.

> [!warning] `fatal: a branch named 'x' already exists`
> Você usou `-c` com um nome que já existe. Use `git switch x` ou `-C` para recriar.

## Dicas
> [!tip] Estado limpo antes de trocar
> Rode `git status` antes de mudar de branch. Se estiver limpo, a troca nunca falha por causa de arquivos.

> [!tip] Seus arquivos mudam
> Ao trocar de branch, o Git **reescreve os arquivos** do diretório de trabalho para o estado daquela branch. Se o editor estiver aberto, ele recarrega.

Próximo: [[git checkout - legado]]

---
⬅️ Voltar ao MOC: [[MOC 04 - Branches e Merge]]
