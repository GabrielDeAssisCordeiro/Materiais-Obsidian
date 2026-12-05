---
titulo: "Projeto 01: Primeiro repositório"
aliases:
  - "Primeiro repositório"
tags:
  - "gitgithub"
  - "projetos"
  - "commit"
  - "github"
tipo: "projeto"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[MOC 03 - Fluxo Básico]]"
  - "[[Ciclo básico de trabalho]]"
  - "[[Conectando um repositório local ao GitHub]]"
  - "[[Arquivo gitignore]]"
---
# Projeto 01: Primeiro repositório

> [!abstract] Resumo
> **Nível:** 🟢 iniciante · **Tempo:** 30–45 min · **Você vai praticar:** `init`, `status`, `add`, `commit`, `diff`, `log`, `.gitignore`, `remote`, `push`.

## 🎯 Objetivo
Criar um repositório do zero, fazer commits bem descritos, ignorar arquivos indesejados e publicar o projeto no GitHub.

## ✅ Pré-requisitos
- Git instalado e configurado ([[Verificar a instalação]], [[Configurar identidade]])
- Conta no GitHub ([[Criando conta e perfil no GitHub]])
- Um terminal e um editor de texto

## 🪜 Passo a passo

### 1. Confira o ambiente
```bash
$ git --version
git version 2.43.0
$ git config --global user.name
Ana Souza
$ git config --global user.email
ana@exemplo.com
```
Se algum campo vier vazio, configure-o ([[Configurar identidade]]).

### 2. Crie o projeto
```bash
$ mkdir meu-primeiro-repo
$ cd meu-primeiro-repo
$ git init -b main
Initialized empty Git repository in /home/ana/meu-primeiro-repo/.git/
```

### 3. Primeiro arquivo e primeiro commit
```bash
$ echo "# Meu primeiro repositório" > README.md
$ echo "Projeto de estudos de Git e GitHub." >> README.md
$ git status
On branch main

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	README.md

nothing added to commit but untracked files present (use "git add" to track)
$ git add README.md
$ git commit -m "Adiciona README inicial"
[main (root-commit) a1b2c3d] Adiciona README inicial
 1 file changed, 2 insertions(+)
 create mode 100644 README.md
```

### 4. Arquivos que não devem ser versionados
Crie um arquivo de notas pessoais e um de "segredo" fictício:
```bash
$ echo "lembrar de estudar rebase" > notas.txt
$ echo "TOKEN=abc123" > segredo.env
$ git status -s
?? notas.txt
?? segredo.env
```
Agora ignore ambos com um `.gitignore`:
```bash
$ printf "segredo.env\nnotas.txt\n" > .gitignore
$ git status -s
?? .gitignore
$ git check-ignore -v segredo.env
.gitignore:1:segredo.env	segredo.env
$ git add .gitignore
$ git commit -m "Adiciona .gitignore"
[main b2c3d4e] Adiciona .gitignore
 1 file changed, 2 insertions(+)
 create mode 100644 .gitignore
```
> [!tip] Conferiu?
> `git status` não deve mais listar `notas.txt` nem `segredo.env`.

### 5. Altere, revise e commite
```bash
$ echo "" >> README.md
$ echo "## Como usar" >> README.md
$ echo "Clone o repositório e leia os commits com git log." >> README.md
$ git diff
diff --git a/README.md b/README.md
index 3b18e51..a9d4f2c 100644
--- a/README.md
+++ b/README.md
@@ -1,2 +1,5 @@
 # Meu primeiro repositório
 Projeto de estudos de Git e GitHub.
+
+## Como usar
+Clone o repositório e leia os commits com git log.
$ git commit -am "Documenta como usar o projeto"
[main c3d4e5f] Documenta como usar o projeto
 1 file changed, 3 insertions(+)
```

### 6. Veja o histórico
```bash
$ git log --oneline
c3d4e5f (HEAD -> main) Documenta como usar o projeto
b2c3d4e Adiciona .gitignore
a1b2c3d Adiciona README inicial
```

### 7. Publique no GitHub
1. No GitHub: **+ → New repository**, nome `meu-primeiro-repo`, **sem** README, `.gitignore` ou licença ([[Criando um repositório no GitHub]]).
2. No terminal:
```bash
$ git remote add origin git@github.com:SEU-USUARIO/meu-primeiro-repo.git
$ git push -u origin main
Enumerating objects: 9, done.
...
To github.com:SEU-USUARIO/meu-primeiro-repo.git
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.
```
(Se usar HTTPS, a URL é `https://github.com/SEU-USUARIO/meu-primeiro-repo.git`. Veja [[Autenticação - HTTPS vs SSH]].)

## 🏁 Resultado esperado
- Pasta com `.git`, `README.md` e `.gitignore`.
- `notas.txt` e `segredo.env` **existem no disco**, mas **não** aparecem no GitHub.
- `git log --oneline` mostra 3 commits com mensagens claras.
- O repositório aparece em `github.com/SEU-USUARIO/meu-primeiro-repo` com os 3 commits.

```bash
$ git status -sb
## main...origin/main
```

## 🚀 Desafio extra
1. Crie um alias `lg` para `log --oneline --graph --decorate --all` ([[Aliases do Git]]).
2. Adicione uma **licença MIT** pelo GitHub, depois traga-a com `git pull` ([[Licenças de código aberto]]).
3. Crie a tag anotada `v0.1.0` e envie-a ([[git tag]]).
4. Explore `.git`: `cat .git/HEAD`, `git cat-file -p HEAD` ([[Anatomia da pasta .git]]).
5. Reescreva o README com o que aprendeu ([[README e Markdown no GitHub]]).

## ❓ Se algo deu errado
- `Author identity unknown` → [[Erros de commit e identidade]]
- `Permission denied (publickey)` → [[Erros de autenticação e permissão]]
- `rejected` no push → [[Erros de push]]

## ☑️ Checklist
- [ ] 3 commits com mensagens no imperativo
- [ ] `.gitignore` funcionando
- [ ] Repositório publicado e conferido no navegador
- [ ] Sei explicar a diferença entre `git add` e `git commit`

Próximo projeto: [[Projeto 02 - Resolver conflito de merge]]

---
⬅️ Voltar ao MOC: [[MOC 17 - Projetos Práticos]]
