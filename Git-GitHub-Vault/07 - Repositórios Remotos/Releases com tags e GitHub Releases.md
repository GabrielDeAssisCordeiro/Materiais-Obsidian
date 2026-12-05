---
titulo: "Releases com tags e GitHub Releases"
aliases:
  - "GitHub Releases"
  - "Publicar versão"
tags:
  - "gitgithub"
  - "remoto"
  - "release"
  - "github"
tipo: "guia"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[git tag]]"
  - "[[MOC 08 - GitHub Fundamentos]]"
  - "[[MOC 12 - GitHub Actions]]"
  - "[[MOC 15 - Boas Práticas]]"
---
# Releases com tags e GitHub Releases

> [!info] Relação entre os dois
> Uma **tag** é um marcador do Git. Uma **Release** é um recurso do **GitHub** construído sobre uma tag: ganha título, notas de versão, arquivos para download e uma página própria.

```mermaid
flowchart LR
    A[Commit estável] --> B["git tag -a v1.2.0"]
    B --> C["git push origin v1.2.0"]
    C --> D["GitHub Release<br/>notas + arquivos"]
    D --> E[Usuários baixam<br/>e acompanham versões]
```

## Passo a passo (pela interface)
1. Garanta que a `main` contém o que será lançado.
2. Crie e envie a tag:
   ```bash
   $ git tag -a v1.2.0 -m "Versão 1.2.0"
   $ git push origin v1.2.0
   ```
3. No GitHub: aba **Releases** → **Draft a new release**.
4. Escolha a tag `v1.2.0`, informe título e notas (há o botão **Generate release notes**).
5. Opcional: anexe binários/arquivos (*assets*).
6. Escolha **Set as pre-release** (versões beta) ou **Set as the latest release**.
7. **Publish release**.

## Pela linha de comando (GitHub CLI)
```bash
$ gh release create v1.2.0 --title "v1.2.0" --generate-notes
https://github.com/anasouza/meu-projeto/releases/tag/v1.2.0

$ gh release create v1.3.0-beta.1 --prerelease --notes "Versão beta"
$ gh release create v1.2.0 build/app.zip --notes-file CHANGELOG.md
$ gh release list
```
Se a tag ainda não existir, o `gh` a cria a partir da branch padrão.

## Versionamento semântico (SemVer) em uma linha
`MAIOR.MENOR.PATCH`: incrementa **MAIOR** em mudanças incompatíveis, **MENOR** em novas funcionalidades compatíveis, **PATCH** em correções. Detalhes em [[MOC 15 - Boas Práticas]].

## Rascunhos, pré-lançamentos e "latest"
| Tipo | Uso |
|---|---|
| **Draft** | Rascunho visível só para quem tem acesso de escrita |
| **Pre-release** | Versão experimental (`-beta`, `-rc`) |
| **Latest** | A release marcada como a mais recente do projeto |

## Notas de versão boas
- Agrupe por tipo: *Novidades*, *Correções*, *Mudanças incompatíveis*.
- Cite PRs e issues (`#42`).
- Use [Conventional Commits](https://www.conventionalcommits.org) para gerar as notas automaticamente.

## Automatizando
É possível criar a release automaticamente quando uma tag `v*` é enviada, usando **GitHub Actions** ([[MOC 12 - GitHub Actions]]). Um projeto dedicado a isso está em [[MOC 17 - Projetos Práticos]].

## Erros comuns
> [!warning] Release sem tag
> No GitHub, toda release se associa a uma tag. Se escolher uma tag inexistente, ela é criada na branch alvo indicada — confira se é a certa.

> [!warning] "Source code (zip)" sem os arquivos compilados
> O GitHub gera automaticamente arquivos de código-fonte; binários precisam ser anexados por você ou pela pipeline.

> [!tip] Nunca reescreva uma release publicada
> Se algo deu errado, publique `v1.2.1`. Veja [[git tag]].

Próximo: [[Conectando um repositório local ao GitHub]]

---
⬅️ Voltar ao MOC: [[MOC 07 - Repositórios Remotos]]
