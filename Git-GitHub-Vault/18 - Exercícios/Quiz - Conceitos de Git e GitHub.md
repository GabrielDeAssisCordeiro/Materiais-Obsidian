---
titulo: "Quiz — Conceitos de Git e GitHub"
aliases:
  - "Quiz"
  - "Teste de conceitos"
tags:
  - "gitgithub"
  - "exercicios"
tipo: "exercicio"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[MOC 18 - Exercícios]]"
  - "[[Glossário]]"
  - "[[Trilha de aprendizado - Git e GitHub]]"
---
# Quiz — Conceitos de Git e GitHub

> [!abstract] Como usar
> 30 questões de múltipla escolha cobrindo todas as pastas do vault. Responda em uma folha e **depois** abra cada resposta. Anote seu placar.

| Acertos | Nível |
|---|---|
| 27–30 | 🏆 Excelente |
| 22–26 | 🟢 Muito bom |
| 16–21 | 🟡 Bom; revise os temas errados |
| < 16 | 🔴 Releia as trilhas em [[Trilha de aprendizado - Git e GitHub]] |

### Questão 1

O que o comando `git add` faz?

- a) Move alterações do diretório de trabalho para a área de preparação (staging)
- b) Envia commits ao GitHub
- c) Cria uma nova branch
- d) Grava um commit no histórico

> [!success]- Resposta
> **a)** Move alterações do diretório de trabalho para a área de preparação (staging)
>
> Ele prepara o conteúdo para o **próximo** commit. Veja [[git add]].

### Questão 2

O que é o HEAD?

- a) Uma tag de versão
- b) O ponteiro que indica onde você está no histórico
- c) O primeiro commit do repositório
- d) A branch remota padrão

> [!success]- Resposta
> **b)** O ponteiro que indica onde você está no histórico
>
> Normalmente aponta para a branch atual. Veja [[HEAD e detached HEAD]].

### Questão 3

Qual comando **moderno** troca de branch?

- a) git checkout -b
- b) git switch
- c) git restore
- d) git branch -m

> [!success]- Resposta
> **b)** git switch
>
> `git switch` (e `switch -c` para criar). Veja [[git switch]].

### Questão 4

Qual a diferença principal entre `git fetch` e `git pull`?

- a) `fetch` altera a sua branch; `pull` não
- b) `fetch` só baixa; `pull` baixa e integra na branch atual
- c) Não há diferença
- d) `pull` só funciona com SSH

> [!success]- Resposta
> **b)** `fetch` só baixa; `pull` baixa e integra na branch atual
>
> `pull` = `fetch` + merge/rebase. Veja [[git fetch]] e [[git pull]].

### Questão 5

Quando um merge é *fast-forward*?

- a) Quando há conflitos
- b) Sempre que se usa `--no-ff`
- c) Quando a branch de destino não avançou e o Git só move o ponteiro
- d) Quando se usa `squash`

> [!success]- Resposta
> **c)** Quando a branch de destino não avançou e o Git só move o ponteiro
>
> Não há commit de merge. Veja [[Fast-forward vs merge commit]].

### Questão 6

Qual comando desfaz um commit **já publicado** sem reescrever o histórico?

- a) git revert
- b) git clean
- c) git reset --hard
- d) git commit --amend

> [!success]- Resposta
> **a)** git revert
>
> `revert` cria um commit que desfaz o efeito. Veja [[git revert]].

### Questão 7

O que faz `git reset --hard HEAD~1`?

- a) Move a branch um commit para trás e descarta staging e edições
- b) Apaga o remoto
- c) Cria uma tag
- d) Só desfaz o commit mantendo tudo preparado

> [!success]- Resposta
> **a)** Move a branch um commit para trás e descarta staging e edições
>
> É destrutivo para edições não commitadas. Veja [[git reset]].

### Questão 8

Qual é a "regra de ouro" do rebase?

- a) Não reescrever commits que outras pessoas já baixaram
- b) Sempre usar `--force`
- c) Nunca usar `-i`
- d) Só fazer rebase na `main`

