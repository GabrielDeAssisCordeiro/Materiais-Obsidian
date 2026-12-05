---
titulo: "Exercícios — Nível 2 (Intermediário)"
aliases:
  - "Exercícios intermediário"
  - "Nível 2"
  - "Exercícios - Nível 2 (Intermediário)"
tags:
  - "gitgithub"
  - "exercicios"
tipo: "exercicio"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[MOC 18 - Exercícios]]"
  - "[[MOC 05 - Rebase e Histórico]]"
  - "[[MOC 06 - Desfazendo Mudanças]]"
  - "[[MOC 09 - Pull Requests e Code Review]]"
---
# Exercícios — Nível 2 (Intermediário)

> [!abstract] Como usar
> Pressupõe o [[Exercícios - Iniciante - Git e GitHub|Nível 1]]. Resolva em laboratório e só depois consulte o gabarito. Tempo sugerido: 2 a 3 horas.

## Parte A: Rebase e histórico

### Exercício 2.1 — Merge ou rebase?

Escolha **merge** ou **rebase** e justifique: (a) atualizar sua feature (só sua, não publicada) com a `main`; (b) integrar uma branch compartilhada por 4 pessoas; (c) limpar commits "wip" antes de abrir o PR.

> [!success]- Gabarito
> (a) **Rebase** (ou merge, conforme a convenção da equipe): a branch é só sua e não publicada, então reescrever é seguro.
> (b) **Merge**: não se reescreve histórico compartilhado.
> (c) **Rebase interativo** (`git rebase -i`) com `squash`/`fixup`.
>
> Regra de ouro: **não reescreva commits que outras pessoas já baixaram**. Veja [[Merge vs rebase]].

### Exercício 2.2 — Prever o rebase interativo

O histórico (do mais antigo ao mais novo) é: `A inicio`, `B wip`, `C wip 2`, `D readme`, `E arruma typo`. A lista editada ficou:
```text
reword A inicio
fixup D readme
fixup E arruma typo
pick B wip
squash C wip 2
```
Quantos commits restam e o que cada um contém?

> [!success]- Gabarito
> Restam **2 commits**:
> 1. O commit **A** (com mensagem reescrita), já contendo as edições de **D** e **E** (fixups: mensagens descartadas).
> 2. O commit **B+C** (`wip` e `wip 2` juntos, mensagens combinadas para você editar).
>
> Os hashes de todos mudam. Veja [[Rebase interativo]].

### Exercício 2.3 — `--fixup` e `--autosquash`

Você percebeu que faltou uma linha em um commit com hash `5d4c3b2`, três commits atrás. Descreva a sequência para corrigi-lo **sem** editar a lista na mão.

> [!success]- Gabarito
> ```bash
> git add arquivo
> git commit --fixup 5d4c3b2
> git rebase -i --autosquash HEAD~4      # só salvar e fechar o editor
> ```
> Opcional: `git config --global rebase.autoSquash true`. Veja [[Squash e fixup]].

### Exercício 2.4 — Corrigir o último commit

Você esqueceu de incluir `config.py` no último commit (ainda não enviado) e quer **manter a mensagem**. Como?

> [!success]- Gabarito
> ```bash
> git add config.py
> git commit --amend --no-edit
> ```
> O hash do commit muda. Se já tivesse publicado, evite `amend` em branches compartilhadas. Veja [[git commit --amend]].

## Parte B: Desfazendo mudanças

### Exercício 2.5 — Modos do `reset`

Depois de `git reset <modo> HEAD~1`, o que acontece com o **commit**, o **staging** e o **diretório de trabalho** em cada modo (`--soft`, `--mixed`, `--hard`)?

> [!success]- Gabarito
> | Modo | Commit (branch) | Staging | Arquivos |
> |---|---|---|---|
> | `--soft` | volta 1 commit | **mantém** as mudanças preparadas | mantém |
> | `--mixed` (padrão) | volta 1 commit | **limpa** | mantém as edições |
> | `--hard` | volta 1 commit | limpa | **descarta** as edições ⚠️ |
>
> Veja [[git reset]].

