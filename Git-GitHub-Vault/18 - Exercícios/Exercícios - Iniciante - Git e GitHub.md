---
titulo: "Exercícios — Nível 1 (Iniciante)"
aliases:
  - "Exercícios iniciante"
  - "Nível 1"
  - "Exercícios - Nível 1 (Iniciante)"
tags:
  - "gitgithub"
  - "exercicios"
tipo: "exercicio"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[MOC 18 - Exercícios]]"
  - "[[MOC 03 - Fluxo Básico]]"
  - "[[MOC 04 - Branches e Merge]]"
  - "[[Cheat Sheet - Comandos essenciais]]"
---
# Exercícios — Nível 1 (Iniciante)

> [!abstract] Como usar
> Tente resolver **antes** de abrir o gabarito. Pratique em um repositório de laboratório. Cada exercício aponta para a nota onde o tema é explicado.
> Tempo sugerido: 1 a 2 horas. Meta: acertar pelo menos 80%.

## Parte A: Fundamentos

### Exercício 1.1 — Git ou GitHub?

Classifique cada item como **Git**, **GitHub** ou **ambos**: (a) `git commit`; (b) Pull Request; (c) branch; (d) Issues; (e) funciona sem internet; (f) GitHub Actions.

> [!success]- Gabarito
> | Item | Resposta |
> |---|---|
> | (a) `git commit` | Git |
> | (b) Pull Request | GitHub (recurso da plataforma) |
> | (c) branch | Git (e também exibida no GitHub) |
> | (d) Issues | GitHub |
> | (e) funciona sem internet | Git (commits, branches, histórico são locais) |
> | (f) GitHub Actions | GitHub |
>
> Veja [[Git vs GitHub]].

### Exercício 1.2 — As três áreas

Você editou `app.py`, rodou `git add app.py`, e depois editou `app.py` de novo (sem novo `add`). Em quais áreas existem versões diferentes do arquivo? O que o próximo `git commit` grava?

> [!tip]- Dica
> Lembre: `git add` fotografa o arquivo **naquele momento**.

> [!success]- Gabarito
> Existem **três** versões: a do **último commit** (repositório), a da **primeira edição** (staging) e a da **segunda edição** (diretório de trabalho).
>
> O `git commit` grava **a versão do staging** (primeira edição). A segunda edição continua como "modificada" e só entra com outro `git add`.
>
> `git status` mostrará `MM app.py` em formato curto. Veja [[As três áreas do Git]].

### Exercício 1.3 — Centralizado ou distribuído

Explique em duas frases por que o Git é considerado **distribuído** e cite uma vantagem prática disso.

> [!success]- Gabarito
> Cada clone contém **todo o histórico** do repositório, não apenas a versão atual; não há um único servidor indispensável.
>
> Vantagem: é possível **commitar, ver histórico e criar branches sem internet**, e cada clone serve de backup completo. Veja [[Tipos de sistemas de controle de versão]].

### Exercício 1.4 — Instalação

Quais comandos confirmam que o Git está instalado e **onde** está o executável (Linux/macOS e Windows PowerShell)?

> [!success]- Gabarito
> ```bash
> git --version
> which git            # Linux, macOS, Git Bash
> ```
> ```powershell
> git --version
> Get-Command git      # PowerShell
> ```
> Veja [[Verificar a instalação]].

## Parte B: Configuração

### Exercício 1.5 — Identidade

Configure seu nome e e-mail **globalmente** e liste a configuração para conferir. Em qual arquivo ficam esses dados?

> [!success]- Gabarito
> ```bash
> git config --global user.name "Seu Nome"
> git config --global user.email "voce@exemplo.com"
> git config --global --list
> ```
> Ficam em `~/.gitconfig` (ou `C:\Users\<usuario>\.gitconfig` no Windows). Veja [[Configurar identidade]].

### Exercício 1.6 — Aliases

Crie os aliases `st` (status resumido) e `lg` (log em grafo compacto com todas as branches) e teste-os.

> [!success]- Gabarito
> ```bash
> git config --global alias.st "status -sb"
> git config --global alias.lg "log --oneline --graph --decorate --all"
> git st
> git lg
> ```
> Veja [[Aliases do Git]].

### Exercício 1.7 — Qual valor vale?

Você definiu `user.email` globalmente como `ana@pessoal.com` e, dentro de um repositório, como `ana@empresa.com` (sem `--global`). Qual e-mail será usado nesse repositório? Como descobrir **de onde** vem o valor?

