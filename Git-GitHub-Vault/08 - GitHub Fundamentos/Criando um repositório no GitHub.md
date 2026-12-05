---
titulo: "Criando um repositório no GitHub"
aliases:
  - "Novo repositório"
  - "New repository"
tags:
  - "gitgithub"
  - "github"
tipo: "guia"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[Conectando um repositório local ao GitHub]]"
  - "[[README e Markdown no GitHub]]"
  - "[[Licenças de código aberto]]"
  - "[[Visibilidade, permissões e organizações]]"
---
# Criando um repositório no GitHub

## Passo a passo
1. Clique em **+ → New repository** (ou acesse `github.com/new`).
2. Preencha:

| Campo | O que colocar |
|---|---|
| **Owner** | Sua conta ou uma organização |
| **Repository name** | Nome curto, minúsculo, com hífens (`meu-projeto`) |
| **Description** | Uma frase sobre o projeto |
| **Public / Private** | Veja [[Visibilidade, permissões e organizações]] |
| **Add a README file** | Marque se for **começar pelo GitHub** |
| **Add .gitignore** | Escolha o modelo da sua linguagem |
| **Choose a license** | Veja [[Licenças de código aberto]] |

3. Clique em **Create repository**.

## Dois caminhos
```mermaid
flowchart TD
    A{Onde o projeto nasce?} -- No GitHub --> B["Crie com README, .gitignore e licença"]
    B --> C["git clone &lt;url&gt;"]
    A -- No seu computador --> D["Crie o repositório VAZIO<br/>(sem README)"]
    D --> E["git remote add origin ...<br/>git push -u origin main"]
```
- **Começou no GitHub?** Clone: [[git clone]].
- **Começou no computador?** Crie **vazio** no GitHub e conecte: [[Conectando um repositório local ao GitHub]].

## A página do repositório
Logo após criar, o GitHub mostra instruções de uso. Depois, a aba **Code** exibe:
- A lista de arquivos e o último commit de cada um.
- O **README** renderizado.
- Seletor de **branch**, botão **Code** (URLs de clone, Codespaces, download ZIP).
- Barra lateral: descrição, tópicos, licença, estrelas, releases, linguagens.

## Ajustes iniciais em *Settings*
| Onde | O que configurar |
|---|---|
| **General → Default branch** | Confirme `main` |
| **General → Pull Requests** | Métodos de merge permitidos; *Automatically delete head branches* |
| **Branches** / **Rules** | Proteger a `main` ([[Proteção de branch e rulesets]]) |
| **Collaborators** | Convidar pessoas |
| **Pages** | Publicar site ([[GitHub Pages]]) |
| **Code security** | Dependabot, alertas de segredos ([[MOC 13 - Segurança]]) |

## Via GitHub CLI
```bash
$ gh repo create meu-projeto --public --description "Estudos de Git" --clone
✓ Created repository anasouza/meu-projeto on GitHub
✓ Cloned repository
```
Veja [[GitHub CLI - gh]].

## Erros comuns
> [!warning] "Name already exists on this account"
> Você já tem um repositório com esse nome. Escolha outro.

> [!warning] Marcou README e depois o `push` foi rejeitado
> Ao conectar um projeto local a um repositório que já tem README, os históricos divergem. Veja o caso especial em [[Conectando um repositório local ao GitHub]].

> [!tip] Nomes bons
> `calculadora-python` é melhor que `Projeto1` ou `meu projeto final v2`.

Próximo: [[README e Markdown no GitHub]]

---
⬅️ Voltar ao MOC: [[MOC 08 - GitHub Fundamentos]]