### Exercício 2.6 — `revert` ou `reset`?

Um commit com bug já foi para a `main` e outras pessoas baixaram. Qual comando usar e por quê? E se o commit for um **merge**?

> [!success]- Gabarito
> Use **`git revert <hash>`**: cria um novo commit que desfaz o efeito, **sem reescrever** o histórico publicado.
>
> Para um merge: `git revert -m 1 <hash-do-merge>` (mantém a linha do primeiro pai, a `main`). Veja [[git revert]].

### Exercício 2.7 — Recuperar após `reset --hard`

Você executou `git reset --hard HEAD~3` por engano. Como recuperar os 3 commits?

> [!success]- Gabarito
> ```bash
> git reflog                         # ache o hash do estado anterior (HEAD@{1})
> git reset --hard HEAD@{1}          # ou: git reset --hard <hash>
> ```
> Edições **não commitadas** não voltam. Veja [[git reflog]] e [[Recuperar commits perdidos]].

### Exercício 2.8 — Arquivo apagado há dois commits

O arquivo `util.py` existia 2 commits atrás e hoje não existe mais. Traga-o de volta.

> [!success]- Gabarito
> ```bash
> git restore --source=HEAD~2 util.py
> git add util.py && git commit -m "Restaura util.py"
> ```
> Ou `git show HEAD~2:util.py > util.py`. Veja [[git restore]].

### Exercício 2.9 — Limpar arquivos não rastreados

Como remover arquivos e pastas **não rastreados** com segurança?

> [!success]- Gabarito
> ```bash
> git clean -nd        # simulação: mostra o que seria removido
> git clean -fd        # executa
> ```
> Sempre rode `-n` antes; arquivos untracked removidos **não voltam**. Veja [[git clean]].

## Parte C: Remotos, tags e forks

### Exercício 2.10 — Ahead e behind

Interprete:
```text
* main          7d1e4b2 [origin/main] Adiciona login
  feature/busca 9e8d7c6 [origin/feature/busca: ahead 2, behind 1] Implementa busca
  rascunho      4a5b6c7 Teste local
```

> [!success]- Gabarito
> - `main`: em dia com o remoto.
> - `feature/busca`: tem **2 commits locais** não enviados e o remoto tem **1** que você não tem (divergiu).
> - `rascunho`: **sem upstream** (nunca enviada ou não vinculada).
>
> Veja [[Branches de rastreamento e upstream]].

### Exercício 2.11 — Tags

Crie a tag anotada `v0.9.0` em um commit antigo (`3f2a9c1`), envie-a ao GitHub e depois apague-a localmente e no remoto.

> [!success]- Gabarito
> ```bash
> git tag -a v0.9.0 3f2a9c1 -m "Versão beta"
> git push origin v0.9.0
> git tag -d v0.9.0
> git push origin --delete v0.9.0
> ```
> Veja [[git tag]].

### Exercício 2.12 — Evitar o aviso de branches divergentes

O `git pull` mostra "You have divergent branches...". Como definir um padrão para sempre?

> [!success]- Gabarito
> ```bash
> git config --global pull.rebase false    # merge
> # ou
> git config --global pull.rebase true     # rebase
> # ou
> git config --global pull.ff only         # só fast-forward
> ```
> Veja [[git pull]].

### Exercício 2.13 — Sincronizar um fork

Você tem um fork. Descreva os comandos para trazer as novidades do projeto original para a `main` do seu fork.

> [!success]- Gabarito
> ```bash
> git remote add upstream https://github.com/original/projeto.git   # uma vez
> git fetch upstream
> git switch main
> git merge --ff-only upstream/main
> git push origin main
> ```
> Ou o botão **Sync fork** / `gh repo sync`. Veja [[Forks]].

## Parte D: Pull Requests e fluxos

### Exercício 2.14 — Ordene o ciclo do PR

Coloque na ordem correta: (a) revisão e ajustes; (b) `git push -u origin feature/x`; (c) criar a branch a partir da `main` atualizada; (d) abrir o PR; (e) merge; (f) apagar a branch; (g) commits na branch.

