---
titulo: "Exercícios — Nível 3 (Avançado)"
aliases:
  - "Exercícios avançado"
  - "Nível 3"
  - "Exercícios - Nível 3 (Avançado)"
tags:
  - "gitgithub"
  - "exercicios"
tipo: "exercicio"
nivel: "avancado"
criado: "2026-11-18"
relacionados:
  - "[[MOC 18 - Exercícios]]"
  - "[[MOC 12 - GitHub Actions]]"
  - "[[MOC 13 - Segurança]]"
  - "[[MOC 14 - Git Avançado]]"
---
# Exercícios — Nível 3 (Avançado)

> [!abstract] Como usar
> Pressupõe os níveis 1 e 2. Muitos exercícios pedem **YAML válido**: valide com `actionlint` ou colando no GitHub. Tempo sugerido: 3 a 4 horas.

## Parte A: GitHub Actions

### Exercício 3.1 — Workflow de CI

Escreva um workflow `.github/workflows/ci.yml` que, em **push na `main`** e em **Pull Requests**, instale as dependências de um projeto Python (3.12, com cache de `pip`) e rode `pytest`. Use permissões mínimas e cancele execuções obsoletas.

> [!success]- Gabarito
> ```yaml
> name: CI
> on:
>   push:
>     branches: [main]
>   pull_request:
> permissions:
>   contents: read
> concurrency:
>   group: ci-${{ github.ref }}
>   cancel-in-progress: true
> jobs:
>   test:
>     runs-on: ubuntu-latest
>     timeout-minutes: 10
>     steps:
>       - uses: actions/checkout@v4
>       - uses: actions/setup-python@v5
>         with:
>           python-version: "3.12"
>           cache: pip
>       - run: pip install -r requirements.txt
>       - run: pytest -q
> ```
> Veja [[CI na prática - testes e lint]].

### Exercício 3.2 — Quantos jobs a matriz gera?

```yaml
strategy:
  matrix:
    os: [ubuntu-latest, windows-latest, macos-latest]
    python-version: ["3.10", "3.11", "3.12"]
    exclude:
      - os: macos-latest
        python-version: "3.10"
```
Quantos jobs rodam? O que `fail-fast: false` altera?

> [!success]- Gabarito
> 3 × 3 = 9 combinações − 1 excluída = **8 jobs**.
>
> `fail-fast: false` evita que a falha de um job **cancele os demais** da matriz. Veja [[Matrizes de build]].

### Exercício 3.3 — Ache os problemas do workflow

Este workflow (YAML válido) tem **pelo menos quatro** problemas de lógica ou segurança. Liste-os.
```yaml
name: Testes e deploy
on:
  pull_request:
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - run: pip install -r requirements.txt
      - run: pytest
  deploy:
    runs-on: ubuntu-latest
    steps:
      - run: echo "Deploy de ${{ github.event.pull_request.title }}"
        env:
          TOKEN: ${{ secrets.DEPLOY_TOKEN }}
```

> [!success]- Gabarito
> 1. **Sem `actions/checkout`**: o runner não tem o código.
> 2. **Sem `setup-python`**: não há garantia da versão do Python nem cache.
> 3. **`deploy` roda em paralelo** com `test`; falta `needs: test`.
> 4. **Deploy em evento de PR**: deveria ser em `push` na `main` (ou ambiente protegido).
> 5. **Injeção**: `${{ github.event.pull_request.title }}` direto no `run`; use `env`.
> 6. **Sem `permissions`** explícitas (menor privilégio) e sem `environment` com aprovação para deploy.
>
> Veja [[Segurança de workflows do Actions]].

### Exercício 3.4 — Corrigir a injeção de comandos

Reescreva o passo de forma segura:
```yaml
- run: echo "Titulo da issue - ${{ github.event.issue.title }}"
```

> [!success]- Gabarito
> ```yaml
> - name: Mostrar título
>   env:
>     TITULO: ${{ github.event.issue.title }}
>   run: echo "Titulo da issue - $TITULO"
> ```
> O valor chega como **variável de ambiente** (dado), não é interpolado no código do shell. Veja [[Segurança de workflows do Actions]].

### Exercício 3.5 — Deploy com aprovação

Como configurar o GitHub para que o job `deploy-production` só rode **após aprovação manual** de um revisor? Escreva o trecho do workflow.

