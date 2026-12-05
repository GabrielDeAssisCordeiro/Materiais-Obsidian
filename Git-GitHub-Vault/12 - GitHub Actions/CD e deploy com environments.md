---
titulo: "CD e deploy com environments"
aliases:
  - "Deploy automático"
  - "Environments do GitHub"
tags:
  - "gitgithub"
  - "actions"
  - "release"
tipo: "guia"
nivel: "avancado"
criado: "2026-11-18"
relacionados:
  - "[[CI na prática - testes e lint]]"
  - "[[Secrets, variáveis e permissões]]"
  - "[[GitHub Pages]]"
  - "[[Releases com tags e GitHub Releases]]"
---
# CD e deploy com environments

## Environments
Um **environment** representa um destino de implantação (`staging`, `production`) e permite:
- **Secrets e variáveis** específicos do destino ([[Secrets, variáveis e permissões]])
- **Revisores obrigatórios** (aprovação manual antes de rodar o job)
- **Tempo de espera** (*wait timer*)
- **Restrição de branches/tags** que podem implantar

**Criar:** *Settings → Environments → New environment*.

## Pipeline com aprovação para produção
```yaml
name: Deploy
on:
  push:
    branches: [main]

permissions:
  contents: read

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: echo "rodando testes"

  deploy-staging:
    needs: test
    runs-on: ubuntu-latest
    environment:
      name: staging
      url: https://staging.exemplo.com
    steps:
      - uses: actions/checkout@v4
      - name: Publicar em staging
        env:
          DEPLOY_TOKEN: ${{ secrets.DEPLOY_TOKEN }}
        run: echo "deploy em staging"

  deploy-production:
    needs: deploy-staging
    runs-on: ubuntu-latest
    environment:
      name: production          # exige aprovação configurada no environment
      url: https://exemplo.com
    steps:
      - uses: actions/checkout@v4
      - name: Publicar em produção
        env:
          DEPLOY_TOKEN: ${{ secrets.DEPLOY_TOKEN }}
        run: echo "deploy em produção"
```
Como `production` tem **revisores obrigatórios**, o job fica *Waiting* até alguém aprovar:
```mermaid
flowchart LR
    T[Testes] --> S[Deploy staging]
    S --> A{Aprovação<br/>manual}
    A -- Aprovado --> P[Deploy produção]
    A -- Recusado --> X[Cancelado]
```

> [!note] Segredos por ambiente
> Cada environment pode ter um `DEPLOY_TOKEN` diferente com o mesmo nome. O job acessa o valor do environment que declarou.

## Release automática ao criar uma tag
```yaml
name: Release
on:
  push:
    tags:
      - "v*"

permissions:
  contents: write

jobs:
  release:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Empacotar
        run: |
          mkdir -p dist
          git archive --format=zip --output "dist/app-${GITHUB_REF_NAME}.zip" HEAD
      - name: Criar release
        env:
          GH_TOKEN: ${{ github.token }}
        run: gh release create "$GITHUB_REF_NAME" "dist/app-${GITHUB_REF_NAME}.zip" --generate-notes
```
Uso:
```bash
$ git tag -a v1.3.0 -m "Versão 1.3.0"
$ git push origin v1.3.0
```
Veja [[Releases com tags e GitHub Releases]] e [[git tag]].

## Deploy no GitHub Pages
Um workflow completo está em [[GitHub Pages]].

## Estratégias seguras de entrega
| Prática | Benefício |
|---|---|
| **Staging antes de produção** | Valida em ambiente parecido |
| **Aprovação manual** | Controle humano em mudanças críticas |
| **Deploy a partir da `main` protegida** | Só código revisado vai ao ar |
| **Rollback fácil** | Reimplante a tag anterior ou `git revert` ([[git revert]]) |
| **OIDC em vez de chaves fixas** | Credenciais temporárias na nuvem |
| **Concorrência controlada** | Evita dois deploys simultâneos |

```yaml
concurrency:
  group: deploy-production
  cancel-in-progress: false
```

> [!warning] Cuidado com deploy em PRs de forks
> Não implante a partir de código de PR sem revisão. Veja [[Segurança de workflows do Actions]].

Próximo: [[Workflows reutilizáveis e actions compostas]]

---
⬅️ Voltar ao MOC: [[MOC 12 - GitHub Actions]]