> [!success]- Gabarito
> Vale o **local**: `ana@empresa.com` (o nível mais específico vence: worktree > local > global > system).
>
> ```bash
> git config --show-origin --get user.email
> ```
> Mostra o arquivo de origem (`.git/config`). Veja [[Níveis de configuração]].

### Exercício 1.8 — Branch inicial

Configure o Git para que novos repositórios nasçam com a branch `main` e comprove criando um repositório de teste.

> [!success]- Gabarito
> ```bash
> git config --global init.defaultBranch main
> git init teste && cd teste
> git branch --show-current
> ```
> Saída esperada: `main`. Veja [[Branch padrão e opções iniciais]].

## Parte C: Fluxo básico

### Exercício 1.9 — Primeiro commit

Crie um repositório `lab-basico`, adicione um `README.md` com uma linha e faça o primeiro commit com a mensagem "Adiciona README". Mostre o histórico.

> [!success]- Gabarito
> ```bash
> mkdir lab-basico && cd lab-basico
> git init -b main
> echo "# Lab básico" > README.md
> git add README.md
> git commit -m "Adiciona README"
> git log --oneline
> ```
> Veja [[Ciclo básico de trabalho]].

### Exercício 1.10 — Lendo `git status -s`

Interprete cada linha:
```text
 M app.py
M  README.md
MM docs.md
?? notas.txt
A  novo.py
D  velho.py
```

> [!tip]- Dica
> A 1ª coluna é o **staging**; a 2ª é o **diretório de trabalho**.

> [!success]- Gabarito
> | Linha | Significado |
> |---|---|
> | ` M app.py` | Modificado, **não** preparado |
> | `M  README.md` | Modificado e **preparado** |
> | `MM docs.md` | Preparado, e **modificado de novo** depois |
> | `?? notas.txt` | Não rastreado |
> | `A  novo.py` | Novo arquivo **preparado** |
> | `D  velho.py` | Remoção **preparada** |
>
> Veja [[git status]].

### Exercício 1.11 — `diff` vs `diff --staged`

Quando `git diff` não mostra nada, mas `git diff --staged` mostra mudanças, o que aconteceu? E quando um arquivo **novo** não aparece em nenhum dos dois?

> [!success]- Gabarito
> - As mudanças já foram preparadas com `git add`: estão no **staging**, por isso só `--staged` as mostra.
> - Arquivos **não rastreados** não aparecem no `git diff`; só depois de `git add` (aí aparecem em `--staged`).
>
> Veja [[git diff]].

### Exercício 1.12 — `.gitignore` com exceção

Escreva um `.gitignore` que ignore todos os arquivos `*.log` e **todo o conteúdo** da pasta `build/`, **exceto** `build/.gitkeep`.

> [!tip]- Dica
> Se você ignorar a **pasta** (`build/`), não consegue re-incluir arquivos dentro dela.

> [!success]- Gabarito
> ```gitignore
> *.log
> build/*
> !build/.gitkeep
> ```
> Com `build/*` ignora-se o **conteúdo**; assim `!build/.gitkeep` consegue reincluir o arquivo. Teste com `git check-ignore -v build/x.txt`. Veja [[Arquivo gitignore]].

### Exercício 1.13 — Desfazer um `add`

Você preparou `senha.txt` por engano (`git add senha.txt`). Como tirá-lo do staging **sem apagar o arquivo**?

> [!success]- Gabarito
> ```bash
> git restore --staged senha.txt
> ```
> O arquivo continua no disco, agora como não rastreado/modificado. Adicione-o ao `.gitignore` se não deve ser versionado. Veja [[git restore]].

### Exercício 1.14 — Procurando no histórico

Mostre: (a) o histórico em uma linha por commit; (b) os 3 últimos commits com os arquivos alterados; (c) só os commits de "Ana".

> [!success]- Gabarito
> ```bash
> git log --oneline
> git log -3 --stat
> git log --author="Ana" --oneline
> ```
> Veja [[git log]].

### Exercício 1.15 — `rm` vs `rm --cached`

Qual a diferença entre `git rm config.local` e `git rm --cached config.local`? Quando usar cada um?

> [!success]- Gabarito
> - `git rm config.local`: remove do **projeto e do disco** (e prepara a remoção).
> - `git rm --cached config.local`: **para de rastrear**, mas **mantém o arquivo no disco** — ideal para arquivos que deveriam estar no `.gitignore`.
>
> Veja [[git rm e git mv]].

### Exercício 1.16 — Dentro da pasta `.git`

O que mostram `cat .git/HEAD` e `cat .git/refs/heads/main`? Qual comando revela o **tipo** de um objeto?

