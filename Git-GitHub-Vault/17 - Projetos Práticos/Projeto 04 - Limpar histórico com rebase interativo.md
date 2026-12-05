---
titulo: "Projeto 04: Limpar histórico com rebase interativo"
aliases:
  - "Limpar histórico"
tags:
  - "gitgithub"
  - "projetos"
  - "rebase"
  - "historico"
tipo: "projeto"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[MOC 05 - Rebase e Histórico]]"
  - "[[Rebase interativo]]"
  - "[[Squash e fixup]]"
  - "[[Reescrita segura do histórico]]"
---
# Projeto 04: Limpar histórico com rebase interativo

> [!abstract] Resumo
> **Nível:** 🟡 intermediário · **Tempo:** 45 min · **Você vai praticar:** `rebase -i` com `reword`, `fixup`, `squash`, reordenação, `--fixup`/`--autosquash`, backup e `--force-with-lease`.

## 🎯 Objetivo
Transformar um histórico bagunçado (`wip`, `ops typo`...) em uma sequência **curta, lógica e bem descrita**, sem perder o código.

## ✅ Pré-requisitos
- Conhecer `add`, `commit`, `log` ([[MOC 03 - Fluxo Básico]])
- Ler [[Rebase interativo]] e [[Reescrita segura do histórico]]
- Editor configurado com `--wait` ([[Configurar o editor padrão]])

## 🪜 Passo a passo

### 1. Gere o "histórico bagunçado"
```bash
$ git init -b main lab-rebase && cd lab-rebase
$ echo "# Calculadora" > README.md
$ git add . && git commit -m "inicio"

$ echo "def soma(a, b): return a + b" > calc.py
$ git add . && git commit -m "wip"

$ echo "def subtrai(a, b): return a - b" >> calc.py
$ git commit -am "wip 2"

$ echo "Uma calculadora simples em Pytohn." >> README.md
$ git commit -am "readme"

$ sed -i.bak 's/Pytohn/Python/' README.md && rm README.md.bak
$ git commit -am "arruma typo"

$ printf "from calc import soma, subtrai\nassert soma(2, 3) == 5\nassert subtrai(5, 3) == 2\n" > test_calc.py
$ git add . && git commit -m "testes"
```
Confira:
```bash
$ git log --oneline
f6a7b8c (HEAD -> main) testes
e5f6a7b arruma typo
d4e5f6a readme
c3d4e5f wip 2
b2c3d4e wip
a1b2c3d inicio
```
> [!note] Sobre o `sed`
> A forma `sed -i.bak` funciona no Linux e no macOS. No Windows, use o Git Bash ou edite o README manualmente trocando `Pytohn` por `Python`.

### 2. Faça um backup
```bash
$ git branch backup/antes-da-limpeza
```
Se algo der errado: `git reset --hard backup/antes-da-limpeza`.

### 3. Abra o rebase interativo (todos os 6 commits)
```bash
$ git rebase -i --root
```
O editor abre com a lista (do **mais antigo para o mais novo**):
```text
pick a1b2c3d inicio
pick b2c3d4e wip
pick c3d4e5f wip 2
pick d4e5f6a readme
pick e5f6a7b arruma typo
pick f6a7b8c testes
```

### 4. Edite a lista
Objetivo: README em **um** commit, as operações em **outro**, e testes por último.
```text
reword a1b2c3d inicio
fixup d4e5f6a readme
fixup e5f6a7b arruma typo
pick b2c3d4e wip
squash c3d4e5f wip 2
reword f6a7b8c testes
```
O que cada linha faz:
- `reword a1b2c3d`: manterá o commit e permitirá **renomear** (o README original).
- `fixup d4e5f6a` e `fixup e5f6a7b`: **dobram** as edições do README no commit anterior (o do `inicio`), descartando as mensagens `readme` e `arruma typo`. Elas foram **movidas para cima** das operações.
- `pick b2c3d4e` + `squash c3d4e5f`: junta `wip` e `wip 2` em um só, **combinando as mensagens**.
- `reword f6a7b8c`: renomeia os testes.

Salve e feche o editor.

### 5. Responda aos prompts de mensagem
O Git abrirá o editor, na ordem, para:
1. **`reword` do README** → escreva `Adiciona README da calculadora`.
2. **`squash` das operações** → apague as mensagens antigas e escreva `Adiciona soma e subtração`.
3. **`reword` dos testes** → escreva `Adiciona testes da calculadora`.

Saída ao final:
```text
Successfully rebased and updated refs/heads/main.
```

### 6. Confira o resultado
```bash
$ git log --oneline
9a8b7c6 (HEAD -> main) Adiciona testes da calculadora
5d4c3b2 Adiciona soma e subtração
1f2e3d4 Adiciona README da calculadora
$ git diff backup/antes-da-limpeza main
```
O `git diff` entre o backup e a `main` deve ser **vazio**: o conteúdo final é idêntico; só o histórico mudou.

### 7. Corrigir um commit antigo com `--fixup`
Você percebe que faltou um comentário em `calc.py`:
```bash
$ echo "# Funções aritméticas" | cat - calc.py > tmp && mv tmp calc.py
$ git add calc.py
$ git commit --fixup 5d4c3b2
[main 7c6b5a4] fixup! Adiciona soma e subtração
$ git rebase -i --autosquash --root
```
Basta **salvar e fechar** o editor: o Git já deixa o `fixup!` ao lado do commit certo.
```bash
$ git log --oneline
b3a2c1d (HEAD -> main) Adiciona testes da calculadora
4e3d2c1 Adiciona soma e subtração
1f2e3d4 Adiciona README da calculadora
```
(Observe: os hashes dos commits afetados **mudaram**.)

## 🏁 Resultado esperado
- Histórico final com **3 commits** claros, em vez de 6.
- Conteúdo dos arquivos **idêntico** ao do backup (exceto a linha de comentário adicionada no passo 7).
- Você viu que hashes mudam após reescrever, e que o `backup/antes-da-limpeza` ainda guarda o histórico original.

## 🚀 Desafio extra
1. **Divida um commit**: crie um commit grande com dois arquivos, use `edit` no rebase, `git reset HEAD^` e faça dois commits ([[Rebase interativo]]).
2. **Rode testes em cada commit**: `git rebase -i --exec "python test_calc.py" --root` e veja qual commit falha.
3. Publique a branch no GitHub **antes** da limpeza, limpe e envie com `git push --force-with-lease` ([[Reescrita segura do histórico]]).
4. Ative `rebase.autoSquash true` e repita o passo 7 sem `--autosquash`.
5. Pratique `git rebase --abort`: inicie um rebase, troque a ordem de modo a gerar conflito e aborte.

## ❓ Se algo deu errado
- Rebase travado → [[Erros de rebase]]
- Apagou uma linha sem querer → `git reflog` + [[Recuperar commits perdidos]]
- Editor fecha sem esperar → [[Configurar o editor padrão]]

## ☑️ Checklist
- [ ] Criei branch de backup antes de começar
- [ ] Usei `reword`, `fixup`, `squash` e reordenei commits
- [ ] O `git diff` com o backup ficou vazio
- [ ] Usei `--fixup` + `--autosquash`
- [ ] Entendi por que não devo reescrever branches compartilhadas

Próximo projeto: [[Projeto 05 - Recuperar commit perdido com reflog]]

---
⬅️ Voltar ao MOC: [[MOC 17 - Projetos Práticos]]