> [!success]- Resposta
> **a)** Não reescrever commits que outras pessoas já baixaram
>
> Rebase substitui commits. Veja [[Merge vs rebase]].

### Questão 9

O que `git push --force-with-lease` garante?

- a) Cria um backup no GitHub
- b) Ignora hooks
- c) Sobrescreve o remoto sempre
- d) Só sobrescreve se o remoto estiver como você viu da última vez

> [!success]- Resposta
> **d)** Só sobrescreve se o remoto estiver como você viu da última vez
>
> É mais seguro que `--force`. Veja [[Reescrita segura do histórico]].

### Questão 10

Que comando mostra por onde HEAD passou e ajuda a recuperar commits "perdidos"?

- a) git bisect
- b) git log --all
- c) git blame
- d) git reflog

> [!success]- Resposta
> **d)** git reflog
>
> Veja [[git reflog]].

### Questão 11

O `.gitignore` afeta arquivos que **já estão rastreados**?

- a) Só em branches protegidas
- b) Sim, apaga-os
- c) Sim, deixa de rastreá-los automaticamente
- d) Não; é preciso `git rm --cached`

> [!success]- Resposta
> **d)** Não; é preciso `git rm --cached`
>
> Veja [[Arquivo gitignore]].

### Questão 12

O que é um *fork*?

- a) Uma cópia de um repositório na sua conta do GitHub
- b) Um commit assinado
- c) Uma branch local
- d) Um tipo de merge

> [!success]- Resposta
> **a)** Uma cópia de um repositório na sua conta do GitHub
>
> Usado para contribuir com projetos de terceiros. Veja [[Forks]].

### Questão 13

O que acontece ao mesclar um PR cuja descrição contém `Closes #12` na branch padrão?

- a) A branch é protegida
- b) Nada
- c) A issue #12 é fechada automaticamente
- d) O PR é revertido

> [!success]- Resposta
> **c)** A issue #12 é fechada automaticamente
>
> Veja [[Criando um Pull Request]].

### Questão 14

Para que serve o arquivo `CODEOWNERS`?

- a) Listar dependências
- b) Definir donos/revisores de partes do código
- c) Configurar o Pages
- d) Definir licença

> [!success]- Resposta
> **b)** Definir donos/revisores de partes do código
>
> Veja [[CODEOWNERS]].

### Questão 15

"Squash and merge" resulta em...

- a) Nenhuma mudança
- b) Todos os commits preservados em linha reta
- c) Um único commit na branch de destino
- d) Um commit de merge com dois pais

> [!success]- Resposta
> **c)** Um único commit na branch de destino
>
> Veja [[Estratégias de merge em Pull Requests]].

### Questão 16

Onde ficam os arquivos de workflow do GitHub Actions?

- a) .github/actions/
- b) .github/workflows/
- c) .git/workflows/
- d) workflows/

> [!success]- Resposta
> **b)** .github/workflows/
>
> Veja [[Anatomia de um workflow]].

### Questão 17

Qual gatilho permite executar um workflow manualmente?

- a) push
- b) schedule
- c) workflow_dispatch
- d) release

> [!success]- Resposta
> **c)** workflow_dispatch
>
> Veja [[Gatilhos - on]].

### Questão 18

Em qual fuso horário o `cron` do Actions é interpretado?

- a) Horário local do usuário
- b) UTC
- c) Horário de Brasília
- d) Fuso do repositório

> [!success]- Resposta
> **b)** UTC
>
> Veja [[Gatilhos - on]].

### Questão 19

O que é o `GITHUB_TOKEN`?

- a) Uma chave SSH
- b) Uma senha da organização
- c) Um token temporário criado automaticamente a cada execução do workflow
- d) Um token pessoal permanente

> [!success]- Resposta
> **c)** Um token temporário criado automaticamente a cada execução do workflow
>
> Veja [[Secrets, variáveis e permissões]].

### Questão 20

Por padrão, como rodam os jobs de um workflow?

- a) Somente um por vez por repositório
- b) Em paralelo
- c) Apenas em runners próprios
- d) Em sequência