> [!success]- Gabarito
> - `.git/HEAD` → `ref: refs/heads/main` (HEAD aponta para a branch).
> - `.git/refs/heads/main` → o **hash** do último commit da branch.
> - Tipo do objeto: `git cat-file -t <hash>` (`commit`, `tree`, `blob` ou `tag`).
>
> Veja [[Anatomia da pasta .git]].

## Parte D: Branches e merge

### Exercício 1.17 — Merge fast-forward

Crie a branch `feature/ola`, faça um commit nela e integre na `main`. Qual palavra aparece na saída do merge? Há commit de merge?

> [!success]- Gabarito
> ```bash
> git switch -c feature/ola
> echo "ola" > ola.txt && git add . && git commit -m "Adiciona ola.txt"
> git switch main
> git merge feature/ola
> ```
> A saída traz **`Fast-forward`**: como a `main` não avançou, o Git só move o ponteiro. **Não** há commit de merge. Veja [[Fast-forward vs merge commit]].

### Exercício 1.18 — Prever o tipo de merge

Nos casos abaixo diga se o merge será **fast-forward** ou criará **commit de merge**: (a) `main` não mudou desde que `feature` foi criada; (b) `main` e `feature` têm commits novos; (c) você usou `git merge --no-ff` em um caso (a).

> [!success]- Gabarito
> (a) **Fast-forward**. (b) **Commit de merge** (três vias). (c) **Commit de merge**, pois `--no-ff` o força. Veja [[git merge]].

### Exercício 1.19 — Lendo marcadores de conflito

Dado o arquivo:
```text
Título
<<<<<<< HEAD
Olá, mundo!
=======
Oi, pessoal!
>>>>>>> feature/saudacao
Rodapé
```
(a) Qual versão pertence à branch atual? (b) Escreva o resultado se você quiser **manter as duas saudações**. (c) Quais comandos concluem a resolução?

> [!success]- Gabarito
> (a) A de **cima** (`Olá, mundo!`) é da branch atual (`HEAD`); a de baixo, da `feature/saudacao`.
>
> (b)
> ```text
> Título
> Olá, mundo! Oi, pessoal!
> Rodapé
> ```
> (c)
> ```bash
> git add arquivo.txt
> git commit          # ou: git merge --continue
> ```
> Veja [[Resolvendo conflitos de merge]].

### Exercício 1.20 — Commits em HEAD destacado

Você fez `git switch --detach 3f2a9c1`, criou um commit e vai voltar para a `main`. Como **não perder** esse commit?

> [!success]- Gabarito
> Antes de sair: `git switch -c minha-branch` (cria uma branch no commit atual).
>
> Depois de sair (o Git avisa o hash): `git branch minha-branch <hash>`; se perdeu o hash, `git reflog`. Veja [[HEAD e detached HEAD]].

## Parte E: Remotos

### Exercício 1.21 — Clonar e publicar

Liste os comandos para (a) clonar um repositório; (b) ver os remotos; (c) enviar a branch `main` pela primeira vez vinculando o upstream.

> [!success]- Gabarito
> ```bash
> git clone git@github.com:usuario/repo.git
> git remote -v
> git push -u origin main
> ```
> Veja [[git clone]], [[git remote]] e [[git push]].

### Exercício 1.22 — `fetch` ou `pull`?

Você quer **ver o que chegou** no remoto antes de alterar seus arquivos. Qual comando usar e como listar os commits novos?

> [!success]- Gabarito
> ```bash
> git fetch
> git log main..origin/main --oneline
> git diff main origin/main --stat
> ```
> Depois integre: `git merge origin/main` (ou `git pull`). `fetch` **não** altera sua branch. Veja [[git fetch]].

### Exercício 1.23 — Push rejeitado

Seu `git push` falhou com `! [rejected] main -> main (fetch first)`. Por que ocorreu e qual a solução **segura**?

> [!success]- Gabarito
> O remoto tem commits que você não tem (alguém enviou antes). Solução:
> ```bash
> git pull --rebase     # ou git pull
> # resolva conflitos, se houver
> git push
> ```
> **Não** use `--force` em branch compartilhada. Veja [[Erros de push]].

## ☑️ Autoavaliação
- [ ] Explico a diferença entre Git e GitHub
- [ ] Leio a saída de `git status -s`
- [ ] Sei a diferença entre `add` e `commit`
- [ ] Resolvo um conflito simples
- [ ] Faço `push` e `pull` sem medo

> [!tip] Próximo passo
> Continue no [[Exercícios - Intermediário - Git e GitHub]]. Para revisar, consulte [[Cheat Sheet - Comandos essenciais]].

---
⬅️ Voltar ao MOC: [[MOC 18 - Exercícios]]
