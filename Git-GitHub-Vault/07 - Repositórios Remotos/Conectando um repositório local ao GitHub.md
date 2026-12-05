---
titulo: "Conectando um repositório local ao GitHub"
aliases:
  - "Publicar projeto no GitHub"
  - "git remote add origin"
tags:
  - "gitgithub"
  - "remoto"
  - "github"
tipo: "guia"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[git remote]]"
  - "[[git push]]"
  - "[[Autenticação - HTTPS vs SSH]]"
  - "[[MOC 08 - GitHub Fundamentos]]"
---
# Conectando um repositório local ao GitHub

Você já tem um projeto local com commits e quer publicá-lo no GitHub.

```mermaid
flowchart LR
    A[Criar repositório<br/>vazio no GitHub] --> B[git remote add origin]
    B --> C[git push -u origin main]
    C --> D[Projeto publicado]
```

## Passo a passo
**1. Crie o repositório no GitHub**
No site: **New repository** → dê um nome → **não** marque *Add a README*, `.gitignore` nem licença (o repositório deve nascer **vazio**, para não divergir do seu).

**2. No terminal, confira o estado local**
```bash
$ cd meu-projeto
$ git status
On branch main
nothing to commit, working tree clean
$ git branch --show-current
main
```
Se a sua branch for `master`: `git branch -M main`.

**3. Adicione o remoto**
```bash
# HTTPS
$ git remote add origin https://github.com/anasouza/meu-projeto.git
# ou SSH
$ git remote add origin git@github.com:anasouza/meu-projeto.git
$ git remote -v
origin	git@github.com:anasouza/meu-projeto.git (fetch)
origin	git@github.com:anasouza/meu-projeto.git (push)
```

**4. Envie e vincule**
```bash
$ git push -u origin main
Enumerating objects: 6, done.
...
To github.com:anasouza/meu-projeto.git
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.
```

**5. Confirme no site**
Atualize a página do repositório: os arquivos e o histórico devem aparecer.

## Caso especial: o repositório do GitHub já tinha README
```bash
$ git push -u origin main
 ! [rejected]        main -> main (fetch first)
```
Os históricos são independentes. Integre-os:
```bash
$ git pull origin main --allow-unrelated-histories
$ git push -u origin main
```

## Caso inverso: começar pelo GitHub
Se você criou o repositório **antes** no GitHub, basta clonar ([[git clone]]); o `origin` já vem configurado.

## Erros comuns
> [!warning] `remote: Repository not found.` / `fatal: repository '...' not found`
> Nome do usuário ou repositório errado, ou você não tem acesso. Compare com a URL no site.

> [!warning] `error: src refspec main does not match any`
> Não há commits ou a branch tem outro nome. Rode `git log` e `git branch`.

> [!warning] `Authentication failed` / `Permission denied (publickey)`
> Problema de credenciais. Veja [[Autenticação - HTTPS vs SSH]].

> [!tip] GitHub CLI faz tudo de uma vez
> ```bash
> $ gh repo create meu-projeto --private --source=. --remote=origin --push
> ```

Próximo: [[Autenticação - HTTPS vs SSH]]

---
⬅️ Voltar ao MOC: [[MOC 07 - Repositórios Remotos]]
