---
titulo: "Projeto 09: Contribuir via fork em projeto open source"
aliases:
  - "Contribuição open source"
tags:
  - "gitgithub"
  - "projetos"
  - "open-source"
  - "pull-request"
tipo: "projeto"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Forks]]"
  - "[[Forking workflow]]"
  - "[[Trabalhando com múltiplos remotos]]"
  - "[[Criando um Pull Request]]"
---
# Projeto 09: Contribuir via fork em projeto open source

> [!abstract] Resumo
> **Nível:** 🟡 intermediário · **Tempo:** 60–90 min · **Você vai praticar:** *fork*, `upstream`, branch, PR para repositório de terceiros, sincronização e resposta a revisões.

## 🎯 Objetivo
Fazer sua primeira contribuição a um projeto que **não é seu**, seguindo o fluxo de [[Forking workflow]].

## ✅ Pré-requisitos
- [[Projeto 03 - Feature branch com Pull Request]] concluído
- SSH ou token configurado ([[Autenticação - HTTPS vs SSH]])
- Leitura de [[Forks]] e [[Trabalhando com múltiplos remotos]]

## 🪜 Passo a passo

### Parte A: treino seguro
O GitHub mantém um repositório para praticar forks: **`octocat/Spoon-Knife`**. Ele existe para esse fim; seus PRs de treino **não** serão mesclados, mas servem para ensaiar o fluxo.

#### 1. Faça o fork e clone
```bash
$ gh repo fork octocat/Spoon-Knife --clone
✓ Created fork SEU-USUARIO/Spoon-Knife
✓ Cloned fork
$ cd Spoon-Knife
$ git remote -v
origin	https://github.com/SEU-USUARIO/Spoon-Knife.git (fetch)
origin	https://github.com/SEU-USUARIO/Spoon-Knife.git (push)
upstream	https://github.com/octocat/Spoon-Knife.git (fetch)
upstream	https://github.com/octocat/Spoon-Knife.git (push)
```
- `origin` = **seu** fork · `upstream` = projeto **original**.

#### 2. Crie uma branch (nunca trabalhe na `main` do fork)
```bash
$ git fetch upstream
$ git switch -c docs/adiciona-meu-nome upstream/main
Switched to a new branch 'docs/adiciona-meu-nome'
branch 'docs/adiciona-meu-nome' set up to track 'upstream/main'.
```

#### 3. Faça uma mudança pequena
```bash
$ echo "Treino de contribuição por Ana Souza" >> README.md
$ git commit -am "docs: adiciona linha de treino"
[docs/adiciona-meu-nome 1a2b3c4] docs: adiciona linha de treino
 1 file changed, 1 insertion(+)
```

#### 4. Envie para o **seu fork** e abra o PR
```bash
$ git push -u origin docs/adiciona-meu-nome
$ gh pr create --repo octocat/Spoon-Knife --title "docs: linha de treino" --body "PR de treino do fluxo de fork." --base main
```
No PR, confira que a **base** é `octocat/Spoon-Knife:main` e o **compare** é `SEU-USUARIO:docs/adiciona-meu-nome`, e que **Allow edits by maintainers** está marcado. (Você pode fechar o PR depois: é só treino.)

### Parte B: contribuição de verdade
#### 5. Escolha um projeto
Procure projetos de que você goste e issues rotuladas **`good first issue`** ou **`help wanted`**:
- Busca no GitHub: `label:"good first issue" language:python is:open is:issue`
- Sites como *good first issues* (agregadores) ou a aba **Contribute** em projetos que a oferecem.

Critérios: projeto **ativo** (commits recentes), com `CONTRIBUTING.md` e comunidade acolhedora, e uma issue **pequena e clara**.

#### 6. Leia as regras
```bash
$ ls
CODE_OF_CONDUCT.md  CONTRIBUTING.md  LICENSE  README.md
```
Leia o `CONTRIBUTING.md` (como rodar testes, padrão de commits, template de PR) e respeite o `CODE_OF_CONDUCT.md` ([[Arquivos de saúde da comunidade]]).

