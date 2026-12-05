---
titulo: "git cherry-pick"
aliases:
  - "cherry-pick"
  - "Backport"
tags:
  - "gitgithub"
  - "git-avancado"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[git revert]]"
  - "[[Hotfixes e release branches]]"
  - "[[git rebase]]"
---
# git cherry-pick

> [!info] Para que serve
> **Copia** o efeito de um (ou mais) commit(s) de qualquer lugar para a branch atual, criando **novos commits** com o mesmo conteúdo.

```mermaid
gitGraph
    commit id: "A"
    branch release
    checkout release
    commit id: "R1"
    checkout main
    commit id: "B"
    commit id: "C (bugfix)"
    checkout release
    cherry-pick id: "C (bugfix)"
```

## Sintaxe
```bash
git cherry-pick [<opções>] <commit>...
git cherry-pick <início>^..<fim>
git cherry-pick --continue | --skip | --abort
```

## Opções principais
| Opção | O que faz |
|---|---|
| `<commit>` | O commit a copiar |
| `A^..B` | Intervalo de commits, de A até B (inclusive) |
| `-x` | Acrescenta `(cherry picked from commit <hash>)` à mensagem |
| `-n`, `--no-commit` | Aplica as mudanças sem commitar |
| `-e`, `--edit` | Edita a mensagem |
| `-m <N>` | Em commits de **merge**: número do pai (normalmente `1`) |
| `--continue` / `--skip` / `--abort` | Controle durante conflitos |

## Exemplos reais
**1. Levar uma correção para uma release**
```bash
$ git switch release/1.3
$ git cherry-pick -x 5f4e3d2
[release/1.3 8a9b0c1] Corrige cálculo de desconto
 Date: Tue Nov 17 15:00:00 2026 -0300
 1 file changed, 2 insertions(+), 1 deletion(-)
```

**2. Vários commits**
```bash
$ git cherry-pick 9e8d7c6 5f4e3d2
$ git cherry-pick 9e8d7c6^..5f4e3d2
```

**3. Só aplicar, sem commitar**
```bash
$ git cherry-pick -n 5f4e3d2
$ git status -s
 M calculo.py
```

**4. Conflito**
```bash
$ git cherry-pick 5f4e3d2
Auto-merging calculo.py
CONFLICT (content): Merge conflict in calculo.py
error: could not apply 5f4e3d2... Corrige cálculo de desconto
hint: After resolving the conflicts, mark them with
hint: "git add/rm <pathspec>", then run
hint: "git cherry-pick --continue".
hint: You can instead skip this commit with "git cherry-pick --skip".
hint: To abort and get back to the state before "git cherry-pick",
hint: run "git cherry-pick --abort".
```
Resolva como em [[Resolvendo conflitos de merge]], `git add` e `git cherry-pick --continue`.

**5. Commit feito na branch errada**
```bash
$ git switch feature/correta
$ git cherry-pick 7d1e4b2
$ git switch main
$ git reset --hard HEAD~1       # só se o commit NÃO foi publicado
```

## Quando usar (e quando evitar)
| ✅ Bom para | ⚠️ Cuidado |
|---|---|
| *Backports* de correções para releases antigas | Cria **commits duplicados** (mesmo conteúdo, hashes diferentes) |
| Resgatar um commit de uma branch abandonada | Pode causar conflitos ao mesclar as duas branches depois |
| Mover um commit para a branch certa | Para trazer **muitos** commits, prefira merge ou rebase |

## Erros comuns
> [!warning] `error: commit X is a merge but no -m option was given.`
> Informe qual pai manter: `git cherry-pick -m 1 <hash>`.

> [!warning] `The previous cherry-pick is now empty`
> As mudanças já existem na branch. Use `git cherry-pick --skip`.

> [!warning] Bug "voltou" depois do merge
> Se você corrigiu na `release` com cherry-pick e na `main` com outro commit, certifique-se de que a correção exista nas duas linhas.

## Dicas
> [!tip] Rastreabilidade
> `-x` deixa a origem registrada na mensagem: ótimo para auditoria de *backports*.

Próximo: [[git bisect]]

---
⬅️ Voltar ao MOC: [[MOC 14 - Git Avançado]]
