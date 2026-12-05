---
titulo: "Git hooks"
aliases:
  - "hooks"
  - "commit-msg"
  - "core.hooksPath"
tags:
  - "gitgithub"
  - "git-avancado"
  - "actions"
tipo: "conceito"
nivel: "avancado"
criado: "2026-11-18"
relacionados:
  - "[[Vazamento de segredos e credenciais]]"
  - "[[Conventional Commits]]"
  - "[[Automatizando convenções]]"
  - "[[Pré-commit Hooks]]"
---
# Git hooks

> [!info] O que são
> **Hooks** são **scripts executados automaticamente** pelo Git em momentos específicos (antes de commitar, depois de mesclar, antes do push...). Servem para **validar, padronizar e automatizar**.

## Onde ficam
```text
.git/hooks/
├── pre-commit.sample
├── commit-msg.sample
├── pre-push.sample
└── ...
```
Para ativar um hook: crie o arquivo **sem** `.sample`, com **permissão de execução**, e o nome **exato** do evento.

```bash
$ cp .git/hooks/pre-commit.sample .git/hooks/pre-commit
$ chmod +x .git/hooks/pre-commit
```

## Hooks do lado do cliente mais úteis
| Hook | Quando roda | Uso típico |
|---|---|---|
| `pre-commit` | **Antes** de criar o commit | Lint, formatação, testes rápidos, varredura de segredos |
| `prepare-commit-msg` | Ao preparar a mensagem | Preencher modelo |
| `commit-msg` | Depois de escrever a mensagem | Validar formato (Conventional Commits) |
| `post-commit` | Depois do commit | Notificações |
| `pre-push` | Antes do `push` | Rodar testes mais pesados |
| `pre-rebase` | Antes do rebase | Impedir rebase de branches publicadas |
| `post-merge` / `post-checkout` | Depois de merge/troca de branch | Reinstalar dependências |

Se o script sair com **código ≠ 0**, a operação (commit/push) é **cancelada**.

## Exemplo 1: `pre-commit`
`.git/hooks/pre-commit`
```bash
#!/usr/bin/env bash
# Bloqueia commit com marcadores de conflito ou console.log
if git diff --cached | grep -E '^\+.*(<<<<<<<|>>>>>>>|console\.log)' > /dev/null; then
  echo "Remova marcadores de conflito/console.log antes de commitar." >&2
  exit 1
fi
exit 0
```
```bash
$ git commit -m "Ajusta busca"
Remova marcadores de conflito/console.log antes de commitar.
$ echo $?
1
```

## Exemplo 2: `commit-msg` (Conventional Commits)
`.git/hooks/commit-msg`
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

## Compartilhar hooks com a equipe
A pasta `.git/hooks/` **não é versionada**. Duas formas de distribuir:

**1. `core.hooksPath` apontando para uma pasta do repositório**
```bash
$ mkdir .githooks
$ mv .git/hooks/pre-commit .githooks/pre-commit
$ git add .githooks
$ git config core.hooksPath .githooks       # cada pessoa roda uma vez
```
**2. Frameworks**
| Ferramenta | Característica |
|---|---|
| **pre-commit** (Python) | Arquivo `.pre-commit-config.yaml`; centenas de hooks prontos |
| **Husky** (Node) | Integra com `package.json` |
| **Lefthook** | Rápido, configuração em YAML |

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
```
```bash
$ pip install pre-commit
$ pre-commit install
pre-commit installed at .git/hooks/pre-commit
$ pre-commit run --all-files
```

## Hooks do lado do servidor
Rodam no servidor Git (`pre-receive`, `update`, `post-receive`). No GitHub você **não** instala hooks do servidor; use **branch protection**, **rulesets**, **Actions** e **webhooks** ([[Proteção de branch e rulesets]], [[MOC 12 - GitHub Actions]]).

## Erros comuns
> [!warning] O hook não executa
> Verifique: (1) nome **exato** sem `.sample`; (2) permissão de execução (`chmod +x`); (3) primeira linha com `#!/usr/bin/env bash`; (4) `core.hooksPath` não aponta para outro lugar.

> [!warning] `--no-verify` ignora hooks
> `git commit --no-verify` e `git push --no-verify` pulam `pre-commit`, `commit-msg` e `pre-push`. Hooks locais **não** são barreira de segurança: repita as validações no **CI**.

> [!warning] Hooks lentos
> Quem espera 30 s a cada commit passa a usar `--no-verify`. Mantenha o `pre-commit` rápido; mova o pesado para `pre-push` ou CI.

> [!tip] Finais de linha
> Scripts de hook precisam de **LF** (não CRLF) ([[Line endings e .gitattributes]]).

## Veja também

- [[Pré-commit Hooks]]

Próximo: [[Sparse-checkout e clones parciais]]

---
⬅️ Voltar ao MOC: [[MOC 14 - Git Avançado]]
