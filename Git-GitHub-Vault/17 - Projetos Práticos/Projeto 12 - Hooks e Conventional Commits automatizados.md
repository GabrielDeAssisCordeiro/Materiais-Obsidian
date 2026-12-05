---
titulo: "Projeto 12 (extra): Hooks e Conventional Commits automatizados"
aliases:
  - "Projeto 12"
  - "Hooks automatizados"
tags:
  - "gitgithub"
  - "projetos"
  - "git-avancado"
  - "boas-praticas"
  - "git"
tipo: "projeto"
nivel: "avancado"
criado: "2026-11-18"
relacionados:
  - "[[MOC 15 - Boas Práticas]]"
  - "[[Git hooks]]"
  - "[[Conventional Commits]]"
  - "[[Automatizando convenções]]"
---
# Projeto 12 (extra): Hooks e Conventional Commits automatizados

> [!abstract] Resumo
> **Nível:** 🔴 avançado · **Tempo:** 60 min · **Você vai praticar:** hook `commit-msg` em Bash, `core.hooksPath`, framework `pre-commit`, validação de título de PR por Action e mensagem padronizada.

## 🎯 Objetivo
Garantir, por automação, que **toda mensagem de commit** siga Conventional Commits e que **nada indevido** (conflito, segredo, arquivo gigante) seja commitado.

## ✅ Pré-requisitos
- Leitura de [[Git hooks]], [[Conventional Commits]] e [[Automatizando convenções]]
- Python/`pip` (para o framework `pre-commit`)
- Um repositório de teste (pode ser o `calculadora-ci`)

## 🪜 Passo a passo

### 1. Crie o hook `commit-msg` versionado
Hooks em `.git/hooks/` **não** são versionados; por isso usaremos uma pasta própria.
```bash
$ cd calculadora-ci
$ git switch -c chore/hooks
$ mkdir .githooks
```
`.githooks/commit-msg`
```bash
#!/usr/bin/env bash
msg_file="$1"
pattern='^(feat|fix|docs|style|refactor|perf|test|build|ci|chore|revert)(\([a-z0-9-]+\))?!?: .{1,72}$'

if ! head -n1 "$msg_file" | grep -Eq "$pattern"; then
  echo "Mensagem fora do padrão Conventional Commits." >&2
  echo "Exemplo: feat(busca): adiciona filtro por nome" >&2
  exit 1
fi
```
```bash
$ chmod +x .githooks/commit-msg
$ git config core.hooksPath .githooks
```

### 2. Teste o hook
```bash
$ echo "teste" > teste.txt && git add teste.txt
$ git commit -m "arrumei umas coisas"
Mensagem fora do padrão Conventional Commits.
Exemplo: feat(busca): adiciona filtro por nome
$ echo $?
1
$ git commit -m "chore: adiciona arquivo de teste"
[chore/hooks 7a8b9c0] chore: adiciona arquivo de teste
 1 file changed, 1 insertion(+)
```
O primeiro commit foi **bloqueado**; o segundo passou.

### 3. Adicione um hook `pre-commit` simples
`.githooks/pre-commit`
```bash
#!/usr/bin/env bash
# Bloqueia marcadores de conflito e prints de depuração no que será commitado
if git diff --cached -U0 | grep -E '^\+.*(<<<<<<<|>>>>>>>|breakpoint\(\)|print\("DEBUG)' > /dev/null; then
  echo "Remova marcadores de conflito/depuração antes de commitar." >&2
  exit 1
fi
```
```bash
$ chmod +x .githooks/pre-commit
$ echo 'print("DEBUG valor")' >> calc.py
$ git commit -am "fix: ajusta calculo"
Remova marcadores de conflito/depuração antes de commitar.
$ git restore calc.py          # desfaz o teste
```

### 4. Documente como ativar (para a equipe)
No `README.md`:
```markdown
## Desenvolvimento
Ative os hooks do projeto (uma vez por clone):

    git config core.hooksPath .githooks
```
Faça commit dos hooks:
```bash
$ git add .githooks README.md
$ git commit -m "chore: adiciona hooks de commit-msg e pre-commit"
```

