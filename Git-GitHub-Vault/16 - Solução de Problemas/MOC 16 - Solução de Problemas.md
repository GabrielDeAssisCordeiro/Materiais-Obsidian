---
titulo: "MOC 16 - Solução de Problemas"
aliases: []
tags:
  - "gitgithub"
  - "solucao-de-problemas"
tipo: "moc"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Home - Git e GitHub]]"
  - "[[MOC 15 - Boas Práticas]]"
  - "[[MOC 17 - Projetos Práticos]]"
---
# MOC 16 - Solução de Problemas

> [!abstract] Objetivo da pasta
> Reconhecer mensagens de erro comuns, entender a **causa** e aplicar a **solução** mais segura.

## Notas por tema
| Nota | Erros que cobre |
|---|---|
| [[Erros de autenticação e permissão]] | `Permission denied (publickey)`, `Authentication failed`, `403`, SSO, host key |
| [[Erros de push]] | `rejected`, `no upstream`, `GH006`, `GH007`, `GH013`, arquivo > 100 MB |
| [[Erros de pull e merge]] | `divergent branches`, `unrelated histories`, `MERGE_HEAD`, conflitos |
| [[Erros de rebase]] | `rebase-merge directory`, `could not apply`, `--abort` |
| [[Erros de commit e identidade]] | `Author identity unknown`, mensagem vazia, GPG, hooks |
| [[Erros de repositório e arquivos]] | `not a git repository`, `index.lock`, `dubious ownership`, CRLF, `.gitignore` |
| [[Erros de branches e HEAD]] | `detached HEAD`, troca bloqueada, branch não encontrada |
| [[Desempenho e tamanho do repositório]] | `status` lento, clones grandes, limpar histórico |
| [[Problemas no GitHub, Actions e Pages]] | Workflow não dispara, PR bloqueado, Pages 404 |
| [[Guia de diagnóstico]] | Método, comandos verbosos, reclone seguro |

Relacionados: [[Recuperar commits perdidos]] · [[Guia - como desfazer cada situação]] · [[git reflog]]

## Os 10 erros mais comuns
| # | Mensagem | Solução rápida |
|---|---|---|
| 1 | `Author identity unknown` | `git config --global user.name/email` |
| 2 | `Permission denied (publickey)` | Cadastrar/carregar chave SSH |
| 3 | `Authentication failed` (HTTPS) | Usar token, não senha |
| 4 | `rejected ... fetch first` | `git pull --rebase` e `git push` |
| 5 | `no upstream branch` | `git push -u origin <branch>` |
| 6 | `divergent branches` | Definir `pull.rebase` / escolher merge ou rebase |
| 7 | `CONFLICT (content)` | Editar, `git add`, `git commit` |
| 8 | `detached HEAD` | `git switch -c <nome>` |
| 9 | `index.lock: File exists` | Confirmar que não há Git rodando e remover o lock |
| 10 | `not a git repository` | `cd` para a pasta certa ou `git init` |

## Árvore de decisão
```mermaid
flowchart TD
    E[Erro] --> A{Envolve rede<br/>ou login?}
    A -- Sim --> A1[Autenticação]
    A -- Não --> B{push/pull?}
    B -- push --> B1[Erros de push]
    B -- pull/merge --> B2[Erros de pull e merge]
    B -- Não --> C{Rebase em andamento?}
    C -- Sim --> C1[Erros de rebase]
    C -- Não --> D{Commit?}
    D -- Sim --> D1[Commit e identidade]
    D -- Não --> F[Repositório, branches ou diagnóstico]
```

## Checklist de conclusão
- [ ] Reproduzi e resolvi um conflito de merge e de rebase
- [ ] Recuperei um commit com o reflog
- [ ] Diagnostiquei um erro de SSH com `ssh -vT`
- [ ] Sei sair de um rebase/merge travado
- [ ] Fiz um reclone seguro seguindo o guia

> [!tip] Próxima pasta
> Pratique tudo em projetos reais: [[MOC 17 - Projetos Práticos]].

---
⬅️ Voltar à [[Home - Git e GitHub]] · Anterior: [[MOC 15 - Boas Práticas]]