#### 7. Avise na issue
Comente algo como: *"Olá! Posso trabalhar nisto? Pretendo corrigir X em Y."* e aguarde a resposta dos mantenedores antes de investir muitas horas.

#### 8. Fork, clone, `upstream` e branch
```bash
$ gh repo fork org/projeto --clone && cd projeto
$ git fetch upstream
$ git switch -c fix/123-corrige-erro-no-parser upstream/main
```
(O número `123` é o da issue.)

#### 9. Implemente seguindo o padrão do projeto
- Rode os **testes** e o *linter* (conforme o `CONTRIBUTING.md`).
- Commits pequenos e claros; siga a convenção do projeto ([[Mensagens de commit]], [[Conventional Commits]]).
```bash
$ git add -p
$ git commit -m "fix(parser): trata arquivo vazio (#123)"
$ git push -u origin fix/123-corrige-erro-no-parser
```

#### 10. Abra o PR
```bash
$ gh pr create --repo org/projeto --fill
```
Na descrição: **o que** mudou, **por quê**, **como testar** e `Fixes #123`. Use o template de PR, se houver ([[Boas práticas para Pull Requests]]).

#### 11. Responda à revisão
Mantenedores podem pedir ajustes. Responda com cordialidade e envie **novos commits** na mesma branch:
```bash
$ git commit -am "fix(parser): ajusta mensagem de erro conforme revisão"
$ git push
```
Se pedirem **squash** ou **rebase**, faça com cuidado ([[Squash e fixup]]):
```bash
$ git fetch upstream
$ git rebase upstream/main
$ git push --force-with-lease
```

#### 12. Mantenha o fork sincronizado
```bash
$ git fetch upstream
$ git switch main
$ git merge --ff-only upstream/main
$ git push origin main
```
Ou pelo site: **Sync fork → Update branch**; ou `gh repo sync SEU-USUARIO/projeto`.

#### 13. Depois do merge
```bash
$ git switch main && git pull upstream main    # se main for do upstream: git merge --ff-only upstream/main
$ git branch -D fix/123-corrige-erro-no-parser
$ git push origin --delete fix/123-corrige-erro-no-parser
```
Comemore 🎉: seu nome agora está na lista de contribuidores.

## 🏁 Resultado esperado
- Um **fork** seu com `origin` e `upstream` configurados.
- Um PR aberto (ou mesclado) de uma branch do seu fork para o projeto original.
- Você sabe sincronizar o fork e responder a revisões.
- Compreendeu o fluxo completo do open source.

```mermaid
flowchart LR
    A[Escolher issue] --> B[Fork + clone]
    B --> C[upstream + branch]
    C --> D[Commits + testes]
    D --> E[PR para o original]
    E --> F[Revisão e ajustes]
    F --> G[Merge + sincronizar fork]
```

## 🚀 Desafio extra
1. Contribua com **documentação** (correção de typo ou exemplo): é a porta de entrada mais comum.
2. Escreva um **teste** que reproduz o bug antes de corrigi-lo.
3. Ajude com **triagem**: reproduza uma issue e comente os passos.
4. Revise o PR de outra pessoa (um comentário construtivo já ajuda).
5. Mantenha o projeto de treino sincronizado por um mês via `gh repo sync`.

## ❓ Se algo deu errado
- `Permission denied` ao enviar para o projeto original → você só tem permissão no **seu fork**; empurre para `origin`, não `upstream`.
- PR com commits de outras pessoas → a branch partiu de uma base antiga; `git rebase upstream/main`.
- Conflitos no PR → [[Atualizando e resolvendo conflitos em um PR]].

## ☑️ Checklist
- [ ] Fork criado e clonado com `origin` e `upstream`
- [ ] Trabalhei em branch própria, não na `main`
- [ ] PR descrevendo o que, por quê e como testar
- [ ] Respondi a feedback com novos commits
- [ ] Sincronizei o fork com o original

Próximo projeto: [[Projeto 10 - Automatizar releases com tags]]

---
⬅️ Voltar ao MOC: [[MOC 17 - Projetos Práticos]]
