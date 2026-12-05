---
titulo: "Projeto 08: Publicar site com GitHub Pages"
aliases:
  - "Pages na prática"
tags:
  - "gitgithub"
  - "projetos"
  - "github"
tipo: "projeto"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[GitHub Pages]]"
  - "[[MOC 08 - GitHub Fundamentos]]"
  - "[[Perfil README e portfólio]]"
  - "[[MOC 12 - GitHub Actions]]"
---
# Projeto 08: Publicar site com GitHub Pages

> [!abstract] Resumo
> **Nível:** 🟡 intermediário · **Tempo:** 40 min · **Você vai praticar:** HTML/CSS simples, publicação por **branch** e depois por **GitHub Actions**, atualização contínua do site.

## 🎯 Objetivo
Colocar no ar, com endereço público e HTTPS, um mini-portfólio versionado no GitHub.

## ✅ Pré-requisitos
- Repositório **público** no GitHub (Pages é gratuito para públicos; veja [[GitHub Pages]])
- Noções básicas de `add`, `commit`, `push` ([[Projeto 01 - Primeiro repositório]])
- Leitura de [[GitHub Pages]]

## 🪜 Passo a passo

### 1. Crie o repositório e a estrutura
```bash
$ gh repo create meu-site --public --clone
$ cd meu-site
$ mkdir docs
```
(Ou crie o repositório pelo site e clone.) O site ficará na pasta **`docs/`**.

### 2. Escreva o site
**`docs/index.html`**
```html
<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Ana Souza - Portfólio</title>
  <link rel="stylesheet" href="estilo.css">
</head>
<body>
  <header>
    <h1>Ana Souza</h1>
    <p>Estudante de desenvolvimento de software</p>
  </header>
  <main>
    <section>
      <h2>Projetos</h2>
      <ul>
        <li><a href="https://github.com/SEU-USUARIO/meu-primeiro-repo">Meu primeiro repositório</a></li>
        <li><a href="https://github.com/SEU-USUARIO/calculadora-ci">Calculadora com CI</a></li>
      </ul>
    </section>
    <section>
      <h2>Sobre</h2>
      <p>Aprendendo Git, GitHub e automação.</p>
    </section>
  </main>
  <footer>Publicado com GitHub Pages</footer>
</body>
</html>
```
**`docs/estilo.css`**
```css
body {
  font-family: system-ui, sans-serif;
  max-width: 42rem;
  margin: 0 auto;
  padding: 1rem;
  line-height: 1.6;
  color: #1f2328;
}

header {
  border-bottom: 2px solid #0969da;
  margin-bottom: 1.5rem;
}

a {
  color: #0969da;
}

footer {
  margin-top: 2rem;
  font-size: 0.875rem;
  color: #656d76;
}
```
**`docs/404.html`**
```html
<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <title>Página não encontrada</title>
  <link rel="stylesheet" href="/meu-site/estilo.css">
</head>
<body>
  <h1>404</h1>
  <p>Esta página não existe. <a href="/meu-site/">Voltar ao início</a>.</p>
</body>
</html>
```
> [!note] Caminho em sites de projeto
> Em `https://usuario.github.io/meu-site/`, a raiz é `/meu-site/`. Por isso o `404.html` usa o prefixo. No `index.html` os caminhos **relativos** (`estilo.css`) funcionam sem prefixo.

### 3. Teste localmente (opcional)
```bash
$ cd docs && python3 -m http.server 8000
Serving HTTP on 0.0.0.0 port 8000 (http://0.0.0.0:8000/) ...
```
Abra `http://localhost:8000`.

### 4. Commit e push
```bash
$ cd ..
$ git add docs
$ git commit -m "feat: adiciona primeira versão do site"
$ git push -u origin main
```

### 5. Ative o Pages (publicação por branch)
**Settings → Pages → Build and deployment**
- **Source:** *Deploy from a branch*
- **Branch:** `main` · **Folder:** `/docs` → **Save**

Aguarde 1–2 minutos (acompanhe em **Actions**, onde aparece o job `pages build and deployment`). A URL aparece no topo:
```text
Your site is live at https://SEU-USUARIO.github.io/meu-site/
```

### 6. Atualize o site e veja o ciclo contínuo
```bash
```
Edite `docs/index.html` e adicione, antes de `</main>`, uma seção de contato:
```html
    <section>
      <h2>Contato</h2>
      <p>ana@exemplo.com</p>
    </section>
```
```bash
$ git commit -am "feat: adiciona seção de contato"
$ git push
```
Cada `push` na `main` dispara um novo deploy. Force a atualização do navegador (`Ctrl+F5`).

### 7. Mude para publicação por **GitHub Actions**
**Settings → Pages → Source: GitHub Actions**. Crie `.github/workflows/pages.yml`:
```yaml
name: Publicar site

on:
  push:
    branches: [main]
  workflow_dispatch:

permissions:
  contents: read
  pages: write
  id-token: write

concurrency:
  group: pages
  cancel-in-progress: false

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
          path: docs
      - id: deployment
        uses: actions/deploy-pages@v4
```
```bash
$ git add .github
$ git commit -m "ci: publica o site via GitHub Actions"
$ git push
```
Na aba **Actions**, o workflow **Publicar site** faz o deploy. O ambiente `github-pages` aparece na página inicial do repositório com o link do site.

### 8. Divulgue
- Cole a URL na descrição do repositório (⚙️ ao lado de *About* → *Website*).
- Adicione o link ao seu README de perfil ([[Perfil README e portfólio]]).

## 🏁 Resultado esperado
- Site acessível em `https://SEU-USUARIO.github.io/meu-site/` com HTTPS.
- Cada `git push` atualiza o site automaticamente.
- Página **404** personalizada funcionando (teste `.../meu-site/qualquer-coisa`).
- Você sabe a diferença entre publicação **por branch** e **por Actions**.

## 🚀 Desafio extra
1. Crie o **site de usuário** em um repositório chamado `SEU-USUARIO.github.io` (URL sem sufixo).
2. Configure um **domínio personalizado** (CNAME) e ative *Enforce HTTPS*.
3. Troque o HTML manual por um gerador estático (Jekyll, Hugo, MkDocs) e adicione uma etapa de *build* ao workflow.
4. Adicione um **badge** de deploy no README.
5. Proteja a `main` e publique apenas após merge de PR ([[MOC 09 - Pull Requests e Code Review]]).
6. Publique a **documentação do Projeto 07** em Markdown com MkDocs.

## ❓ Se algo deu errado
- **404** após publicar → [[Problemas no GitHub, Actions e Pages]]: conferir `index.html` na pasta publicada e a configuração de branch/pasta
- **CSS não carrega** → use caminhos relativos (`estilo.css`), não `/estilo.css`
- **Mudança não aparece** → aguarde o deploy terminar e limpe o cache do navegador

## ☑️ Checklist
- [ ] Site no ar com URL pública
- [ ] Atualização automática a cada push
- [ ] 404 personalizada
- [ ] Migrei para deploy via Actions
- [ ] URL divulgada no perfil/repositório

Próximo projeto: [[Projeto 09 - Contribuir via fork em projeto open source]]

---
⬅️ Voltar ao MOC: [[MOC 17 - Projetos Práticos]]
