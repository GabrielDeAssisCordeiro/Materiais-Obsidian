---
titulo: "git fetch"
aliases:
  - "Buscar do remoto"
tags:
  - "gitgithub"
  - "remoto"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[git pull]]"
  - "[[git remote]]"
  - "[[Branches de rastreamento e upstream]]"
---
# git fetch

> [!info] Para que serve
> **Baixa** commits, branches e tags do remoto e atualiza as referências `origin/*` — **sem mexer** na sua branch atual nem nos seus arquivos. É a forma segura de "ver o que mudou lá".

```mermaid
flowchart LR
    R[(origin<br/>GitHub)] -- git fetch --> RT["origin/main<br/>(cópia local de leitura)"]
    RT -. "git merge / rebase" .-> L["main<br/>(sua branch)"]
```

## Sintaxe
```bash
git fetch [<remoto>] [<branch>] [<opções>]
```

## Opções principais
| Opção | O que faz |
|---|---|
| (sem nada) | Busca do remoto da branch atual (normalmente `origin`) |
| `--all` | Busca de **todos** os remotos |
| `-p`, `--prune` | Remove referências locais a branches apagadas no remoto |
| `--tags` | Busca todas as tags |
| `--depth <n>` | Aprofunda ou limita o histórico |
| `--unshallow` | Converte um clone raso em completo |
| `origin <branch>` | Busca só uma branch |

## Exemplo real
```bash
$ git fetch
remote: Enumerating objects: 5, done.
remote: Counting objects: 100% (5/5), done.
remote: Compressing objects: 100% (2/2), done.
remote: Total 3 (delta 1), reused 3 (delta 1), pack-reused 0
Unpacking objects: 100% (3/3), 1.02 KiB | 1.02 MiB/s, done.
From github.com:anasouza/meu-projeto
   7d1e4b2..a1b2c3d  main          -> origin/main
 * [new branch]      feature/busca -> origin/feature/busca
```
Leitura: a `origin/main` avançou de `7d1e4b2` para `a1b2c3d`; uma branch nova apareceu.

**Inspecionar antes de integrar**
```bash
$ git log main..origin/main --oneline      # o que chegou
a1b2c3d Atualiza documentação
$ git diff main origin/main --stat
 README.md | 2 ++
 1 file changed, 2 insertions(+)
```

**Integrar depois de revisar**
```bash
$ git merge origin/main          # ou: git rebase origin/main
```

**Limpar referências antigas**
```bash
$ git fetch --prune
From github.com:anasouza/meu-projeto
 - [deleted]         (none)     -> origin/feature/antiga
```

## Fetch vs pull
| | `fetch` | `pull` |
|---|---|---|
| Baixa novidades | ✅ | ✅ |
| Altera sua branch/arquivos | ❌ | ✅ (merge ou rebase) |
| Risco de conflito imediato | Nenhum | Possível |
| Equivale a | — | `fetch` + `merge`/`rebase` |

## Erros comuns
> [!warning] `fatal: couldn't find remote ref x`
> A branch ou tag não existe no remoto. Verifique o nome com `git ls-remote origin`.

> [!warning] "Não vejo as novas branches"
> Rode `git fetch` e depois `git branch -r` (ou `-a`).

## Dicas
> [!tip] Rotina saudável
> Rode `git fetch` antes de começar o dia e antes de dar `push`. Configure `fetch.prune = true` ([[Branch padrão e opções iniciais]]).

> [!tip] Fetch nunca "quebra" nada
> Como não altera seus arquivos, é seguro rodar a qualquer momento.

Próximo: [[git pull]]

---
⬅️ Voltar ao MOC: [[MOC 07 - Repositórios Remotos]]
