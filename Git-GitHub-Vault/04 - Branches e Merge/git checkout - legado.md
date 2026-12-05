---
titulo: "git checkout - legado"
aliases:
  - "git checkout"
  - "checkout"
  - "git checkout (legado)"
tags:
  - "gitgithub"
  - "branches"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[git switch]]"
  - "[[git branch]]"
  - "[[MOC 06 - Desfazendo Mudanças]]"
---
# git checkout - legado

> [!info] Contexto
> Antes do Git 2.23, `git checkout` fazia **muitas coisas diferentes**: trocar de branch, criar branches, restaurar arquivos e ir para commits. Isso confundia iniciantes, então foi dividido em [[git switch]] (branches) e `git restore` (arquivos). O `checkout` **continua funcionando** e você o verá em tutoriais, scripts e Stack Overflow.

## Sintaxe
```bash
git checkout <branch>                         # trocar de branch
git checkout -b <nova-branch> [<base>]        # criar e trocar
git checkout [<commit>] -- <arquivo>          # restaurar arquivo
git checkout --detach <commit>                # HEAD destacado
```

## Tabela de equivalência
| Tarefa | Forma antiga (`checkout`) | Forma moderna |
|---|---|---|
| Trocar de branch | `git checkout feature` | `git switch feature` |
| Criar e trocar | `git checkout -b nova` | `git switch -c nova` |
| Voltar à branch anterior | `git checkout -` | `git switch -` |
| Ir para um commit | `git checkout 3f2a9c1` | `git switch --detach 3f2a9c1` |
| Descartar mudanças de um arquivo | `git checkout -- arquivo` | `git restore arquivo` |
| Restaurar de um commit | `git checkout 3f2a9c1 -- arquivo` | `git restore --source=3f2a9c1 arquivo` |
| Tirar do staging | `git reset HEAD arquivo` | `git restore --staged arquivo` |

## Exemplos reais
```bash
$ git checkout -b feature/nova
Switched to a new branch 'feature/nova'

$ git checkout main
Switched to branch 'main'

$ git checkout -- README.md      # descarta edições do arquivo (perigoso)
```

## Erros comuns
> [!warning] `error: pathspec 'x' did not match any file(s) known to git`
> Nem branch nem arquivo com esse nome. Confira com `git branch -a`, rode `git fetch` e use `git switch` para branches.

> [!warning] `error: Your local changes to the following files would be overwritten by checkout`
> Há edições nos mesmos arquivos. Faça commit, `git stash` ou descarte conscientemente.

> [!warning] `git checkout -- arquivo` descarta edições sem aviso
> É irreversível para o que não foi commitado. Prefira `git restore arquivo` e confira com `git diff` antes.

## Dicas
> [!tip] Traduza tutoriais antigos
> Ao ver `checkout` em um tutorial, use a tabela de equivalência acima.

## Por que preferir switch/restore?
- **Intenção clara**: `switch` só mexe em branches, `restore` só em arquivos.
- **Mais seguro**: é mais difícil apagar edições sem querer.
- **Mensagens melhores** e documentação mais simples.

> [!warning] Ambiguidade clássica
> Se existir uma branch e um arquivo com o mesmo nome, `git checkout nome` pode fazer algo inesperado. Com `switch` e `restore` não há dúvida.

> [!tip] Este material usa switch e restore
> Ao ler tutoriais antigos, traduza mentalmente com a tabela acima. Detalhes de `restore` em [[MOC 06 - Desfazendo Mudanças]].

Próximo: [[HEAD e detached HEAD]]

---
⬅️ Voltar ao MOC: [[MOC 04 - Branches e Merge]]
