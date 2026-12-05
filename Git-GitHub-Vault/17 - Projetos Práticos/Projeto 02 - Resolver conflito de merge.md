---
titulo: "Projeto 02: Resolver conflito de merge"
aliases:
  - "Praticar conflitos"
tags:
  - "gitgithub"
  - "projetos"
  - "merge"
tipo: "projeto"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[MOC 04 - Branches e Merge]]"
  - "[[Resolvendo conflitos de merge]]"
  - "[[git merge]]"
  - "[[Projeto 01 - Primeiro repositório]]"
---
# Projeto 02: Resolver conflito de merge

> [!abstract] Resumo
> **Nível:** 🟢 iniciante · **Tempo:** 30 min · **Você vai praticar:** criar branches, provocar um conflito, resolvê-lo, abortar um merge e usar `restore --ours/--theirs`.

## 🎯 Objetivo
Perder o medo de conflitos: provocá-los de propósito em um laboratório e resolvê-los de três maneiras.

## ✅ Pré-requisitos
- [[Projeto 01 - Primeiro repositório]] (ou conhecimento de `add` e `commit`)
- Leitura de [[git merge]] e [[git switch]]

## 🪜 Passo a passo

### 1. Prepare o laboratório
```bash
$ mkdir lab-conflito && cd lab-conflito
$ git init -b main
$ printf 'Linha 1: titulo\nLinha 2: saudacao padrao\nLinha 3: rodape\n' > mensagem.txt
$ git add mensagem.txt
$ git commit -m "Cria mensagem.txt"
[main (root-commit) 1a2b3c4] Cria mensagem.txt
 1 file changed, 3 insertions(+)
 create mode 100644 mensagem.txt
```

### 2. Mude a **mesma linha** em duas branches
**Na branch de feature**
```bash
$ git switch -c feature/saudacao
Switched to a new branch 'feature/saudacao'
$ printf 'Linha 1: titulo\nLinha 2: Oi, tudo bem?\nLinha 3: rodape\n' > mensagem.txt
$ git commit -am "Muda saudação para Oi, tudo bem?"
[feature/saudacao 2b3c4d5] Muda saudação para Oi, tudo bem?
 1 file changed, 1 insertion(+), 1 deletion(-)
```
**Na main**
```bash
$ git switch main
Switched to branch 'main'
$ printf 'Linha 1: titulo\nLinha 2: Bem-vindo!\nLinha 3: rodape\n' > mensagem.txt
$ git commit -am "Muda saudação para Bem-vindo!"
[main 3c4d5e6] Muda saudação para Bem-vindo!
 1 file changed, 1 insertion(+), 1 deletion(-)
```

### 3. Provoque o conflito
```bash
$ git merge feature/saudacao
Auto-merging mensagem.txt
CONFLICT (content): Merge conflict in mensagem.txt
Automatic merge failed; fix conflicts and then commit the result.
$ git status
On branch main
You have unmerged paths.
  (fix conflicts and run "git commit")
  (use "git merge --abort" to abort the merge)

Unmerged paths:
  (use "git add <file>..." to mark resolution)
	both modified:   mensagem.txt

no changes added to commit (use "git add" and/or "git commit -a")
```

### 4. Leia os marcadores
```bash
$ cat mensagem.txt
Linha 1: titulo
<<<<<<< HEAD
Linha 2: Bem-vindo!
=======
Linha 2: Oi, tudo bem?
>>>>>>> feature/saudacao
Linha 3: rodape
```
- Entre `<<<<<<< HEAD` e `=======`: a versão da **main** (branch atual).
- Entre `=======` e `>>>>>>>`: a versão de **feature/saudacao**.

### 5. Resolução A: combinar as duas versões
Reescreva o arquivo sem marcadores:
```bash
$ printf 'Linha 1: titulo\nLinha 2: Bem-vindo! Oi, tudo bem?\nLinha 3: rodape\n' > mensagem.txt
$ git add mensagem.txt
$ git commit -m "Integra feature/saudacao combinando as saudações"
[main 4d5e6f7] Integra feature/saudacao combinando as saudações
```
Confira o grafo:
```bash
$ git log --oneline --graph --all
*   4d5e6f7 (HEAD -> main) Integra feature/saudacao combinando as saudações
|\
| * 2b3c4d5 (feature/saudacao) Muda saudação para Oi, tudo bem?
* | 3c4d5e6 Muda saudação para Bem-vindo!
|/
* 1a2b3c4 Cria mensagem.txt
```

### 6. Resolução B: ficar com **um dos lados**
Volte a `main` ao estado anterior ao merge para treinar de novo (a branch da feature continua intacta):
```bash
$ git reset --hard 3c4d5e6
HEAD is now at 3c4d5e6 Muda saudação para Bem-vindo!
$ git merge feature/saudacao
CONFLICT (content): Merge conflict in mensagem.txt
$ git restore --theirs mensagem.txt      # fica com a versão da feature
$ cat mensagem.txt
Linha 1: titulo
Linha 2: Oi, tudo bem?
Linha 3: rodape
$ git add mensagem.txt
$ git commit -m "Integra feature/saudacao ficando com a versão da feature"
```
(Para ficar com a da `main`, use `git restore --ours mensagem.txt`.)

### 7. Resolução C: **desistir** do merge
```bash
$ git reset --hard 3c4d5e6
$ git merge feature/saudacao
CONFLICT (content): Merge conflict in mensagem.txt
$ git merge --abort
$ git status
On branch main
nothing to commit, working tree clean
```
O repositório voltou exatamente ao estado de antes do merge.

### 8. Experimente uma ferramenta visual
Abra o repositório no VS Code, refaça o merge e use os botões **Accept Current Change**, **Accept Incoming Change** e **Accept Both Changes** ([[Resolvendo conflitos de merge]]).

## 🏁 Resultado esperado
- Você provocou, leu e resolveu um conflito de três modos (combinando, escolhendo um lado e abortando).
- `git log --oneline --graph --all` mostra o commit de merge com **dois pais**.
- Nenhum marcador `<<<<<<<` restou em arquivos commitados: `git grep -n '^<<<<<<<'` não retorna nada.

## 🚀 Desafio extra
1. Ative `merge.conflictStyle zdiff3` e refaça: observe o **ancestral comum** nos marcadores.
2. Provoque um conflito **modify/delete**: apague o arquivo em uma branch e edite-o na outra.
3. Ative `rerere` (`git config rerere.enabled true`), resolva um conflito, desfaça o merge e refaça: o Git reaplica a resolução sozinho.
4. Configure `git mergetool` com o VS Code.
5. Faça o mesmo cenário com `git rebase main` e observe que `ours`/`theirs` se invertem ([[git rebase]]).

## ❓ Se algo deu errado
- Ficou preso no meio do merge → [[Erros de pull e merge]] (`MERGE_HEAD exists`)
- Commitou os marcadores sem querer → `git grep -n '^<<<<<<<'` e corrija com novo commit

## ☑️ Checklist
- [ ] Li corretamente os três marcadores
- [ ] Usei `git add` para marcar como resolvido
- [ ] Usei `git merge --abort` com sucesso
- [ ] Sei o que são `--ours` e `--theirs`

Próximo projeto: [[Projeto 03 - Feature branch com Pull Request]]

---
⬅️ Voltar ao MOC: [[MOC 17 - Projetos Práticos]]
