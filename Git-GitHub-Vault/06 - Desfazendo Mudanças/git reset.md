---
titulo: "git reset"
aliases:
  - "reset --hard"
  - "reset --soft"
  - "Voltar commits"
tags:
  - "gitgithub"
  - "desfazer"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[git restore]]"
  - "[[git revert]]"
  - "[[git reflog]]"
  - "[[Reescrita segura do histórico]]"
---
# git reset

> [!info] Para que serve
> Move a **branch atual** (e HEAD) para outro commit e, conforme o modo, ajusta também o staging e o diretório de trabalho. É o comando de "voltar no tempo".

## Sintaxe
```bash
git reset [--soft | --mixed | --hard] [<commit>]
git reset [<commit>] -- <caminho>...      # só o staging, de arquivos
```

## Os três modos
```mermaid
flowchart LR
    A["Commit<br/>(HEAD / branch)"] --> B["Staging<br/>(index)"] --> C["Diretório<br/>de trabalho"]
```

| Modo | Move HEAD/branch | Reseta o staging | Reseta o diretório de trabalho |
|---|:---:|:---:|:---:|
| `--soft` | ✅ | ❌ | ❌ |
| `--mixed` (padrão) | ✅ | ✅ | ❌ |
| `--hard` | ✅ | ✅ | ✅ ⚠️ |

- **`--soft`**: desfaz o commit, mas deixa tudo **preparado** para recommitar.
- **`--mixed`**: desfaz o commit e o `add`, mas mantém as **edições** nos arquivos.
- **`--hard`**: desfaz o commit, o `add` **e apaga as edições**.

## Exemplos reais
Estado inicial:
```bash
$ git log --oneline
7d1e4b2 (HEAD -> main) Adiciona tela de login
3f2a9c1 Adiciona README
```

**1. `--soft`: refazer o commit**
```bash
$ git reset --soft HEAD~1
$ git status -s
A  login.py
```
O commit sumiu, mas `login.py` continua no staging. Edite a mensagem e commite de novo.

**2. `--mixed`: desfazer commit e add, manter arquivos**
```bash
$ git reset HEAD~1
$ git status -s
?? login.py
```
(Em arquivos já rastreados, aparece como ` M`.)

**3. `--hard`: voltar de verdade, descartando tudo**
```bash
$ git reset --hard HEAD~1
HEAD is now at 3f2a9c1 Adiciona README
```
> [!warning] Edições não commitadas são perdidas
> Os arquivos modificados e preparados são sobrescritos. Os **commits** descartados ainda podem ser recuperados pelo reflog.

**4. Tirar um arquivo do staging (forma antiga)**
```bash
$ git reset app.py
Unstaged changes after reset:
M	app.py
```
Hoje prefira `git restore --staged app.py` ([[git restore]]).

**5. Voltar ao estado do remoto**
```bash
$ git fetch origin
$ git reset --hard origin/main
HEAD is now at a1b2c3d Atualiza documentação
```

**6. Desfazer o último merge ainda não publicado**
```bash
$ git reset --hard ORIG_HEAD
```
`ORIG_HEAD` guarda a posição de HEAD antes de operações como merge, rebase e reset.

**7. Recuperar-se de um `reset --hard` errado**
```bash
$ git reflog
3f2a9c1 HEAD@{0}: reset: moving to HEAD~1
7d1e4b2 HEAD@{1}: commit: Adiciona tela de login
$ git reset --hard 7d1e4b2
HEAD is now at 7d1e4b2 Adiciona tela de login
```
Veja [[git reflog]].

## Erros comuns
> [!warning] `reset` em commits já publicados
> Mover a branch para trás e dar push exige force e quebra o histórico de quem já baixou. Para desfazer algo **publicado**, use [[git revert]].

> [!warning] `fatal: ambiguous argument 'HEAD~5': unknown revision or path not in the working tree.`
> Não há 5 commits para trás. Confira com `git log --oneline`.

> [!warning] `git reset --hard` com edições valiosas
> Se tiver dúvida, antes: `git stash` ou faça um commit temporário. Dá para recuperar um commit; edições soltas, não.

## Dicas
> [!tip] Antes de um `--hard`, rode `git status` e `git diff`
> Veja exatamente o que será perdido.

> [!tip] "Desfazer o último commit mantendo o trabalho"
> `git reset --soft HEAD~1` (continua preparado) ou `git reset HEAD~1` (volta a ser edição solta).

Próximo: [[git revert]]

---
⬅️ Voltar ao MOC: [[MOC 06 - Desfazendo Mudanças]]
