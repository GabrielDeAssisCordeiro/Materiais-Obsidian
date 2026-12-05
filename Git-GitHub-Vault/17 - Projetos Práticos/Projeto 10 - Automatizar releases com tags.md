---
titulo: "Projeto 10: Automatizar releases com tags"
aliases:
  - "Projeto 10"
  - "Releases automáticas"
tags:
  - "gitgithub"
  - "projetos"
  - "release"
  - "actions"
tipo: "projeto"
nivel: "avancado"
criado: "2026-11-18"
relacionados:
  - "[[Releases com tags e GitHub Releases]]"
  - "[[git tag]]"
  - "[[Versionamento semântico e changelog]]"
  - "[[CD e deploy com environments]]"
---
# Projeto 10: Automatizar releases com tags

> [!abstract] Resumo
> **Nível:** 🔴 avançado · **Tempo:** 60 min · **Você vai praticar:** tags anotadas, SemVer, `CHANGELOG.md`, workflow disparado por tag, release com arquivo anexo, pré-lançamento e correção de tag errada.

## 🎯 Objetivo
Ao enviar uma tag `vX.Y.Z`, o GitHub deve **rodar os testes, empacotar o projeto e publicar uma Release** com notas geradas automaticamente.

## ✅ Pré-requisitos
- O repositório `calculadora-ci` do [[Projeto 07 - Pipeline de CI com GitHub Actions]]
- Leitura de [[Releases com tags e GitHub Releases]], [[git tag]] e [[Versionamento semântico e changelog]]

## 🪜 Passo a passo

### 1. Planeje a versão
Como é a primeira versão estável, usaremos **`v1.0.0`**. Depois:
| Mudança | Próxima versão |
|---|---|
| Correção de bug | `v1.0.1` |
| Nova função compatível | `v1.1.0` |
| Mudança incompatível | `v2.0.0` |

### 2. Crie o `CHANGELOG.md`
```bash
$ cd calculadora-ci
$ git switch -c chore/prepara-release
```
`CHANGELOG.md`
```markdown
# Changelog

## [1.0.0] - 2026-11-18
### Adicionado
- Funções `soma`, `subtrai` e `divide`.
- Testes automatizados com pytest.
- Pipeline de CI no GitHub Actions.
```

### 3. Escreva o workflow de release
`.github/workflows/release.yml`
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

      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
          cache: pip

      - name: Rodar testes
        run: |
          pip install -r requirements.txt
          pytest -q

      - name: Empacotar
        run: |
          mkdir -p dist
          zip -r "dist/calculadora-${GITHUB_REF_NAME}.zip" calc.py README.md CHANGELOG.md

      - name: Criar release
        env:
          GH_TOKEN: ${{ github.token }}
        run: |
          FLAGS=""
          if [[ "$GITHUB_REF_NAME" == *-* ]]; then
            FLAGS="--prerelease"
          fi
          gh release create "$GITHUB_REF_NAME" "dist/calculadora-${GITHUB_REF_NAME}.zip" \
            --title "Calculadora ${GITHUB_REF_NAME}" \
            --generate-notes $FLAGS
```
O que ele faz: dispara em tags `v*`, roda os testes, gera um `.zip`, cria a release com notas automáticas e marca como **pré-lançamento** quando a tag tem hífen (`v1.1.0-rc.1`).

### 4. Envie por PR e mescle
```bash
$ git add CHANGELOG.md .github/workflows/release.yml
$ git commit -m "ci: adiciona workflow de release e changelog"
$ git push -u origin chore/prepara-release
$ gh pr create --fill
$ gh pr merge --squash --delete-branch
$ git switch main && git pull --ff-only
```

### 5. Crie e envie a tag
```bash
$ git tag -a v1.0.0 -m "Versão 1.0.0"
$ git push origin v1.0.0
To github.com:SEU-USUARIO/calculadora-ci.git
 * [new tag]         v1.0.0 -> v1.0.0
```

### 6. Acompanhe
```bash
$ gh run watch
✓ Release · v1.0.0
$ gh release view v1.0.0
title:	Calculadora v1.0.0
tag:	v1.0.0
draft:	false
prerelease:	false
...
asset:	calculadora-v1.0.0.zip
```
No site, abra **Releases**: a release **v1.0.0** aparece com notas e o arquivo `.zip` anexado.

### 7. Publique um pré-lançamento
```bash
$ git tag -a v1.1.0-rc.1 -m "Candidato a release 1.1.0"
$ git push origin v1.1.0-rc.1
$ gh release view v1.1.0-rc.1 --json isPrerelease -q .isPrerelease
true
```

### 8. Simule um erro e corrija
Você criou a tag errada (`v1.0.1` apontando para o commit errado):
```bash
$ git tag -d v1.0.1                        # local
Deleted tag 'v1.0.1' (was 4d5e6f7)
$ git push origin --delete v1.0.1          # remoto
$ gh release delete v1.0.1 --cleanup-tag --yes     # se a release já existir
```
Recrie a tag no commit certo:
```bash
$ git tag -a v1.0.1 <hash-correto> -m "Versão 1.0.1"
$ git push origin v1.0.1
```
> [!warning] Regra para tags publicadas
> Em projetos reais, **não** mova nem reaproveite tags que outras pessoas já baixaram. Se a versão chegou aos usuários, publique **uma nova** (`v1.0.2`).

### 9. Fluxo de uma nova versão
```mermaid
flowchart LR
    A[PR com mudanças<br/>+ CHANGELOG] --> B[Merge na main]
    B --> C["git tag -a vX.Y.Z"]
    C --> D["git push origin vX.Y.Z"]
    D --> E[Workflow: testes + zip]
    E --> F[GitHub Release<br/>com notas]
```

## 🏁 Resultado esperado
- Ao enviar `v1.0.0`, o workflow **Release** roda e publica a release **sem intervenção manual**.
- A release contém notas geradas, o `calculadora-v1.0.0.zip` e é marcada como **Latest**.
- Tags com hífen viram **Pre-release**.
- Você consegue remover/recriar uma tag errada com segurança em ambiente de estudo.

## 🚀 Desafio extra
1. Adote **Conventional Commits** e use **release-please** para abrir o PR de release e criar a tag sozinho ([[Automatizando convenções]]).
2. Configure categorias de notas em `.github/release.yml` (*Novidades*, *Correções*, *Documentação*).
3. Proteja tags `v*` com um *ruleset* (só administradores criam/apagam) ([[Proteção de branch e rulesets]]).
4. Assine as tags com `git tag -s` ([[Commits assinados com SSH]]).
5. Adicione `build` de um pacote Python (`python -m build`) e anexe `wheel` e `sdist` à release.
6. Notifique um canal (Slack/e-mail) ao publicar.

## ❓ Se algo deu errado
- Workflow não disparou → a tag foi enviada? (`git ls-remote --tags origin`); o arquivo existe na branch **da tag** ([[Problemas no GitHub, Actions e Pages]])
- `Resource not accessible by integration` → falta `permissions: contents: write`
- `tag already exists` → [[git tag]] (apagar e recriar apenas em estudo)

## ☑️ Checklist
- [ ] Tag anotada `v1.0.0` enviada
- [ ] Release criada pelo workflow com `.zip`
- [ ] Pré-lançamento com tag `-rc`
- [ ] `CHANGELOG.md` atualizado
- [ ] Sei corrigir uma tag errada e quando **não** devo fazê-lo

Próximo projeto: [[Projeto 11 - Issues, labels e Project para planejar trabalho]]

---
⬅️ Voltar ao MOC: [[MOC 17 - Projetos Práticos]]
