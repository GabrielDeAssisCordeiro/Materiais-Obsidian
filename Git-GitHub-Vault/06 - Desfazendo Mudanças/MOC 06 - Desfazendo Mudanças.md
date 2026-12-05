---
titulo: "MOC 06 - Desfazendo Mudanças"
aliases: []
tags:
  - "gitgithub"
  - "desfazer"
tipo: "moc"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Home - Git e GitHub]]"
  - "[[MOC 05 - Rebase e Histórico]]"
  - "[[MOC 07 - Repositórios Remotos]]"
---
# MOC 06 - Desfazendo Mudanças

> [!abstract] Objetivo da pasta
> Saber **desfazer quase qualquer erro** no Git, escolhendo o comando mais seguro para cada caso.

## Notas
| Nota | Conteúdo |
|---|---|
| [[git restore]] | Descartar edições e tirar arquivos do staging |
| [[git reset]] | Mover a branch: `--soft`, `--mixed`, `--hard` |
| [[git revert]] | Desfazer commits publicados sem reescrever histórico |
| [[git reflog]] | O registro de movimentos de HEAD |
| [[Recuperar commits perdidos]] | Cenários de recuperação passo a passo |
| [[git clean]] | Remover arquivos não rastreados |
| [[Guia - como desfazer cada situação]] | Tabela de decisão e receitas |

## Escolha rápida
```mermaid
flowchart LR
    A[Arquivo] --> A1[restore]
    B[Commit local] --> B1[amend / reset]
    C[Commit publicado] --> C1[revert]
    D[Perdi algo] --> D1[reflog]
```

## Cola rápida
```bash
git restore arquivo             # descarta edições
git restore --staged arquivo    # desfaz o add
git reset --soft HEAD~1         # desfaz o commit, mantém preparado
git reset --hard HEAD~1         # desfaz e descarta
git revert <hash>               # desfaz com novo commit
git reflog                      # encontra o que "sumiu"
git clean -nd                   # simula remoção de untracked
```

## Checklist de conclusão
- [ ] Sei descartar edições e desfazer um `add`
- [ ] Diferencio `reset --soft`, `--mixed` e `--hard`
- [ ] Sei por que `revert` é mais seguro em branches compartilhadas
- [ ] Recuperei um commit "perdido" usando o reflog

> [!tip] Próxima pasta
> Hora de trabalhar com outras pessoas: [[MOC 07 - Repositórios Remotos]].

---
⬅️ Voltar à [[Home - Git e GitHub]] · Anterior: [[MOC 05 - Rebase e Histórico]]