> [!success]- Gabarito
> 1. **Settings → Environments → New environment** `production`.
> 2. Ative **Required reviewers** (pessoas/times) e, se quiser, restrinja as branches.
> 3. No workflow:
> ```yaml
> jobs:
>   deploy-production:
>     runs-on: ubuntu-latest
>     environment:
>       name: production
>       url: https://exemplo.com
>     steps:
>       - run: echo "deploy"
> ```
> O job fica em *Waiting* até a aprovação. Veja [[CD e deploy com environments]].

### Exercício 3.6 — Dependabot

Escreva um `dependabot.yml` que atualize semanalmente as dependências **npm** (raiz) e as **GitHub Actions**, agrupando atualizações *minor* e *patch* do npm em um só PR.

> [!success]- Gabarito
> ```yaml
> version: 2
> updates:
>   - package-ecosystem: "npm"
>     directory: "/"
>     schedule:
>       interval: "weekly"
>     groups:
>       minor-and-patch:
>         update-types:
>           - "minor"
>           - "patch"
>   - package-ecosystem: "github-actions"
>     directory: "/"
>     schedule:
>       interval: "weekly"
> ```
> Veja [[Dependabot e alertas de segurança]].

## Parte B: Segurança

### Exercício 3.7 — SSH e assinatura

Liste, em ordem, os passos para: gerar uma chave Ed25519, cadastrá-la no GitHub e usá-la também para **assinar commits**.

> [!success]- Gabarito
> ```bash
> ssh-keygen -t ed25519 -C "voce@exemplo.com"
> eval "$(ssh-agent -s)" && ssh-add ~/.ssh/id_ed25519
> cat ~/.ssh/id_ed25519.pub          # copiar a chave PÚBLICA
> ```
> 1. GitHub → **Settings → SSH and GPG keys**: cadastrar como **Authentication Key**.
> 2. Cadastrar a **mesma** chave como **Signing Key**.
> 3. Configurar o Git:
> ```bash
> git config --global gpg.format ssh
> git config --global user.signingkey ~/.ssh/id_ed25519.pub
> git config --global commit.gpgsign true
> ssh -T git@github.com
> ```
> Veja [[Chaves SSH]] e [[Commits assinados com SSH]].

### Exercício 3.8 — Token commitado

Um token foi commitado e enviado (`push`) há 3 commits. Ordene as ações: (a) limpar o histórico com `git filter-repo`; (b) revogar o token; (c) verificar uso indevido; (d) `push --force` e avisar a equipe; (e) prevenir recorrência (secret scanning, hook).

> [!success]- Gabarito
> **b → c → a → d → e.**
>
> **Revogar primeiro** (b): o segredo deve ser considerado comprometido. Depois verificar abuso (c), limpar o histórico (a), publicar o histórico reescrito e avisar a equipe (d) e prevenir (e). Veja [[Vazamento de segredos e credenciais]].

### Exercício 3.9 — Tipos de 2FA

Ordene por resistência a *phishing* (do mais ao menos): SMS, app autenticador (TOTP), passkey/chave FIDO2.

> [!success]- Gabarito
> **Passkey/FIDO2 > TOTP > SMS.** Chaves FIDO2 só funcionam no domínio verdadeiro; TOTP pode ser digitado em página falsa; SMS ainda sofre com troca de chip (SIM swap). Veja [[Autenticação em dois fatores - 2FA]].

## Parte C: Git avançado

### Exercício 3.10 — `bisect` automatizado

Um teste (`pytest tests/test_preco.py`) passava na tag `v1.0.0` e falha hoje. Descreva como achar o commit culpado **automaticamente**, e o que significa o código de saída `125` num script.

> [!success]- Gabarito
> ```bash
> git bisect start HEAD v1.0.0
> git bisect run pytest tests/test_preco.py -q
> git bisect reset
> ```
> O Git testa commits no meio do intervalo (busca binária) até apontar o **primeiro commit ruim**. No script, `0` = bom, `1–127` (exceto 125) = ruim, **`125` = pular** (commit que não dá para testar, ex.: não compila). Veja [[git bisect]].

### Exercício 3.11 — Hotfix sem largar a feature

Você está no meio de `feature/a` e precisa de um hotfix a partir da `main`. Mostre como usar **worktree** e como limpar depois.

> [!success]- Gabarito
> ```bash
> git worktree add ../meu-projeto-hotfix -b hotfix/pagamento main
> cd ../meu-projeto-hotfix
> # corrige, commita, push, abre PR
> cd ../meu-projeto
> git worktree remove ../meu-projeto-hotfix
> git branch -d hotfix/pagamento       # depois de mesclar
> ```
> Veja [[git worktree]].