> [!success]- Resposta
> **b)** Em paralelo
>
> Use `needs` para criar dependências. Veja [[Jobs, steps e runners]].

### Questão 21

Por que `pull_request_target` exige cuidado?

- a) Só funciona na main
- b) Não funciona com forks
- c) É mais lento
- d) Roda com permissões/secrets do repositório base e pode executar código não confiável

> [!success]- Resposta
> **d)** Roda com permissões/secrets do repositório base e pode executar código não confiável
>
> Veja [[Segurança de workflows do Actions]].

### Questão 22

Qual chave do par SSH **nunca** deve ser compartilhada?

- a) A pública
- b) Nenhuma
- c) As duas podem
- d) A privada

> [!success]- Resposta
> **d)** A privada
>
> Veja [[Chaves SSH]].

### Questão 23

Qual 2FA é mais resistente a *phishing*?

- a) SMS
- b) E-mail
- c) Chave de segurança FIDO2 / passkey
- d) Perguntas secretas

> [!success]- Resposta
> **c)** Chave de segurança FIDO2 / passkey
>
> Veja [[Autenticação em dois fatores - 2FA]].

### Questão 24

Um token foi commitado e enviado. Qual é o **primeiro** passo?

- a) Avisar no README
- b) Reescrever o histórico
- c) Revogar/rotacionar o token
- d) Apagar o arquivo no próximo commit

> [!success]- Resposta
> **c)** Revogar/rotacionar o token
>
> Veja [[Vazamento de segredos e credenciais]].

### Questão 25

Em SemVer, uma nova funcionalidade compatível incrementa...

- a) Nenhum
- b) PATCH
- c) MAJOR
- d) MINOR

> [!success]- Resposta
> **d)** MINOR
>
> Veja [[Versionamento semântico e changelog]].

### Questão 26

Como sinalizar uma *breaking change* em Conventional Commits?

- a) Apagar o commit
- b) Escrever em maiúsculas
- c) Usar `!` após o tipo/escopo e/ou `BREAKING CHANGE:` no rodapé
- d) Usar `fix:`

> [!success]- Resposta
> **c)** Usar `!` após o tipo/escopo e/ou `BREAKING CHANGE:` no rodapé
>
> Veja [[Conventional Commits]].

### Questão 27

O `git bisect` usa qual técnica para achar o commit que introduziu um bug?

- a) Busca binária
- b) Aleatória
- c) Hash
- d) Busca linear

> [!success]- Resposta
> **a)** Busca binária
>
> Veja [[git bisect]].

### Questão 28

Para que serve o `git worktree`?

- a) Compactar o repositório
- b) Ter vários diretórios de trabalho ligados ao mesmo repositório
- c) Assinar commits
- d) Criar forks

> [!success]- Resposta
> **b)** Ter vários diretórios de trabalho ligados ao mesmo repositório
>
> Veja [[git worktree]].

### Questão 29

O que o Git LFS armazena dentro do repositório Git?

- a) Ponteiros de texto; o conteúdo fica em armazenamento separado
- b) O arquivo inteiro
- c) Nada
- d) Apenas metadados de data

> [!success]- Resposta
> **a)** Ponteiros de texto; o conteúdo fica em armazenamento separado
>
> Veja [[Git LFS]].

### Questão 30

Qual o limite de tamanho de arquivo aceito em um `push` comum no GitHub?

- a) 100 MB (acima disso é bloqueado)
- b) Sem limite
- c) 50 MB bloqueia
- d) 10 MB

> [!success]- Resposta
> **a)** 100 MB (acima disso é bloqueado)
>
> Acima disso, use [[Git LFS]]. Veja [[Erros de push]].

## Placar
- Acertos: ____ / 30
- Temas para revisar: ______________________

> [!tip] Revisão guiada
> Cada resposta aponta para a nota que explica o assunto. Releia-as e refaça as questões erradas depois de 3 dias.

Continue com o [[Simulado prático final]].

---
⬅️ Voltar ao MOC: [[MOC 18 - Exercícios]]