> [!success]- Gabarito
> **c → g → b → d → a → e → f.**
>
> Criar a branch (c), commitar (g), enviar (b), abrir o PR (d), revisar/ajustar (a), mesclar (e) e apagar a branch (f). Veja [[Pull Requests - conceito e fluxo]].

### Exercício 2.15 — Descrição de PR com fechamento de issue

Escreva uma descrição curta de PR que **feche a issue #12** automaticamente. Em que condição a issue fecha?

> [!success]- Gabarito
> ```markdown
> ## O que muda
> Corrige a busca por nomes com acento.
>
> ## Como testar
> `pytest tests/test_busca.py`
>
> Closes #12
> ```
> A issue fecha quando o PR for **mesclado na branch padrão**. Veja [[Criando um Pull Request]].

### Exercício 2.16 — Proteção da `main`

Liste cinco regras mínimas para proteger a `main` de um time de 5 pessoas.

> [!success]- Gabarito
> 1. Exigir **Pull Request** antes do merge.
> 2. Exigir **1+ aprovação**.
> 3. Exigir **status checks** (CI) verdes.
> 4. **Bloquear force push** (e deleção).
> 5. Exigir **resolução de conversas** (opcional: aprovações de **Code Owners**, branch atualizada).
>
> Veja [[Proteção de branch e rulesets]].

### Exercício 2.17 — CODEOWNERS

Escreva um `CODEOWNERS` em que: tudo é de `@ana`; a pasta `/docs/` é de `@maria`; `/src/api/` é do time `@org/backend`; arquivos `*.sql` são do time `@org/dados`. Por que a **ordem** das linhas importa?

> [!success]- Gabarito
> ```text
> *               @ana
> /docs/          @maria
> /src/api/       @org/backend
> *.sql           @org/dados
> ```
> **A última regra que casar vence**; por isso o padrão geral (`*`) vem primeiro e as exceções depois. Veja [[CODEOWNERS]].

### Exercício 2.18 — Estratégia de merge

Escolha entre *merge commit*, *squash* e *rebase and merge*: (a) PR com muitos commits "wip" e ajustes; (b) PR de 3 commits bem escritos e independentes; (c) branch de release que deve registrar a integração.

> [!success]- Gabarito
> (a) **Squash and merge** (1 commit limpo).
> (b) **Rebase and merge** (mantém os 3 commits, histórico linear) ou merge commit.
> (c) **Merge commit** (`--no-ff`) — documenta que a release entrou.
>
> Veja [[Estratégias de merge em Pull Requests]].

### Exercício 2.19 — Que fluxo escolher?

Indique o fluxo (GitHub Flow, Git Flow ou trunk-based) mais adequado: (a) web app com deploy diário e equipe de 4; (b) biblioteca com versões 1.x e 2.x em suporte; (c) grande equipe com CI forte, feature flags e deploy contínuo.

> [!success]- Gabarito
> (a) **GitHub Flow**. (b) **Git Flow** / release branches. (c) **Trunk-based development**. Veja [[Escolhendo fluxo e estratégia de merge]].

## Parte E: Issues, Projects e Pages

### Exercício 2.20 — Boa issue de bug

Reescreva "o login não funciona" como um relato útil de bug (inclua ao menos 4 elementos).

> [!success]- Gabarito
> ```markdown
> ## O que acontece
> Ao entrar com senha contendo acento, a tela exibe "Erro 500".
>
> ## Passos para reproduzir
> 1. Abrir /login
> 2. Usar usuário "ana" e senha "sênha123"
> 3. Clicar em Entrar
>
> ## Resultado esperado
> Login realizado.
>
> ## Ambiente
> Versão 1.2.0, Firefox 130, Windows 11.
> ```
> Elementos: título específico, passos, esperado vs observado, ambiente, evidências. Veja [[Issues]].

### Exercício 2.21 — Milestone ou Project?

Diferencie **milestone** e **GitHub Project** e dê um exemplo de uso de cada.

