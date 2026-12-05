---
titulo: "Repositório local e remoto"
aliases:
  - "Local vs remoto"
  - "Remote"
  - "origin"
tags:
  - "gitgithub"
  - "fundamentos"
  - "remoto"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[Git vs GitHub]]"
  - "[[As três áreas do Git]]"
  - "[[MOC 07 - Repositórios Remotos]]"
---
# Repositório local e remoto

## Repositório local
Pasta no seu computador com uma subpasta oculta `.git` que guarda todo o histórico. Você cria com `git init` ou `git clone`.

## Repositório remoto
Cópia do repositório hospedada em outro lugar (GitHub, GitLab, servidor próprio, até outra pasta do disco). Serve para **compartilhar** e **fazer backup**.

## Nomes convencionais
| Nome | Significado |
|---|---|
| `origin` | O remoto de onde você clonou, ou para onde publica por padrão |
| `upstream` | Em forks, o repositório **original** do projeto |
| `main` | Branch principal local |
| `origin/main` | Cópia local da `main` do remoto (branch de rastreamento remoto) |

## Quatro operações essenciais
```mermaid
flowchart LR
    R[(Remoto<br/>origin)]
    L[(Local)]
    R -- git clone --> L
    L -- git push --> R
    R -- git fetch --> L
    R -- git pull --> L
```

| Comando | O que faz |
|---|---|
| `git clone <url>` | Copia o repositório remoto inteiro para o seu computador |
| `git push` | Envia seus commits para o remoto |
| `git fetch` | Baixa novidades do remoto **sem** mexer nos seus arquivos |
| `git pull` | `fetch` + integração na branch atual |

> [!example] Ciclo típico de trabalho
> ```bash
> $ git clone https://github.com/<usuario>/<repo>.git
> $ cd <repo>
> # edita arquivos...
> $ git add .
> $ git commit -m "Descreve a mudança"
> $ git push
> ```

> [!info] Não existe "dono" técnico
> Para o Git, o repositório remoto é só mais um repositório. A ideia de "oficial" é uma **convenção da equipe**.

Os comandos de remotos são detalhados em [[MOC 07 - Repositórios Remotos]].

Próximo: [[Terminal básico para Git]]

---
⬅️ Voltar ao MOC: [[MOC 01 - Fundamentos]]
