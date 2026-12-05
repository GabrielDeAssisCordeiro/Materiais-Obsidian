---
titulo: "git commit"
aliases:
  - "Gravar alterações"
  - "Fazer commit"
tags:
  - "gitgithub"
  - "fluxo-basico"
  - "commit"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[git add]]"
  - "[[git log]]"
  - "[[git diff]]"
  - "[[MOC 05 - Rebase e Histórico]]"
---
# git commit

> [!info] Para que serve
> Grava o que está no **staging** como um novo commit (snapshot) no histórico, com autor, data e mensagem.

## Sintaxe
```bash
git commit [-m "<mensagem>"] [-a] [--amend] [-v]
```

## Opções principais
| Opção | O que faz |
|---|---|
| `-m "msg"` | Define a mensagem na própria linha de comando |
| `-a` | Inclui automaticamente arquivos **rastreados** modificados (pula o `add`; não pega arquivos novos) |
| `-am "msg"` | Combina `-a` e `-m` |
| `-v` | Mostra o diff dentro do editor |
| `--amend` | Refaz o **último** commit (mensagem e/ou conteúdo) |
| `--allow-empty` | Permite commit sem alterações (útil para disparar CI) |
| `-S` | Assina o commit com GPG/SSH |
| `-F arquivo` | Lê a mensagem de um arquivo |
| `--no-verify` | Pula os hooks `pre-commit` e `commit-msg` |

## Exemplos reais
**1. Commit simples**
```bash
$ git add login.py README.md
$ git commit -m "Adiciona tela de login"
[main 7d1e4b2] Adiciona tela de login
 2 files changed, 34 insertions(+), 1 deletion(-)
 create mode 100644 login.py
```
Leitura: branch `main`, hash abreviado `7d1e4b2`, mensagem, resumo das mudanças e arquivos criados.

**2. Pular o `add` para arquivos já rastreados**
```bash
$ git commit -am "Corrige typo no README"
[main b41c8a0] Corrige typo no README
 1 file changed, 1 insertion(+), 1 deletion(-)
```

**3. Mensagem com corpo (abre o editor)**
```bash
$ git commit
```
No editor:
```text
Adiciona validação de e-mail no cadastro

O cadastro aceitava e-mails sem domínio, causando falhas no
envio de confirmações. Passa a validar o formato antes de salvar.
```

**4. Corrigir o último commit (ainda não enviado)**
```bash
$ git add arquivo-esquecido.py
$ git commit --amend --no-edit
[main 9a3c5e1] Adiciona tela de login
 Date: Wed Nov 18 10:42:15 2026 -0300
 3 files changed, 40 insertions(+), 1 deletion(-)
```
Note que o **hash mudou** (`7d1e4b2` → `9a3c5e1`): o commit foi substituído. Veja [[MOC 05 - Rebase e Histórico]].

**5. Só trocar a mensagem**
```bash
$ git commit --amend -m "Adiciona tela de login com validação"
```

## Boa mensagem de commit
```text
Resumo curto no imperativo (até ~50 caracteres)

Corpo opcional explicando o PORQUÊ, não só o quê.
Quebre linhas em ~72 caracteres.
```
Mais em [[MOC 15 - Boas Práticas]] (Conventional Commits).

## Erros comuns
> [!warning] `nothing to commit, working tree clean`
> Não há nada no staging nem modificado. Confira com [[git status]].

> [!warning] `no changes added to commit (use "git add" and/or "git commit -a")`
> Há modificações, mas nada foi preparado. Rode `git add` (ou use `-a` para arquivos já rastreados).

> [!warning] `Aborting commit due to empty commit message.`
> A mensagem ficou vazia ou o editor não esperou (falta `--wait`). Veja [[Configurar o editor padrão]].

> [!warning] `Author identity unknown`
> Falta configurar nome e e-mail: [[Configurar identidade]].

> [!warning] `--amend` em commit já enviado
> Reescrever um commit já publicado exige `push --force-with-lease` e afeta quem baixou. Evite em branches compartilhadas.

## Dicas
> [!tip] Commits pequenos e frequentes
> Um commit = uma mudança lógica. Fica mais fácil revisar, reverter e achar bugs.

> [!tip] Antes de commitar
> `git diff --staged` mostra exatamente o que vai entrar ([[git diff]]).

Próximo: [[git diff]]

---
⬅️ Voltar ao MOC: [[MOC 03 - Fluxo Básico]]