> [!success]- Gabarito
> - **Milestone**: agrupa issues/PRs de **um repositório** em torno de uma **meta/versão** com progresso (%) — ex.: "v1.2.0".
> - **Project**: quadro/tabela de **fluxo de trabalho**, pode reunir vários repositórios e tem campos personalizados — ex.: quadro Kanban "Todo / In progress / Done".
>
> Podem ser usados juntos. Veja [[Milestones]] e [[GitHub Projects]].

### Exercício 2.22 — Endereços do GitHub Pages

Para o usuário `ana`: (a) qual é a URL do site do repositório `meu-site`? (b) qual repositório gera `https://ana.github.io/`? (c) por que o CSS não carrega em `/meu-site/` quando o HTML usa `href="/estilo.css"`?

> [!success]- Gabarito
> (a) `https://ana.github.io/meu-site/`.
> (b) O repositório chamado **`ana.github.io`**.
> (c) `/estilo.css` aponta para a **raiz do domínio** (`ana.github.io/estilo.css`), não para `/meu-site/`. Use caminho **relativo** (`estilo.css`). Veja [[GitHub Pages]].

## Parte F: Boas práticas e situações do dia a dia

### Exercício 2.23 — Mensagens e versão

Reescreva em Conventional Commits: (a) "arrumei o bug da busca"; (b) "nova tela de perfil"; (c) "removi o endpoint antigo /v1" (quebra a API). Depois, com a versão atual **1.4.2**, qual será a próxima versão se os três entrarem no próximo release?

> [!success]- Gabarito
> (a) `fix(busca): corrige erro ao buscar nomes com acento`
> (b) `feat(perfil): adiciona tela de perfil`
> (c) `feat(api)!: remove o endpoint /v1` + rodapé `BREAKING CHANGE: use /v2`
>
> Há uma mudança incompatível ⇒ **MAJOR**: `1.4.2` → **`2.0.0`**. Veja [[Conventional Commits]] e [[Versionamento semântico e changelog]].

### Exercício 2.24 — Próxima versão (SemVer)

Versão atual `2.3.1`. Qual será a próxima em cada caso? (a) só correções de bugs; (b) nova funcionalidade compatível; (c) mudança que quebra a API.

> [!success]- Gabarito
> (a) `2.3.2` (PATCH). (b) `2.4.0` (MINOR, zera o PATCH). (c) `3.0.0` (MAJOR, zera MINOR e PATCH).

### Exercício 2.25 — `ours` e `theirs` no rebase

Durante um `git rebase main` com conflito, o que significam *ours* e *theirs*? Que comandos usar para ficar com a versão **do seu commit**?

> [!success]- Gabarito
> No rebase estão **invertidos**: **ours** = a base (a `main` sobre a qual você reaplica); **theirs** = **o seu commit** sendo reaplicado.
>
> Para ficar com o seu commit:
> ```bash
> git restore --theirs arquivo
> git add arquivo
> git rebase --continue
> ```
> Veja [[Erros de rebase]].

### Exercício 2.26 — Trocar de tarefa com a pasta suja

Você está editando `app.py` em `feature/a` e precisa corrigir um bug urgente na `main`. Descreva **duas** formas de fazer isso sem perder as edições.

> [!success]- Gabarito
> **1. `stash`:**
> ```bash
> git stash push -m "wip feature a"
> git switch main
> # corrige, commita...
> git switch feature/a
> git stash pop
> ```
> **2. `worktree`** (sem mexer na pasta atual):
> ```bash
> git worktree add ../hotfix -b hotfix/bug main
> ```
> Veja [[git stash]] e [[git worktree]].

## ☑️ Autoavaliação
- [ ] Escolho entre merge e rebase com critério
- [ ] Faço rebase interativo com `reword`, `fixup`, `squash`
- [ ] Desfaço erros com `restore`, `reset`, `revert` e `reflog`
- [ ] Abro e reviso PRs com boas práticas
- [ ] Escolho o fluxo e a estratégia de merge adequados

> [!tip] Próximo passo
> Siga para o [[Exercícios - Avançado - Git e GitHub]]. Pratique os [[MOC 17 - Projetos Práticos|projetos]] 03 a 05.

---
⬅️ Voltar ao MOC: [[MOC 18 - Exercícios]]