### Exercício 3.12 — Submódulo

Adicione `https://github.com/org/util.git` como submódulo em `libs/util`. Qual arquivo novo aparece? Como um colega deve clonar o projeto já com o submódulo? Qual a armadilha ao enviar?

> [!success]- Gabarito
> ```bash
> git submodule add https://github.com/org/util.git libs/util
> git commit -m "Adiciona submódulo libs/util"
> ```
> Aparece `.gitmodules`. O colega faz `git clone --recurse-submodules <url>` (ou `git submodule update --init --recursive`).
>
> **Armadilha:** enviar o projeto pai apontando para um commit do submódulo que **só existe na sua máquina**. Envie o submódulo **antes**. Veja [[Submódulos do Git]].

### Exercício 3.13 — Git LFS

Configure o LFS para `*.psd` num repositório novo e diga como **migrar** PSDs já commitados. O que precisa ser commitado primeiro?

> [!success]- Gabarito
> ```bash
> git lfs install
> git lfs track "*.psd"
> git add .gitattributes
> git commit -m "Configura LFS para PSD"
> ```
> Migração do histórico (reescreve hashes):
> ```bash
> git lfs migrate import --include="*.psd" --everything
> git push --force-with-lease --all
> ```
> O `.gitattributes` deve ser commitado **antes** dos arquivos. Veja [[Git LFS]].

### Exercício 3.14 — Monorepo grande

Como clonar rapidamente um monorepo e trabalhar **apenas** com `services/api`?

> [!success]- Gabarito
> ```bash
> git clone --filter=blob:none --sparse https://github.com/org/monorepo.git
> cd monorepo
> git sparse-checkout set services/api
> ```
> `--filter=blob:none` evita baixar todos os arquivos; `sparse-checkout` materializa só a pasta pedida. Veja [[Sparse-checkout e clones parciais]].

### Exercício 3.15 — Backport com rastreabilidade

Uma correção (commit `5f4e3d2`) está na `main` e precisa ir para `release/1.3`, registrando a origem. Como?

> [!success]- Gabarito
> ```bash
> git switch release/1.3
> git cherry-pick -x 5f4e3d2
> # em conflito: resolver, git add, git cherry-pick --continue
> ```
> `-x` acrescenta "(cherry picked from commit ...)" à mensagem. Veja [[git cherry-pick]].

### Exercício 3.16 — Remover `.env` do histórico

O `.env` com segredos foi commitado há meses. Descreva como removê-lo de **todo o histórico** e os cuidados posteriores.

> [!success]- Gabarito
> ```bash
> git clone --mirror git@github.com:org/repo.git && cd repo.git
> git filter-repo --invert-paths --path .env
> git remote add origin git@github.com:org/repo.git
> git push --force --all
> git push --force --tags
> ```
> Cuidados: **revogar** as credenciais; avisar a equipe (todos reclonam); cobrir branches/tags/forks; pedir ao suporte do GitHub a limpeza de caches se necessário; adicionar `.env` ao `.gitignore`. Veja [[Vazamento de segredos e credenciais]].

### Exercício 3.17 — Hook `commit-msg`

Escreva um hook `commit-msg` em Bash que **rejeite** mensagens cuja primeira linha tenha mais de 72 caracteres ou não comece com `feat`, `fix`, `docs` ou `chore`. Como compartilhá-lo com a equipe?

> [!success]- Gabarito
> `.githooks/commit-msg`
> ```bash
> #!/usr/bin/env bash
> primeira_linha="$(head -n1 "$1")"
> if [ "${#primeira_linha}" -gt 72 ]; then
>   echo "Primeira linha com mais de 72 caracteres." >&2
>   exit 1
> fi
> if ! echo "$primeira_linha" | grep -Eq '^(feat|fix|docs|chore)(\(.+\))?: '; then
>   echo "Use o prefixo feat, fix, docs ou chore." >&2
>   exit 1
> fi
> ```
> ```bash
> chmod +x .githooks/commit-msg
> git config core.hooksPath .githooks      # cada pessoa, uma vez
> ```
> Repita a validação no CI: hooks locais podem ser ignorados com `--no-verify`. Veja [[Git hooks]].

## Parte D: Cenários reais e design

### Exercício 3.18 — Diagnóstico de mensagens

