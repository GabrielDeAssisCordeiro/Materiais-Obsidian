---
titulo: "GitHub Pages"
aliases:
  - "Pages"
  - "Hospedar site no GitHub"
tags:
  - "gitgithub"
  - "github"
tipo: "guia"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Criando um repositório no GitHub]]"
  - "[[README e Markdown no GitHub]]"
  - "[[MOC 12 - GitHub Actions]]"
---
# GitHub Pages

> [!info] O que é
> Serviço gratuito do GitHub que **hospeda sites estáticos** (HTML, CSS, JavaScript) diretamente de um repositório. Ótimo para portfólios, documentação e blogs.

> [!note] Disponibilidade
> Para repositórios públicos está disponível em contas gratuitas; para privados, depende do plano. Há limites de uso (tamanho do site, banda e builds). Consulte [docs.github.com/pages](https://docs.github.com/pages).

## Tipos de site e URLs
| Tipo | Nome do repositório | URL |
|---|---|---|
| **Site de usuário** | `<usuario>.github.io` | `https://<usuario>.github.io/` |
| **Site de projeto** | qualquer (ex.: `meu-site`) | `https://<usuario>.github.io/meu-site/` |
| **Site de organização** | `<org>.github.io` | `https://<org>.github.io/` |

## Publicar um site simples (a partir de uma branch)
1. Crie o repositório (ex.: `meu-site`) e adicione um `index.html` na raiz:
   ```html
   <!DOCTYPE html>
   <html lang="pt-BR">
   <head><meta charset="utf-8"><title>Meu site</title></head>
   <body><h1>Olá, GitHub Pages!</h1></body>
   </html>
   ```
   ```bash
   $ git add index.html
   $ git commit -m "Adiciona página inicial"
   $ git push
   ```
2. No GitHub: **Settings → Pages**.
3. Em **Build and deployment → Source**, escolha **Deploy from a branch**.
4. Selecione a branch `main` e a pasta `/ (root)` (ou `/docs`) e clique em **Save**.
5. Aguarde cerca de um a dois minutos. A URL aparece no topo da página de configuração.

## Publicar via GitHub Actions
Em **Source**, escolha **GitHub Actions**. Isso permite usar qualquer *build* (Vite, Hugo, MkDocs, Astro etc.). Exemplo de workflow de publicação:

```yaml
name: Deploy Pages
on:
  push:
    branches: [main]
permissions:
  contents: read
  pages: write
  id-token: write
concurrency:
  group: pages
  cancel-in-progress: true
jobs:
  deploy:
    runs-on: ubuntu-latest
    environment:
      name: github-pages
      url: ${{ steps.deployment.outputs.page_url }}
    steps:
      - uses: actions/checkout@v4
      - uses: actions/upload-pages-artifact@v3
        with:
          path: .
      - id: deployment
        uses: actions/deploy-pages@v4
```
Mais em [[MOC 12 - GitHub Actions]]. (Versões das actions evoluem; confira os repositórios oficiais.)

## Domínio personalizado
1. **Settings → Pages → Custom domain**: informe `www.exemplo.com.br`.
2. No provedor de DNS, crie um registro **CNAME** de `www` apontando para `<usuario>.github.io`.
3. Marque **Enforce HTTPS** quando disponível.

## Jekyll e Markdown
Pages processa Markdown com **Jekyll** por padrão: um `README.md` ou `index.md` com *front matter* vira página. Para desativar, crie um arquivo vazio `.nojekyll` na raiz.

## Erros comuns
> [!warning] 404 depois de publicar
> Confira: (1) existe `index.html` ou `index.md` na raiz da pasta publicada; (2) a branch e a pasta em **Settings → Pages**; (3) o *deploy* terminou na aba **Actions**.

> [!warning] CSS e imagens não carregam
> Em sites de **projeto**, a raiz é `/meu-site/`. Use caminhos relativos (`./estilo.css`) em vez de `/estilo.css`.

> [!warning] Conteúdo público
> O site é público na internet. Não publique dados sensíveis, mesmo em repositórios "escondidos".

> [!tip] Projeto prático
> Há um passo a passo em [[MOC 17 - Projetos Práticos]].

Próximo: [[Perfil README e portfólio]]

---
⬅️ Voltar ao MOC: [[MOC 08 - GitHub Fundamentos]]
