---
titulo: "Squash e fixup"
aliases:
  - "Squash"
  - "Fixup"
  - "autosquash"
tags:
  - "gitgithub"
  - "rebase"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Rebase interativo]]"
  - "[[git merge]]"
  - "[[git commit --amend]]"
  - "[[MOC 09 - Pull Requests e Code Review]]"
---
# Squash e fixup

> [!info] Ideia
> **Squash** é combinar vários commits em um só. Serve para transformar uma sequência de passos intermediários ("wip", "ajuste", "agora vai") em **um commit coeso**.

## Três maneiras de fazer squash
| Método | Quando usar |
|---|---|
| `rebase -i` com `squash`/`fixup` | Commits locais, antes de publicar |
| `git merge --squash <branch>` | Ao integrar uma branch inteira como um commit só |
| *Squash and merge* no GitHub | Ao concluir um Pull Request |

## 1. Squash/fixup no rebase interativo
| | `squash` | `fixup` |
|---|---|---|
| Junta ao commit anterior | ✅ | ✅ |
| Mensagem | Combina as duas (você edita) | **Mantém só a do anterior** |

```text
pick 3f2a9c1 Adiciona busca
squash 9e8d7c6 Ajusta busca
fixup 5f4e3d2 Corrige typo
```
Com `squash`, o editor mostra as mensagens combinadas para você reescrever:
```text
# This is a combination of 2 commits.
# This is the 1st commit message:

Adiciona busca

# This is the commit message #2:

Ajusta busca
```

## 2. `--fixup` e `--autosquash` (fluxo elegante)
Quando perceber que um commit antigo precisa de um pequeno ajuste:

```bash
$ git log --oneline
7d1e4b2 Adiciona login
3f2a9c1 Adiciona busca

$ git add busca.py
$ git commit --fixup 3f2a9c1
[feature a9b8c7d] fixup! Adiciona busca
 1 file changed, 1 insertion(+)

$ git rebase -i --autosquash HEAD~3
```
O Git já reordena e marca o commit como `fixup` automaticamente:
```text
pick 3f2a9c1 Adiciona busca
fixup a9b8c7d fixup! Adiciona busca
pick 7d1e4b2 Adiciona login
```
Basta salvar e fechar. Para tornar automático: 
```bash
$ git config --global rebase.autoSquash true
```

## 3. `git merge --squash`
```bash
$ git switch main
$ git merge --squash feature/busca
Squash commit -- not updating HEAD
Automatic merge went well; stopped before committing as requested
$ git commit -m "Adiciona busca com filtros"
```
O histórico da `main` ganha **um** commit; a branch `feature/busca` continua com os commits originais (e pode ser apagada).

> [!warning] Após `--squash` o Git não sabe que houve merge
> Como não há commit de merge, `git branch --merged` **não** listará a feature. Apague a branch com `-D` depois de conferir.

## Squash vs histórico detalhado
| Vantagem do squash | Desvantagem |
|---|---|
| Histórico enxuto e legível | Perde os passos intermediários |
| Cada commit é uma unidade revertível | Commits grandes são mais difíceis de revisar depois (`bisect`) |
| Esconde commits "wip" | Atribuição de autoria múltipla se perde (use `Co-authored-by`) |

> [!tip] Regra prática
> Faça squash de **ruído** (wip, typos, ajustes), mas mantenha **commits lógicos** separados quando cada um conta uma parte da história.

> [!tip] Co-autoria
> Ao juntar trabalho de várias pessoas, acrescente no corpo da mensagem: `Co-authored-by: Nome <email@exemplo.com>`.

Próximo: [[git commit --amend]]

---
⬅️ Voltar ao MOC: [[MOC 05 - Rebase e Histórico]]
