---
titulo: "Atualizando e resolvendo conflitos em um PR"
aliases:
  - "PR com conflito"
  - "Update branch"
tags:
  - "gitgithub"
  - "pull-request"
  - "merge"
tipo: "guia"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Resolvendo conflitos de merge]]"
  - "[[git rebase]]"
  - "[[git merge]]"
  - "[[Criando um Pull Request]]"
---
# Atualizando e resolvendo conflitos em um PR

Enquanto o PR está aberto, a `main` continua evoluindo. Pode aparecer o aviso **"This branch has conflicts that must be resolved"** ou **"This branch is out-of-date with the base branch"**.

## Atualizar sem conflitos
**Pelo site:** botão **Update branch** (traz a `main` para a sua branch via merge).

**Pelo terminal (merge):**
```bash
$ git switch feature/busca
$ git fetch origin
$ git merge origin/main
Merge made by the 'ort' strategy.
 README.md | 2 ++
$ git push
```

**Pelo terminal (rebase):** histórico mais limpo, mas exige push forçado:
```bash
$ git fetch origin
$ git rebase origin/main
Successfully rebased and updated refs/heads/feature/busca.
$ git push --force-with-lease
```
Use o rebase **só** em branch que só você usa e, de preferência, **antes** de a revisão começar ([[Reescrita segura do histórico]]).

## Resolver conflitos
### Opção A: no navegador
1. No PR, clique em **Resolve conflicts**.
2. O editor mostra os marcadores `<<<<<<<`, `=======`, `>>>>>>>`.
3. Edite, remova os marcadores e clique em **Mark as resolved**.
4. **Commit merge**.

Serve para conflitos simples em arquivos de texto.

### Opção B: localmente (recomendada)
```bash
$ git switch feature/busca
$ git fetch origin
$ git merge origin/main
Auto-merging app.py
CONFLICT (content): Merge conflict in app.py
Automatic merge failed; fix conflicts and then commit the result.
# edita app.py, remove os marcadores
$ git add app.py
$ git commit
$ pytest                 # confirme que tudo funciona
$ git push
```
Passo a passo detalhado em [[Resolvendo conflitos de merge]].

```mermaid
flowchart LR
    A[Aviso de conflito no PR] --> B[git fetch + merge/rebase origin/main]
    B --> C[Resolver arquivos]
    C --> D[git add + commit / rebase --continue]
    D --> E[Rodar testes]
    E --> F[git push]
    F --> G[PR atualizado, checks rodam de novo]
```

## Aplicar feedback da revisão
```bash
$ git add -A
$ git commit -m "Aplica sugestões da revisão: nomes e testes"
$ git push
```
O PR é atualizado automaticamente. **Não** abra outro PR.

Prefira commits novos durante a revisão e deixe o **squash** para o merge ([[Estratégias de merge em Pull Requests]]). Para correções em commits específicos, use `git commit --fixup` e faça o `autosquash` **antes** de pedir revisão ([[Squash e fixup]]).

## Quando as aprovações caem
Se a proteção da branch tiver **Dismiss stale approvals**, novos commits removem aprovações anteriores: avise os revisores de que há mudanças.

## Erros comuns
> [!warning] Resolvi o conflito mas o PR continua com aviso
> Você esqueceu o `git push`, ou resolveu em outra branch. Confira a aba **Commits** do PR.

> [!warning] Commitei os marcadores de conflito
> `git grep -n '^<<<<<<<'` antes de commitar; ou `git diff --check`.

> [!warning] `push` rejeitado depois de rebase
> Esperado: o histórico mudou. Use `--force-with-lease`.

> [!tip] Menos conflitos no futuro
> PRs pequenos, atualizações frequentes da base e conversa com quem mexe nos mesmos arquivos.

Próximo: [[MOC 10 - Fluxos de Trabalho]]

---
⬅️ Voltar ao MOC: [[MOC 09 - Pull Requests e Code Review]]
