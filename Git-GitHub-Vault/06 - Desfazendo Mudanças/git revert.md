---
titulo: "git revert"
aliases:
  - "Reverter commit"
tags:
  - "gitgithub"
  - "desfazer"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[git reset]]"
  - "[[Reescrita segura do histórico]]"
  - "[[Fast-forward vs merge commit]]"
---
# git revert

> [!info] Para que serve
> Cria um **novo commit que desfaz o efeito** de um commit anterior, **sem apagar nem reescrever o histórico**. É a forma segura de desfazer algo **já publicado**.

```mermaid
gitGraph
    commit id: "A"
    commit id: "B (bug)"
    commit id: "C"
    commit id: "Revert B" type: REVERSE
```

## Sintaxe
```bash
git revert [<opções>] <commit>...
git revert --continue | --abort
```

## Opções principais
| Opção | O que faz |
|---|---|
| `<commit>` | Commit cujo efeito será desfeito |
| `-n`, `--no-commit` | Aplica a reversão mas **não commita** (permite juntar várias) |
| `--no-edit` | Usa a mensagem padrão sem abrir o editor |
| `-m <N>` | Em commits de **merge**: qual pai é a "linha principal" (normalmente `1`) |
| `A..B` | Reverte um intervalo de commits |
| `--continue` / `--abort` | Segue / cancela após conflito |

## Exemplos reais
**1. Reverter um commit**
```bash
$ git revert 7d1e4b2
[main e5f6a7b] Revert "Adiciona tela de login"
 Date: Wed Nov 18 11:20:03 2026 -0300
 1 file changed, 3 deletions(-)
 delete mode 100644 login.py
```
O histórico agora tem **dois** commits: o original e o que o desfaz.
```bash
$ git log --oneline
e5f6a7b (HEAD -> main) Revert "Adiciona tela de login"
7d1e4b2 Adiciona tela de login
3f2a9c1 Adiciona README
```

**2. Reverter sem commitar (para combinar com outros ajustes)**
```bash
$ git revert --no-commit 7d1e4b2
$ git status -s
D  login.py
$ git commit -m "Remove login enquanto corrigimos a vulnerabilidade"
```

**3. Reverter vários commits seguidos**
```bash
$ git revert --no-edit HEAD~2..HEAD
```

**4. Reverter um merge**
```bash
$ git revert -m 1 a1b2c3d
[main f7a8b9c] Revert "Merge branch 'feature/busca'"
```
`-m 1` diz: "mantenha a linha do **primeiro pai** (a `main`) e desfaça o que veio da feature".

**5. Reverter o revert (reaplicar)**
```bash
$ git revert e5f6a7b
[main 0a1b2c3] Revert "Revert "Adiciona tela de login""
```

## Erros comuns
> [!warning] `error: commit a1b2c3d is a merge but no -m option was given.`
> Para reverter merges você precisa informar `-m 1` (ou `-m 2`).

> [!warning] Conflitos ao reverter
> Se o código mudou depois do commit original, a reversão pode conflitar. Resolva como em [[Resolvendo conflitos de merge]], depois `git add` e `git revert --continue`.

> [!warning] Armadilha do merge revertido
> Depois de reverter um merge, **fazer o merge da mesma branch de novo não traz de volta** as mudanças antigas (o Git acha que já estão integradas). Reverta o revert, ou faça merge de uma branch nova.

## Revert vs reset
| | `revert` | `reset` |
|---|---|---|
| Histórico | **Preserva** (adiciona commit) | **Reescreve** (apaga commits) |
| Seguro após push | ✅ | ❌ |
| Rastro do que aconteceu | ✅ | ❌ |
| Uso típico | Desfazer algo em produção | Limpar trabalho local |

## Dicas
> [!tip] Regra prática
> Publicado? `revert`. Só local? `reset` (ou `amend`/`rebase -i`).

Próximo: [[git reflog]]

---
⬅️ Voltar ao MOC: [[MOC 06 - Desfazendo Mudanças]]
