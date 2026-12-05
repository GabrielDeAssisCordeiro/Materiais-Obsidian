---
titulo: "Branches de rastreamento e upstream"
aliases:
  - "upstream"
  - "tracking branch"
  - "origin/main"
tags:
  - "gitgithub"
  - "remoto"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[git push]]"
  - "[[git pull]]"
  - "[[git fetch]]"
  - "[[git branch]]"
---
# Branches de rastreamento e upstream

## Dois tipos de "branch" que parecem a mesma coisa
| Tipo | Exemplo | O que é |
|---|---|---|
| **Branch local** | `main` | Onde você trabalha e commita |
| **Branch de rastreamento remoto** | `origin/main` | Cópia **somente leitura** do estado da `main` no remoto, atualizada por `git fetch` |

Você nunca edita `origin/main` diretamente; ela só muda quando você se comunica com o remoto (`fetch`, `pull`, `push`).

```mermaid
flowchart LR
    subgraph Remoto
        RM["main (no GitHub)"]
    end
    subgraph Seu computador
        OM["origin/main<br/>(rastreamento)"]
        LM["main<br/>(local)"]
    end
    RM -- fetch --> OM
    OM -. "upstream" .- LM
    LM -- push --> RM
```

## Upstream
O **upstream** de uma branch local é a branch remota com a qual ela está vinculada. Com um upstream, `git pull`, `git push` e `git status` sabem para onde olhar.

```bash
$ git branch -vv
* main          7d1e4b2 [origin/main] Adiciona tela de login
  feature/busca 9e8d7c6 [origin/feature/busca: ahead 2] Implementa busca
  rascunho      4a5b6c7 Teste local
```
- `[origin/main]`: em dia com o remoto.
- `ahead 2`: **2 commits locais** ainda não enviados.
- `behind 1`: 1 commit no remoto que você ainda não tem.
- `ahead 2, behind 1`: divergiram.
- Sem colchetes: **sem upstream**.

## Definir o upstream
```bash
$ git push -u origin feature/busca                       # ao enviar pela 1ª vez
$ git branch --set-upstream-to=origin/feature/busca      # numa branch existente
branch 'feature/busca' set up to track 'origin/feature/busca'.
$ git branch -u origin/main                              # forma curta
```
Remover: `git branch --unset-upstream`.

## O que o `git status` diz
```bash
$ git status
On branch feature/busca
Your branch is ahead of 'origin/feature/busca' by 2 commits.
  (use "git push" to publish your local commits)
```
Outras variações:
```text
Your branch is up to date with 'origin/main'.
Your branch is behind 'origin/main' by 1 commit, and can be fast-forwarded.
Your branch and 'origin/main' have diverged,
and have 2 and 1 different commits each, respectively.
```

## Atalhos úteis
| Atalho | Significa |
|---|---|
| `@{u}` ou `@{upstream}` | O upstream da branch atual |
| `git log @{u}..` | Commits locais ainda **não enviados** |
| `git log ..@{u}` | Commits remotos que você **ainda não tem** |
| `git diff @{u}` | Diferença entre você e o upstream |

## Criando uma branch local a partir de uma remota
```bash
$ git fetch
$ git switch feature/remota
branch 'feature/remota' set up to track 'origin/feature/remota'.
Switched to a new branch 'feature/remota'
```

## `push.default`
Define o que `git push` (sem argumentos) faz. O padrão atual é `simple`: envia a branch atual **para a branch de mesmo nome do upstream**, e recusa se os nomes forem diferentes.

> [!tip] Menos digitação
> `git config --global push.autoSetupRemote true` faz o primeiro `git push` já criar o upstream.

> [!warning] `origin/main` pode estar desatualizada
> Ela só reflete a **última vez que você fez fetch**. Rode `git fetch` para ver o estado real do remoto.

Próximo: [[git tag]]

---
⬅️ Voltar ao MOC: [[MOC 07 - Repositórios Remotos]]
