---
titulo: "Automações em Issues e Projects"
aliases:
  - "Automatizar issues"
  - "Actions para issues"
tags:
  - "gitgithub"
  - "actions"
  - "issues"
tipo: "guia"
nivel: "avancado"
criado: "2026-11-18"
relacionados:
  - "[[GitHub Projects]]"
  - "[[Labels]]"
  - "[[MOC 12 - GitHub Actions]]"
  - "[[Triagem e Discussions]]"
---
# Automações em Issues e Projects

Além das automações nativas dos Projects, é possível usar **GitHub Actions** ([[MOC 12 - GitHub Actions]]) para reagir a eventos de issues e PRs. Os arquivos ficam em `.github/workflows/`.

> [!note] Versões das actions
> Os exemplos usam versões atuais no momento da escrita. Confira a página de cada action no GitHub Marketplace/repositório oficial e fixe versões conhecidas.

## 1. Adicionar issues novas ao projeto
```yaml
name: Adicionar issues ao projeto
on:
  issues:
    types: [opened]
jobs:
  add-to-project:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/add-to-project@v1.0.2
        with:
          project-url: https://github.com/users/anasouza/projects/1
          github-token: ${{ secrets.ADD_TO_PROJECT_PAT }}
```
O `GITHUB_TOKEN` padrão não acessa Projects de conta pessoal: crie um token pessoal com o escopo adequado e guarde em **Settings → Secrets** ([[MOC 13 - Segurança]]).

## 2. Rotular PRs por arquivos alterados
`.github/labeler.yml`:
```yaml
documentação:
  - changed-files:
      - any-glob-to-any-file: ["docs/**", "*.md"]
testes:
  - changed-files:
      - any-glob-to-any-file: ["tests/**"]
```
`.github/workflows/labeler.yml`:
```yaml
name: Rotular PRs
on:
  pull_request_target:
    types: [opened, synchronize, reopened]
permissions:
  contents: read
  pull-requests: write
jobs:
  labeler:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/labeler@v5
```
> [!warning] `pull_request_target` com cuidado
> Esse gatilho roda com permissões do repositório base, inclusive para PRs de forks. **Nunca** faça checkout nem execute código do PR nesse workflow. Aqui a action apenas lê a lista de arquivos, o que é seguro.

## 3. Fechar issues inativas
```yaml
name: Fechar issues inativas
on:
  schedule:
    - cron: "30 1 * * *"
permissions:
  issues: write
  pull-requests: write
jobs:
  stale:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/stale@v9
        with:
          days-before-stale: 60
          days-before-close: 14
          stale-issue-label: inativa
          stale-issue-message: >
            Esta issue está inativa há 60 dias e será fechada em 14 dias
            se não houver novidades.
          exempt-issue-labels: "pinned,prioridade: alta"
```

## 4. Comentar com boas-vindas em primeiras contribuições
```yaml
name: Boas-vindas
on:
  issues:
    types: [opened]
  pull_request_target:
    types: [opened]
permissions:
  issues: write
  pull-requests: write
jobs:
  welcome:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/first-interaction@v1
        with:
          repo-token: ${{ secrets.GITHUB_TOKEN }}
          issue-message: "Obrigado por abrir sua primeira issue! 🎉"
          pr-message: "Obrigado pelo seu primeiro Pull Request! 🎉"
```

## 5. Rotular issues sem label (via `gh` em um workflow)
```yaml
name: Triagem automática
on:
  issues:
    types: [opened]
permissions:
  issues: write
jobs:
  triagem:
    runs-on: ubuntu-latest
    steps:
      - name: Adicionar label de triagem
        env:
          GH_TOKEN: ${{ github.token }}
          ISSUE_URL: ${{ github.event.issue.html_url }}
        run: |
          gh issue edit "$ISSUE_URL" --add-label "status: triagem"
```

## Resumo: qual ferramenta usar?
| Necessidade | Solução |
|---|---|
| Mudar status ao fechar/mesclar | Automação nativa do Projects |
| Adicionar itens por filtro | *Auto-add* do Project |
| Rotular por arquivos | `actions/labeler` |
| Limpar o backlog | `actions/stale` |
| Lógica customizada | Workflow com `gh` ou `actions/github-script` |

> [!tip] Comece com o nativo
> Só escreva workflows quando as automações integradas não resolverem.

Próximo: [[Triagem e Discussions]]

---
⬅️ Voltar ao MOC: [[MOC 11 - Issues e Projects]]
