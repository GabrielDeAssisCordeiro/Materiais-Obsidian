---
titulo: "git restore"
aliases:
  - "Descartar alterações"
  - "Desfazer add"
tags:
  - "gitgithub"
  - "desfazer"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[git reset]]"
  - "[[git add]]"
  - "[[git status]]"
  - "[[Guia - como desfazer cada situação]]"
---
# git restore

> [!info] Para que serve
> Restaura **arquivos** — no diretório de trabalho, no staging ou ambos — a partir do staging ou de qualquer commit. Introduzido no Git 2.23 como substituto dos usos de arquivo do `git checkout`.

## Sintaxe
```bash
git restore [--source=<commit>] [--staged] [--worktree] [-p] <caminho>...
```

## Opções principais
| Opção | O que faz |
|---|---|
| `git restore <arquivo>` | **Descarta** as edições do arquivo (volta ao que está no staging/HEAD) |
| `git restore .` | Descarta todas as edições não preparadas da pasta atual |
| `--staged`, `-S` | Tira do staging, **mantendo** as edições no arquivo |
| `--worktree`, `-W` | Restaura o arquivo no disco (é o padrão sem `--staged`) |
| `--staged --worktree` | Tira do staging **e** descarta as edições |
| `--source=<commit>`, `-s` | Restaura a partir de um commit específico |
| `-p`, `--patch` | Escolhe trechos interativamente |
| `--ours` / `--theirs` | Em conflitos, fica com um dos lados |

## Mapa do que cada forma faz
```mermaid
flowchart LR
    H[(Commit<br/>HEAD)] -- "restore --staged<br/>(inverso do add)" --- S[Staging]
    S -- "restore<br/>(descarta edições)" --- W[Diretório de trabalho]
    H -. "restore --source=HEAD<br/>--staged --worktree" .-> W
```

## Exemplos reais
**1. Descartar edições de um arquivo**
```bash
$ git status -s
 M README.md
$ git restore README.md
$ git status -s
```
(Sem saída: tudo limpo.)

**2. Tirar do staging (sem perder a edição)**
```bash
$ git add app.py
$ git restore --staged app.py
$ git status -s
 M app.py
```

**3. Recuperar um arquivo apagado**
```bash
$ rm login.py
$ git restore login.py
```

**4. Trazer uma versão antiga do arquivo**
```bash
$ git restore --source=3f2a9c1 README.md
$ git status -s
 M README.md
```
Revise com `git diff` e faça commit se quiser manter.

**5. Desfazer tudo de um arquivo: staging e disco**
```bash
$ git restore --staged --worktree app.py
```

**6. Escolher trechos**
```bash
$ git restore -p app.py
@@ -1,3 +1,4 @@
...
Discard this hunk from worktree [y,n,q,a,d,j,J,g,/,e,?]?
```

## Erros comuns
> [!warning] **É irreversível para edições não commitadas**
> `git restore arquivo` apaga as edições do disco. Não há lixeira nem reflog para o que nunca foi commitado ou preparado. Confira com `git diff arquivo` antes.

> [!warning] `error: pathspec 'x' did not match any file(s) known to git`
> O Git não conhece esse caminho no ponto de origem. Verifique o nome e se o arquivo existe no commit usado em `--source`.

> [!warning] `git restore` não funciona em arquivo não rastreado
> Arquivos *untracked* não têm versão para restaurar. Para apagá-los, veja [[git clean]].

## Dicas
> [!tip] restore ≠ reset
> `restore` mexe em **arquivos**; `reset` mexe em **ponteiros de branch** (e opcionalmente arquivos). Veja [[git reset]].

> [!tip] Na dúvida, `--staged` primeiro
> Se você só quer "desfazer o `git add`", `restore --staged` é seguro: não toca no conteúdo.

Próximo: [[git reset]]

---
⬅️ Voltar ao MOC: [[MOC 06 - Desfazendo Mudanças]]
