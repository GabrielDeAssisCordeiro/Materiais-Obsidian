---
titulo: "Forking workflow"
aliases:
  - "Fluxo com forks"
tags:
  - "gitgithub"
  - "workflow"
  - "open-source"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Forks]]"
  - "[[Trabalhando com múltiplos remotos]]"
  - "[[Criando um Pull Request]]"
---
# Forking workflow

> [!info] Ideia
> Cada contribuidor trabalha no **seu próprio fork** (cópia no GitHub). O repositório original (*upstream*) só recebe mudanças por **Pull Requests**, aprovadas por quem mantém o projeto. É o fluxo padrão do **open source**.

```mermaid
flowchart LR
    UP[(upstream<br/>repositório oficial)]
    F1[(fork da Ana)]
    F2[(fork do João)]
    L1[Clone da Ana]
    L2[Clone do João]
    UP -- fork --> F1
    UP -- fork --> F2
    F1 -- clone --> L1
    F2 -- clone --> L2
    L1 -- push --> F1
    L2 -- push --> F2
    F1 -- Pull Request --> UP
    F2 -- Pull Request --> UP
    UP -. fetch upstream .-> L1
```

## Papéis
| Papel | Permissão no upstream | O que faz |
|---|---|---|
| **Mantenedor** | Escrita/administração | Revisa e mescla PRs, define regras |
| **Contribuidor** | Nenhuma (só leitura) | Fork, branch, PR |

## Ciclo do contribuidor
```bash
# Uma vez
$ gh repo fork original/projeto --clone
$ cd projeto
$ git remote -v
origin	git@github.com:anasouza/projeto.git (fetch)
upstream	https://github.com/original/projeto.git (fetch)

# A cada contribuição
$ git fetch upstream
$ git switch -c fix/typo-no-readme upstream/main
# ... edita ...
$ git commit -am "Corrige typo no README"
$ git push -u origin fix/typo-no-readme
$ gh pr create --repo original/projeto --fill
```

## Ciclo do mantenedor
1. Recebe o PR; confere o CI e o `CONTRIBUTING.md`.
2. Revisa e pede ajustes.
3. Mescla (geralmente **squash**).
4. Agradece 🙂 e, se for o caso, aplica rótulos (`hacktoberfest`, `good first issue`).

> [!tip] Permitir edições dos mantenedores
> Ao abrir o PR a partir de um fork, deixe marcado **Allow edits by maintainers**: assim, quem mantém pode corrigir pequenos detalhes direto na sua branch.

## Mantendo o fork em dia
```bash
$ git fetch upstream
$ git switch main
$ git merge --ff-only upstream/main
$ git push origin main
```
Veja detalhes em [[Trabalhando com múltiplos remotos]].

## Quando usar
- Projetos **abertos** com muitos contribuidores externos.
- Quando você **não pode dar acesso de escrita** a todos.
- Empresas que isolam contribuições entre equipes.

## Armadilhas
> [!warning] Branch `main` do fork divergente
> Se você commitar na `main` do fork, ela diverge do original. Trabalhe **sempre** em branches.

> [!warning] Segredos em forks
> Workflows do Actions a partir de forks **não** recebem os *secrets* do repositório original por padrão: isso é uma proteção ([[MOC 13 - Segurança]]).

Próximo: [[Hotfixes e release branches]]

---
⬅️ Voltar ao MOC: [[MOC 10 - Fluxos de Trabalho]]
