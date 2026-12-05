---
titulo: "Cheat Sheet - GitHub CLI"
aliases:
  - "Cheatsheet gh"
  - "Cheatsheet - GitHub CLI"
tags:
  - "gitgithub"
  - "referencia"
  - "cheat-sheet"
  - "github"
tipo: "referencia"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[GitHub CLI - gh]]"
  - "[[Cheat Sheet - GitHub Actions]]"
  - "[[Criando um Pull Request]]"
---
# Cheat Sheet - GitHub CLI

## Autenticação
```bash
gh auth login
gh auth status
gh auth refresh -s project        # adiciona escopo
```

## Repositórios
```bash
gh repo create meu-projeto --public --clone
gh repo create meu-projeto --private --source=. --remote=origin --push
gh repo clone dono/repo
gh repo fork dono/repo --clone
gh repo view --web
gh repo sync                      # sincroniza o fork
```

## Pull Requests
```bash
gh pr create --fill --draft
gh pr create --title "T" --body "Closes #12" --base main --reviewer maria
gh pr list
gh pr view 15 --comments
gh pr checkout 15
gh pr diff 15
gh pr checks 15
gh pr review 15 --approve
gh pr review 15 --request-changes --body "Motivo"
gh pr ready 15
gh pr merge 15 --squash --delete-branch
gh pr merge 15 --auto --squash
```

## Issues
```bash
gh issue create --title "T" --label bug --assignee @me
gh issue list --label bug --state open
gh issue view 12
gh issue comment 12 --body "Texto"
gh issue edit 12 --add-label "prioridade: alta" --milestone "v1.2.0"
gh issue close 12 --reason completed
```

## Releases e tags
```bash
gh release create v1.0.0 --generate-notes
gh release create v1.0.0 dist/app.zip --notes "Texto"
gh release list
gh release download v1.0.0
```

## Actions
```bash
gh workflow list
gh workflow run deploy.yml -f ambiente=staging
gh run list --limit 5
gh run watch
gh run view <id> --log-failed
gh run rerun <id> --failed
gh secret set NOME
gh variable set NOME --body "valor"
```

## Labels e projetos
```bash
gh label create "tipo: bug" --color D93F0B
gh label list
gh project list --owner @me
gh project item-add 1 --owner @me --url <url-da-issue>
```

## API e utilidades
```bash
gh api repos/{owner}/{repo}
gh api graphql -f query='{ viewer { login } }'
gh alias set co 'pr checkout'
gh browse                         # abre o repositório no navegador
```
Dica: a maioria dos comandos aceita `--web` e `--json <campos>` com `--jq`.

Detalhes: [[GitHub CLI - gh]] · [[MOC 09 - Pull Requests e Code Review]] · [[MOC 11 - Issues e Projects]]

---
⬅️ Voltar ao MOC: [[MOC 19 - Referências]]
