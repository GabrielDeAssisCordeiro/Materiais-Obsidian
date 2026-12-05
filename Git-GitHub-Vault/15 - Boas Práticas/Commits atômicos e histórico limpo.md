---
titulo: "Commits atômicos e histórico limpo"
aliases:
  - "Atomic commits"
  - "Histórico limpo"
tags:
  - "gitgithub"
  - "boas-praticas"
  - "commit"
  - "historico"
tipo: "guia"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Mensagens de commit]]"
  - "[[git add]]"
  - "[[Rebase interativo]]"
  - "[[git bisect]]"
---
# Commits atômicos e histórico limpo

> [!info] Commit atômico
> É um commit com **uma única mudança lógica**, **completa** (compila e passa nos testes) e **descrita por uma mensagem verdadeira e curta**.

## Por que isso importa
| Benefício | Como aparece |
|---|---|
| **Revisão fácil** | Cada commit conta um passo |
| **Reversão cirúrgica** | `git revert <hash>` desfaz só aquilo ([[git revert]]) |
| **`bisect` certeiro** | Cada commit é testável ([[git bisect]]) |
| **`cherry-pick` limpo** | Leva só a correção ([[git cherry-pick]]) |
| **Blame útil** | Cada linha aponta para uma razão clara ([[git blame e busca no histórico]]) |

## Sinais de commits ruins
- Mensagem com "e": *"Adiciona busca **e** corrige login **e** muda cores"*.
- Commit gigante com dezenas de arquivos sem relação.
- Commit que **quebra o build** e o seguinte conserta.
- `wip`, `fix`, `fix2`, `agora vai`.

## Como fazer commits atômicos
**1. Separe os tipos de mudança**
| Tipo | Commit próprio |
|---|---|
| Refatoração/renomeação | ✅ (sem mudar comportamento) |
| Formatação em massa | ✅ (e adicione ao `.git-blame-ignore-revs`) |
| Nova funcionalidade | ✅ |
| Correção de bug | ✅ |
| Testes | Junto da mudança que cobrem, ou separados se grandes |
| Dependências | ✅ |

**2. Use `git add -p` para dividir um arquivo**
```bash
$ git add -p app.py
@@ -10,6 +10,8 @@
...
Stage this hunk [y,n,q,a,d,s,e,?]? y
@@ -40,3 +42,5 @@
Stage this hunk [y,n,q,a,d,s,e,?]? n
$ git commit -m "feat(busca): adiciona campo de busca"
$ git add -p app.py
$ git commit -m "fix(login): trata usuário vazio"
```

**3. Revise o que está no staging**
```bash
$ git diff --staged
$ git status -sb
```

**4. Commite com frequência e arrume depois**
Durante o trabalho, commits pequenos e imperfeitos (*checkpoints*) são ótimos. **Antes de abrir o PR**, organize:
```bash
$ git rebase -i origin/main     # squash, fixup, reword, reorder
```
Veja [[Rebase interativo]] e [[Squash e fixup]].

**5. Dividir um commit grande**
Use `edit` no rebase interativo e `git reset HEAD^` ([[Rebase interativo]]).

## Histórico limpo ≠ histórico apagado
| Faça | Evite |
|---|---|
| Reescrever commits **locais** antes de publicar | Reescrever branches **compartilhadas** ([[Reescrita segura do histórico]]) |
| Squash de ruído (typos, "wip") | Squash de trabalho que conta uma história útil |
| Mensagens claras | Esconder decisões importantes |

## Fluxo prático
```mermaid
flowchart LR
    A["Trabalho<br/>(commits pequenos e rápidos)"] --> B["Antes do PR:<br/>rebase -i"]
    B --> C["Commits lógicos<br/>com boas mensagens"]
    C --> D[PR + revisão]
    D --> E[Merge]
```

## Checklist antes de commitar
- [ ] Faz **uma coisa** só?
- [ ] O projeto **compila e testa**?
- [ ] A mensagem explica **o porquê**?
- [ ] Revisei o `git diff --staged`?
- [ ] Nenhum segredo, log de debug ou arquivo acidental?

> [!tip] Commits não são caros
> Dividir em mais commits custa quase nada e rende muito na manutenção.

Próximo: [[Convenções de nomes - branches, tags e remotos]]

---
⬅️ Voltar ao MOC: [[MOC 15 - Boas Práticas]]
