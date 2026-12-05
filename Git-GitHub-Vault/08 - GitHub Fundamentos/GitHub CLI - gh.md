---
titulo: "GitHub CLI - gh"
aliases:
  - "gh"
  - "GitHub CLI"
  - "GitHub CLI (gh)"
tags:
  - "gitgithub"
  - "github"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Criando um repositório no GitHub]]"
  - "[[Criando um Pull Request]]"
  - "[[MOC 11 - Issues e Projects]]"
---
# GitHub CLI - gh

> [!info] Para que serve
> `gh` é a ferramenta oficial de linha de comando do GitHub: cria repositórios, abre e revisa **Pull Requests**, gerencia **issues**, **releases** e **Actions** sem sair do terminal. Ela é **diferente** do `git`: o `git` fala com qualquer servidor Git; o `gh` fala com a **API do GitHub**.

## Instalação
| Sistema | Comando |
|---|---|
| Windows | `winget install --id GitHub.cli` |
| macOS | `brew install gh` |
| Debian/Ubuntu | Siga as instruções do repositório oficial em [cli.github.com](https://cli.github.com) |
| Fedora | `sudo dnf install gh` |

```bash
$ gh --version
gh version 2.60.0 (2025-01-01)
```
(A versão exibida varia.)

## Autenticação
```bash
$ gh auth login
? Where do you use GitHub? GitHub.com
? What is your preferred protocol for Git operations? SSH
? How would you like to authenticate GitHub CLI? Login with a web browser
! First copy your one-time code: ABCD-1234
✓ Authentication complete.
✓ Logged in as anasouza
$ gh auth status
```

## Sintaxe geral
```bash
gh <área> <ação> [argumentos] [opções]
```

## Comandos principais
| Área | Comando | O que faz |
|---|---|---|
| **repo** | `gh repo create <nome> --public --clone` | Cria (e clona) um repositório |
| | `gh repo clone <dono>/<repo>` | Clona |
| | `gh repo fork <dono>/<repo> --clone` | Faz fork e clona |
| | `gh repo view --web` | Abre no navegador |
| **pr** | `gh pr create --fill` | Abre um PR usando os commits para título/corpo |
| | `gh pr list` | Lista PRs abertos |
| | `gh pr view 15` | Mostra o PR 15 |
| | `gh pr checkout 15` | Baixa e troca para a branch do PR 15 |
| | `gh pr review 15 --approve` | Aprova |
| | `gh pr merge 15 --squash --delete-branch` | Mescla |
| **issue** | `gh issue create` | Cria uma issue |
| | `gh issue list --label bug` | Lista issues filtradas |
| **release** | `gh release create v1.0.0 --generate-notes` | Publica uma release |
| **run** | `gh run list` / `gh run watch` | Acompanha workflows do Actions |
| **api** | `gh api repos/{owner}/{repo}` | Chama a API do GitHub direto |

## Exemplos reais
**1. Criar repositório a partir da pasta atual e publicar**
```bash
$ gh repo create meu-projeto --private --source=. --remote=origin --push
✓ Created repository anasouza/meu-projeto on GitHub
✓ Added remote git@github.com:anasouza/meu-projeto.git
✓ Pushed commits to git@github.com:anasouza/meu-projeto.git
```

**2. Abrir um PR**
```bash
$ git push -u origin feature/busca
$ gh pr create --title "Adiciona busca" --body "Implementa busca por nome. Closes #12" --base main
Creating pull request for feature/busca into main in anasouza/meu-projeto

https://github.com/anasouza/meu-projeto/pull/15
```

**3. Listar e revisar PRs**
```bash
$ gh pr list
Showing 2 of 2 open pull requests in anasouza/meu-projeto

#15  Adiciona busca        feature/busca    about 1 hour ago
#14  Corrige typo no README  fix/readme     about 2 days ago
$ gh pr checkout 15
$ gh pr diff 15
$ gh pr review 15 --approve --body "Ótimo trabalho!"
```

**4. Acompanhar o CI**
```bash
$ gh pr checks 15
✓  build   1m2s
✓  lint    14s
$ gh run list --limit 3
```

**5. Criar uma issue**
```bash
$ gh issue create --title "Erro ao buscar nomes com acento" --label bug
```

## Erros comuns
> [!warning] `gh: command not found`
> Não instalado ou terminal precisa ser reaberto.

> [!warning] `HTTP 401: Bad credentials` / `You are not logged into any GitHub hosts`
> Rode `gh auth login` (ou `gh auth status` para diagnosticar).

> [!warning] `could not determine base repo`
> Você está fora de um repositório clonado do GitHub, ou há vários remotos. Use `-R dono/repo` ou `gh repo set-default`.

## Dicas
> [!tip] Abrir no navegador
> Quase todo comando aceita `--web` para abrir a página correspondente.

> [!tip] Alias
> `gh alias set co 'pr checkout'` cria o atalho `gh co 15`.

Próximo: [[MOC 09 - Pull Requests e Code Review]]

---
⬅️ Voltar ao MOC: [[MOC 08 - GitHub Fundamentos]]
