---
titulo: "MOC 14 - Git Avançado"
aliases: []
tags:
  - "gitgithub"
tipo: "moc"
nivel: "avancado"
criado: "2026-11-18"
relacionados:
  - "[[Home - Git e GitHub]]"
  - "[[MOC 13 - Segurança]]"
  - "[[MOC 15 - Boas Práticas]]"
---
# MOC 14 - Git Avançado

> [!abstract] Objetivo da pasta
> Recursos poderosos do Git que resolvem problemas específicos e aumentam a produtividade.

## Notas
| Nota | Para que serve |
|---|---|
| [[git stash]] | Guardar edições temporariamente |
| [[git cherry-pick]] | Copiar commits entre branches |
| [[git bisect]] | Achar o commit que introduziu um bug |
| [[git worktree]] | Vários diretórios de trabalho, mesmo repositório |
| [[Submódulos do Git]] | Repositórios dentro de repositórios |
| [[Git hooks]] | Automação em eventos do Git |
| [[Sparse-checkout e clones parciais]] | Trabalhar com monorepos grandes |
| [[Git LFS]] | Versionar arquivos grandes |
| [[git blame e busca no histórico]] | Investigar a origem do código |
| [[Comandos úteis do dia a dia]] | `describe`, `archive`, `bundle`, `shortlog`, manutenção |

## Qual ferramenta para qual problema?
```mermaid
flowchart TD
    P[Problema] --> A{Tipo?}
    A -- "Preciso trocar de tarefa" --> A1["stash (curto)<br/>worktree (paralelo)"]
    A -- "Levar uma correção" --> A2[cherry-pick]
    A -- "Quando o bug surgiu?" --> A3[bisect]
    A -- "Quem mudou isto?" --> A4[blame / log -S]
    A -- "Repo gigante" --> A5[sparse-checkout / LFS]
    A -- "Validar antes de commitar" --> A6[hooks]
    A -- "Código de outro repo" --> A7[submodule / pacote]
```

## Cola rápida
```bash
git stash push -u -m "wip" && git stash pop
git cherry-pick -x <hash>
git bisect start HEAD v1.0.0 && git bisect run pytest -q
git worktree add ../hotfix -b hotfix/x main
git submodule update --init --recursive
git config core.hooksPath .githooks
git sparse-checkout set services/api
git lfs track "*.psd"
git blame -L 10,20 arquivo
```

## Checklist de conclusão
- [ ] Usei `stash` para trocar de tarefa sem commit
- [ ] Fiz `cherry-pick` de uma correção para outra branch
- [ ] Achei um bug com `git bisect run`
- [ ] Criei uma worktree para um hotfix
- [ ] Escrevi um hook `pre-commit` e compartilhei via `core.hooksPath`
- [ ] Configurei Git LFS em um repositório de teste

> [!tip] Próxima pasta
> Hábitos que mantêm tudo organizado: [[MOC 15 - Boas Práticas]].

---
⬅️ Voltar à [[Home - Git e GitHub]] · Anterior: [[MOC 13 - Segurança]]
