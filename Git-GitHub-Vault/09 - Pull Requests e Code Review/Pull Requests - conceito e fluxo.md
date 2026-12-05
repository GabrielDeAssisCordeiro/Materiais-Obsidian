---
titulo: "Pull Requests: conceito e fluxo"
aliases:
  - "Pull Request"
  - "PR"
  - "Merge Request"
  - "Pull Requests: conceito e fluxo"
tags:
  - "gitgithub"
  - "pull-request"
  - "github"
  - "workflow"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[Criando um Pull Request]]"
  - "[[Code review]]"
  - "[[Estratégias de merge em Pull Requests]]"
  - "[[Forks]]"
---
# Pull Requests: conceito e fluxo

> [!info] Definição
> Um **Pull Request (PR)** é um **pedido para integrar** as mudanças de uma branch em outra (normalmente na `main`), com espaço para **discussão, revisão de código e verificações automáticas** antes do merge. O nome vem de "peço que você *puxe* (pull) minhas mudanças".

> [!note] Não é um recurso do Git
> PR é uma funcionalidade do **GitHub** (no GitLab, *Merge Request*). O Git só conhece branches e merges. Veja [[Git vs GitHub]].

## Para que servem
- **Revisão por pares**: outra pessoa lê o código antes de entrar.
- **Qualidade**: testes e linters rodam automaticamente (CI).
- **Documentação**: a discussão fica registrada junto às mudanças.
- **Controle**: regras de aprovação protegem a `main` ([[Proteção de branch e rulesets]]).

## Anatomia do PR
| Elemento | Descrição |
|---|---|
| **Base** | A branch que **recebe** as mudanças (ex.: `main`) |
| **Compare / head** | A branch com as suas mudanças (ex.: `feature/busca`) |
| **Título e descrição** | O que mudou e por quê |
| **Reviewers** | Quem foi convidado a revisar |
| **Labels, assignees, milestone, projects** | Organização |
| **Checks** | Resultado dos workflows de CI |
| **Abas** | *Conversation*, *Commits*, *Checks*, *Files changed* |

## Fluxo completo
```mermaid
sequenceDiagram
    participant D as Dev
    participant GH as GitHub
    participant R as Revisor
    participant CI as CI (Actions)
    D->>D: git switch -c feature/busca
    D->>D: commits
    D->>GH: git push -u origin feature/busca
    D->>GH: Abre o Pull Request
    GH->>CI: Dispara checks
    CI-->>GH: ✅ / ❌
    R->>GH: Revisa (comenta, pede mudanças)
    D->>GH: Novos commits na mesma branch
    R->>GH: Approve
    D->>GH: Merge
    GH->>GH: Apaga a branch
    D->>D: git switch main && git pull
```

## Passo a passo resumido
1. Crie uma **branch** a partir da `main` atualizada.
2. Faça commits pequenos e claros.
3. **Envie** a branch (`git push -u origin ...`).
4. **Abra o PR** ([[Criando um Pull Request]]).
5. Aguarde **CI** e **revisão** ([[Code review]]).
6. Responda aos comentários com novos commits.
7. Com aprovação e checks verdes, faça o **merge** ([[Estratégias de merge em Pull Requests]]).
8. **Apague a branch** e atualize a `main` local.

```bash
$ git switch main
$ git pull --ff-only
$ git branch -d feature/busca
```

## PR em fork
Quando você não tem permissão de escrita no repositório, o PR vai da branch do **seu fork** para o repositório original (`base repository`). Veja [[Forks]].

## Estados de um PR
| Estado | Significado |
|---|---|
| **Draft** | Rascunho; ainda não pronto para revisão |
| **Open** | Aberto, em revisão |
| **Approved** / **Changes requested** | Resultado de revisões |
| **Merged** | Integrado |
| **Closed** | Fechado sem merge |

> [!tip] Abra cedo, como rascunho
> Um PR *draft* pede opinião sobre a abordagem antes de gastar tempo polindo.

Próximo: [[Criando um Pull Request]]

---
⬅️ Voltar ao MOC: [[MOC 09 - Pull Requests e Code Review]]
