---
titulo: "MOC 05 - Rebase e Histórico"
aliases: []
tags:
  - "gitgithub"
  - "rebase"
  - "historico"
tipo: "moc"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Home - Git e GitHub]]"
  - "[[MOC 04 - Branches e Merge]]"
  - "[[MOC 06 - Desfazendo Mudanças]]"
---
# MOC 05 - Rebase e Histórico

> [!abstract] Objetivo da pasta
> Entender como reescrever o histórico para deixá-lo claro, e saber **quando isso é seguro**.

## Notas
| Nota | Conteúdo |
|---|---|
| [[Merge vs rebase]] | Duas formas de integrar, dois históricos |
| [[git rebase]] | Reaplicar commits sobre outra base, `--onto`, conflitos |
| [[Rebase interativo]] | `pick`, `reword`, `edit`, `squash`, `fixup`, `drop` |
| [[Squash e fixup]] | Juntar commits, `--fixup` e `--autosquash` |
| [[git commit --amend]] | Corrigir o último commit |
| [[Reescrita segura do histórico]] | Regra de ouro, `--force-with-lease`, backups |

## Mapa de decisão
```mermaid
flowchart TD
    A[Preciso mexer no histórico] --> B{Só o último commit?}
    B -- Sim --> C[git commit --amend]
    B -- Não --> D{Commits recentes<br/>ainda locais?}
    D -- Sim --> E[git rebase -i]
    D -- Não --> F{Já publicados<br/>e compartilhados?}
    F -- Sim --> G[git revert]
    F -- Não --> H[rebase + force-with-lease]
```

## Cola rápida
```bash
git rebase main                      # reaplica sobre a main
git rebase -i HEAD~4                 # edita os últimos 4 commits
git commit --fixup <hash>            # ajuste para um commit antigo
git rebase -i --autosquash <base>    # aplica os fixups
git rebase --abort                   # desiste
git push --force-with-lease          # envia histórico reescrito
```

## Checklist de conclusão
- [ ] Sei explicar a diferença entre merge e rebase
- [ ] Fiz um rebase interativo com `squash` e `reword`
- [ ] Sei por que não se faz rebase de branches compartilhadas
- [ ] Sei usar `--force-with-lease` e criar um backup antes

> [!tip] Próxima pasta
> Quando algo der errado, [[MOC 06 - Desfazendo Mudanças]] mostra como voltar atrás.

---
⬅️ Voltar à [[Home - Git e GitHub]] · Anterior: [[MOC 04 - Branches e Merge]]