### 5. Troque pela abordagem profissional: framework `pre-commit`
`.pre-commit-config.yaml`
```yaml
repos:
  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v4.6.0
    hooks:
      - id: trailing-whitespace
      - id: end-of-file-fixer
      - id: check-yaml
      - id: check-added-large-files
        args: ["--maxkb=500"]
      - id: check-merge-conflict
  - repo: https://github.com/compilerla/conventional-pre-commit
    rev: v3.4.0
    hooks:
      - id: conventional-pre-commit
        stages: [commit-msg]
  - repo: https://github.com/gitleaks/gitleaks
    rev: v8.18.4
    hooks:
      - id: gitleaks
```
```bash
$ git config --unset core.hooksPath          # o framework usa .git/hooks
$ pip install pre-commit
$ pre-commit install --hook-type pre-commit --hook-type commit-msg
pre-commit installed at .git/hooks/pre-commit
pre-commit installed at .git/hooks/commit-msg
$ pre-commit run --all-files
trim trailing whitespace.................................................Passed
fix end of files.........................................................Passed
check yaml...............................................................Passed
check for added large files..............................................Passed
check for merge conflicts................................................Passed
Detect hardcoded secrets.................................................Passed
```
> [!note] Versões dos hooks
> Os valores de `rev` mudam: atualize com `pre-commit autoupdate`.

### 6. Teste a barreira de segredos
```bash
$ echo 'AWS_KEY="AKIAIOSFODNN7EXAMPLE"' > config.txt     # valor de exemplo
$ git add config.txt
$ git commit -m "chore: adiciona configuracao"
...
Detect hardcoded secrets.................................................Failed
```
Remova o arquivo (`git restore --staged config.txt && rm config.txt`).

### 7. Valide o título do PR no GitHub
`.github/workflows/pr-title.yml`
```yaml
name: Validar título do PR
on:
  pull_request:
    types: [opened, edited, synchronize, reopened]
permissions:
  pull-requests: read
jobs:
  title:
    runs-on: ubuntu-latest
    steps:
      - uses: amannn/action-semantic-pull-request@v5
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
```
```bash
$ git add .pre-commit-config.yaml .github/workflows/pr-title.yml
$ git commit -m "ci: valida título de PR e adiciona pre-commit"
$ git push -u origin chore/hooks
$ gh pr create --title "arrumando hooks" --body "teste"
$ gh pr checks
Validar título do PR / title   fail
```
Edite o título para `chore: configura hooks e validação de título` e o check passa ✅.

### 8. Torne obrigatório
Em **Settings → Branches/Rulesets**, exija o check **Validar título do PR / title** na `main` ([[Proteção de branch e rulesets]]).

## 🏁 Resultado esperado
- Commits com mensagem fora do padrão são **bloqueados localmente**.
- Segredos, arquivos grandes e marcadores de conflito são barrados pelo `pre-commit`.
- PRs com título fora do padrão **falham** no CI.
- Você entende que hooks locais são **conveniência** e o CI é a **garantia**.

## 🚀 Desafio extra
1. Configure **commitlint** + **Husky** (se usar Node) ([[Automatizando convenções]]).
2. Acrescente **release-please** e gere uma release automática ([[Projeto 10 - Automatizar releases com tags]]).
3. Adicione `ruff` e `black` como hooks do `pre-commit`.
4. Crie um hook `pre-push` que roda `pytest -q`.
5. Meça o tempo dos hooks e mova os lentos para o CI.

## ❓ Se algo deu errado
- Hook não executa → nome sem `.sample`, `chmod +x`, shebang `#!/usr/bin/env bash`, fim de linha **LF** ([[Line endings e .gitattributes]])
- `core.hooksPath` e `pre-commit install` conflitam → use apenas um (`git config --unset core.hooksPath`)
- Preciso de exceção emergencial → `git commit --no-verify` (o CI ainda cobra)

## ☑️ Checklist
- [ ] `commit-msg` bloqueando mensagens inválidas
- [ ] Hooks versionados e documentados
- [ ] `pre-commit` com gitleaks e checagem de arquivos grandes
- [ ] Título de PR validado por Action
- [ ] Sei por que o CI precisa repetir as validações

Próximo: [[MOC 17 - Projetos Práticos]]

---
⬅️ Voltar ao MOC: [[MOC 17 - Projetos Práticos]]
