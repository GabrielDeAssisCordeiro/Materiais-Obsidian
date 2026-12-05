---
titulo: "Forks"
aliases:
  - "Fork"
  - "Bifurcar repositório"
tags:
  - "gitgithub"
  - "github"
  - "open-source"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[Trabalhando com múltiplos remotos]]"
  - "[[git clone]]"
  - "[[MOC 09 - Pull Requests e Code Review]]"
---
# Forks

> [!info] Definição
> Um **fork** é uma **cópia de um repositório na sua conta do GitHub**. Você tem total liberdade para alterá-lo e, se quiser, propor as mudanças de volta ao original por meio de um **Pull Request**.

## Fork vs clone vs branch
| | **Fork** | **Clone** | **Branch** |
|---|---|---|---|
| Onde fica | GitHub, na **sua** conta | Seu computador | Dentro de um repositório |
| Para que serve | Contribuir sem ter permissão de escrita no original | Trabalhar localmente | Isolar uma tarefa |
| Mantém ligação com o original | Sim (rede de forks) | Via remoto | — |

```mermaid
flowchart LR
    UP[(original/projeto<br/>upstream)] -- Fork --> OR[(anasouza/projeto<br/>origin)]
    OR -- git clone --> L[Local]
    L -- git push --> OR
    OR -- Pull Request --> UP
```

## Quando usar fork
- Contribuir com projetos **de terceiros** (você não tem acesso de escrita).
- Partir de um projeto existente para criar um derivado.
- Experimentar sem afetar o original.

> [!tip] Na sua própria equipe
> Quem tem acesso de escrita geralmente trabalha com **branches** no mesmo repositório, sem fork. Veja [[MOC 10 - Fluxos de Trabalho]].

## Fluxo completo de contribuição
1. **Fork**: botão **Fork** na página do projeto.
2. **Clone** do **seu** fork:
   ```bash
   $ git clone git@github.com:anasouza/projeto.git
   $ cd projeto
   ```
3. **Remoto `upstream`** para acompanhar o original ([[Trabalhando com múltiplos remotos]]):
   ```bash
   $ git remote add upstream https://github.com/original/projeto.git
   ```
4. **Branch** para a sua mudança:
   ```bash
   $ git fetch upstream
   $ git switch -c fix/erro-no-readme upstream/main
   ```
5. **Commits** e **push** para o seu fork:
   ```bash
   $ git push -u origin fix/erro-no-readme
   ```
6. **Pull Request** do seu fork para o original ([[Criando um Pull Request]]).
7. **Atualize** conforme o feedback; ao ser aceito, sincronize o fork.

## Sincronizar o fork
- **Pelo site:** botão **Sync fork → Update branch**.
- **Pelo terminal:**
  ```bash
  $ git fetch upstream
  $ git switch main
  $ git merge --ff-only upstream/main
  $ git push origin main
  ```
- **Pela CLI:** `gh repo sync anasouza/projeto`.

## Com o GitHub CLI
```bash
$ gh repo fork original/projeto --clone
✓ Created fork anasouza/projeto
✓ Cloned fork
```
Já configura `origin` (seu fork) e `upstream` (original).

## Erros comuns
> [!warning] Trabalhar na `main` do fork
> Prefira sempre uma **branch dedicada**. Assim a `main` do seu fork continua igual à do original e é fácil sincronizar.

> [!warning] Fork desatualizado
> PRs feitos a partir de um fork antigo geram conflitos. Sincronize antes.

> [!warning] Fork de repositório privado
> Pode ser bloqueado pela organização. Confirme com os administradores.

> [!tip] Antes de abrir o PR
> Leia `CONTRIBUTING.md` e procure issues com o rótulo `good first issue`.

Próximo: [[GitHub Pages]]

---
⬅️ Voltar ao MOC: [[MOC 08 - GitHub Fundamentos]]