Para cada mensagem, diga a **causa** e a **solução**: (a) `Unable to create '.git/index.lock': File exists`; (b) `! [rejected] feature -> feature (non-fast-forward)` logo após um rebase; (c) `remote: error: GH006: Protected branch update failed`; (d) `Permission denied (publickey)`; (e) `fatal: refusing to merge unrelated histories`; (f) `fatal: detected dubious ownership in repository`.

> [!success]- Gabarito
> | Mensagem | Causa | Solução |
> |---|---|---|
> | (a) `index.lock` | Outro processo Git ativo ou trava deixada por um travamento | Confirmar que nada roda e `rm .git/index.lock` |
> | (b) rejected após rebase | O rebase reescreveu commits; o remoto tem a versão antiga | `git push --force-with-lease` (branch **só sua**) |
> | (c) GH006 | Branch protegida exige PR | Criar branch, push e abrir PR |
> | (d) publickey | Chave não cadastrada/carregada, ou conta errada | `ssh-add -l`, cadastrar a `.pub`, `ssh -vT git@github.com` |
> | (e) unrelated histories | Históricos sem ancestral comum | `git pull origin main --allow-unrelated-histories` (se intencional) |
> | (f) dubious ownership | Pasta de outro dono do sistema de arquivos | `git config --global --add safe.directory <caminho>` (se confiável) |
>
> Veja [[MOC 16 - Solução de Problemas]].

### Exercício 3.19 — Reescrever `main` para remover binário

Um colega propõe **reescrever o histórico da `main`** para remover um binário de 300 MB. Quais riscos e qual processo seguro?

> [!success]- Gabarito
> **Riscos:** todos os hashes mudam; clones, forks, PRs abertos e tags ficam divergentes; trabalho local não enviado pode se perder; releases ligadas a tags antigas.
>
> **Processo:** avisar e agendar; backup (`git clone --mirror`); `git filter-repo` em um clone novo; desativar proteções temporariamente; `push --force --all` e `--tags`; todos **reclonam** (ou resetam) e rebaseiam branches; reativar proteções; considerar **LFS** para o futuro. Veja [[Reescrita segura do histórico]].

### Exercício 3.20 — CI em monorepo e check obrigatório

Em um monorepo, o workflow `api.yml` só roda quando `services/api/**` muda, mas o check `test` é **obrigatório** na `main`. O que acontece em um PR que só altera `docs/`? Como resolver?

> [!success]- Gabarito
> O check **nunca roda**, e o PR fica em "Expected — Waiting for status to be reported", **bloqueado**.
>
> **Soluções:** (1) um job **agregador** sempre executado, que decide se precisa checar algo; (2) rodar o workflow sempre e fazer os passos pesados condicionais; (3) ajustar as regras para não exigir o check por caminho. Veja [[Monorepo vs multi-repo]].

### Exercício 3.21 — Projete a automação de releases

Desenhe (em tópicos) um processo de release **100% automático** para um projeto com Conventional Commits: da mensagem do commit até a GitHub Release.

> [!success]- Gabarito
> 1. Time escreve commits `feat`/`fix` (validados por **hook** e por **título do PR**).
> 2. PRs entram na `main` via **squash** (título = mensagem convencional).
> 3. **release-please** (ou semantic-release) calcula a versão (SemVer) e abre um **PR de release** com `CHANGELOG.md`.
> 4. Ao mesclar esse PR, é criada a **tag** `vX.Y.Z` e a **GitHub Release** com notas.
> 5. A tag dispara um workflow que **testa, empacota e anexa** artefatos / faz deploy com **environment** aprovado.
> 6. Proteções: tags `v*` protegidas por ruleset; permissões mínimas; tokens curtos.
>
> Veja [[Automatizando convenções]] e [[Projeto 10 - Automatizar releases com tags]].

## ☑️ Autoavaliação
- [ ] Escrevo workflows com permissões mínimas, matriz e cache
- [ ] Identifico e corrijo vulnerabilidades em workflows
- [ ] Respondo a um vazamento de segredo na ordem certa
- [ ] Uso `bisect`, `worktree`, `cherry-pick`, hooks e LFS
- [ ] Diagnostico mensagens de erro sem decorar

> [!tip] Próximo passo
> Teste seus conceitos no [[Quiz - Conceitos de Git e GitHub]] e finalize com o [[Simulado prático final]].

---
⬅️ Voltar ao MOC: [[MOC 18 - Exercícios]]
