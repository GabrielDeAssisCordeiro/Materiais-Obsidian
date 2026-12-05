---
titulo: "MOC 07 - Repositórios Remotos"
aliases: []
tags:
  - "gitgithub"
  - "remoto"
tipo: "moc"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[Home - Git e GitHub]]"
  - "[[MOC 06 - Desfazendo Mudanças]]"
  - "[[MOC 08 - GitHub Fundamentos]]"
---
# MOC 07 - Repositórios Remotos

> [!abstract] Objetivo da pasta
> Sincronizar o seu trabalho com repositórios remotos: clonar, buscar, atualizar, enviar, marcar versões e publicar releases.

## Comandos
| Nota | Para que serve |
|---|---|
| [[git remote]] | Gerenciar remotos |
| [[git fetch]] | Baixar novidades **sem** integrar |
| [[git pull]] | Baixar **e** integrar |
| [[git push]] | Enviar commits |
| [[git tag]] | Marcar versões |

## Conceitos e guias
| Nota | Conteúdo |
|---|---|
| [[Branches de rastreamento e upstream]] | `origin/main`, upstream, ahead/behind |
| [[Releases com tags e GitHub Releases]] | Do `git tag` à página de release |
| [[Conectando um repositório local ao GitHub]] | Publicar um projeto existente |
| [[Autenticação - HTTPS vs SSH]] | Como o Git prova quem você é |
| [[Trabalhando com múltiplos remotos]] | Forks, `upstream`, espelhos, backups |

## Visão geral
```mermaid
flowchart LR
    R[(origin)]
    O["origin/main<br/>(local, só leitura)"]
    M["main<br/>(local)"]
    R -- fetch --> O
    O -- merge / rebase --> M
    R -- "pull = fetch + integrar" --> M
    M -- push --> R
```

## Cola rápida
```bash
git remote -v                     # ver remotos
git fetch --prune                 # buscar e limpar
git pull --ff-only                # atualizar sem merge acidental
git push -u origin minha-branch   # 1º push com upstream
git push --force-with-lease       # após reescrever (só em branch sua)
git tag -a v1.0.0 -m "msg" && git push origin v1.0.0
```

## Checklist de conclusão
- [ ] Conectei um projeto local ao GitHub e fiz `push`
- [ ] Sei a diferença entre `fetch` e `pull`
- [ ] Entendo `origin/main` vs `main` e o que é upstream
- [ ] Criei e enviei uma tag anotada
- [ ] Adicionei um remoto `upstream` e sincronizei

> [!tip] Próxima pasta
> Com o remoto configurado, explore a plataforma: [[MOC 08 - GitHub Fundamentos]].

---
⬅️ Voltar à [[Home - Git e GitHub]] · Anterior: [[MOC 06 - Desfazendo Mudanças]]
