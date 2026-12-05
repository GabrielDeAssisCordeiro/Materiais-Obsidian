---
titulo: "Projeto 11 (extra): Issues, labels e Project para planejar trabalho"
aliases:
  - "Projeto 11"
  - "Planejamento com issues"
tags:
  - "gitgithub"
  - "projetos"
  - "issues"
  - "git"
tipo: "projeto"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[MOC 11 - Issues e Projects]]"
  - "[[Issues]]"
  - "[[GitHub Projects]]"
  - "[[Templates de issue]]"
---
# Projeto 11 (extra): Issues, labels e Project para planejar trabalho

> [!abstract] Resumo
> **Nível:** 🟡 intermediário · **Tempo:** 60 min · **Você vai praticar:** templates de issue (YAML), labels, milestones, GitHub Project com automação e ciclo issue → PR → *Done*.

## 🎯 Objetivo
Organizar um mini-projeto fictício ("Plano de estudos de Git") como se fosse uma equipe real: backlog, prioridades, marco de entrega e quadro Kanban.

## ✅ Pré-requisitos
- [[Projeto 03 - Feature branch com Pull Request]] concluído
- Leitura de [[Issues]], [[Labels]], [[Milestones]] e [[GitHub Projects]]
- `gh` autenticado com escopo de projetos: `gh auth refresh -s project`

## 🪜 Passo a passo

### 1. Crie o repositório
```bash
$ gh repo create plano-estudos --public --clone --add-readme
$ cd plano-estudos
```

### 2. Crie labels úteis
```bash
$ gh label create "tipo: tarefa" --color 0E8A16 --description "Item de estudo ou prática"
$ gh label create "tipo: bug" --color D73A4A --description "Algo não funciona"
$ gh label create "prioridade: alta" --color B60205
$ gh label create "prioridade: média" --color FBCA04
$ gh label create "prioridade: baixa" --color C2E0C6
$ gh label create "status: bloqueada" --color 5319E7
$ gh label list
```

### 3. Crie templates de issue
```bash
$ mkdir -p .github/ISSUE_TEMPLATE
```
`.github/ISSUE_TEMPLATE/tarefa.yml`
```yaml
name: Tarefa de estudo
description: Um tópico para estudar ou praticar
title: "[Tarefa]: "
labels: ["tipo: tarefa"]
body:
  - type: textarea
    id: objetivo
    attributes:
      label: Objetivo
      description: O que você quer aprender ou entregar?
    validations:
      required: true
  - type: dropdown
    id: prioridade
    attributes:
      label: Prioridade sugerida
      options:
        - Alta
        - Média
        - Baixa
    validations:
      required: true
  - type: checkboxes
    id: criterios
    attributes:
      label: Critérios de pronto
      options:
        - label: Pratiquei em um repositório de teste
        - label: Anotei o que aprendi
```
`.github/ISSUE_TEMPLATE/config.yml`
```yaml
blank_issues_enabled: false
contact_links:
  - name: Dúvidas gerais
    url: https://github.com/SEU-USUARIO/plano-estudos/discussions
    about: Para perguntas abertas, use as Discussões.
```
Publique:
```bash
$ git add .github
$ git commit -m "chore: adiciona templates de issue"
$ git push
```
No site, **Issues → New issue** deve mostrar o formulário "Tarefa de estudo".

### 4. Crie um milestone
```bash
$ gh api repos/{owner}/{repo}/milestones -f title="Semana 1" -f due_on="2026-11-30T00:00:00Z" -q .title
Semana 1
```

### 5. Crie o backlog (5 issues)
```bash
$ gh issue create --title "[Tarefa]: Estudar init, add e commit" --label "tipo: tarefa,prioridade: alta" --milestone "Semana 1" --body "Projeto 01 do vault."
$ gh issue create --title "[Tarefa]: Resolver um conflito de merge" --label "tipo: tarefa,prioridade: alta" --milestone "Semana 1" --body "Projeto 02."
$ gh issue create --title "[Tarefa]: Abrir um Pull Request" --label "tipo: tarefa,prioridade: média" --milestone "Semana 1" --body "Projeto 03."
$ gh issue create --title "[Tarefa]: Configurar SSH" --label "tipo: tarefa,prioridade: baixa" --body "Projeto 06."
$ gh issue create --title "[Bug]: README sem instruções" --label "tipo: bug,prioridade: média" --body "Faltam passos de uso."
$ gh issue list
#5  [Bug]: README sem instruções
#4  [Tarefa]: Configurar SSH
...
```

### 6. Monte o Project
```bash
$ gh project create --owner @me --title "Plano de estudos"
$ gh project list --owner @me
```
No site: **Projects → Plano de estudos**:
1. Visão **Board** com colunas `Todo`, `In progress`, `Done` (campo **Status**).
2. Visão **Table** com as colunas: Título, Status, Labels, Milestone, Assignees.
3. Adicione os campos **Prioridade** (single select: Alta/Média/Baixa) e **Estimativa** (número).
4. Em **⋯ → Workflows**, deixe ativos: *Item added to project → Status = Todo*, *Item closed → Done*, *Pull request merged → Done*; ative **Auto-add to project** para o repositório `plano-estudos`.

Adicione as issues existentes:
```bash
$ gh project item-add 1 --owner @me --url https://github.com/SEU-USUARIO/plano-estudos/issues/1
```
(Ou use **Add item** no site e digite `#`.)

### 7. Feche uma issue com um PR
```bash
$ git switch -c docs/1-guia-basico
$ echo "## Guia básico" >> README.md
$ git commit -am "docs: adiciona seção do guia básico"
$ git push -u origin docs/1-guia-basico
$ gh pr create --title "docs: guia básico" --body "Closes #1"
$ gh pr merge --squash --delete-branch
```
Observe: a issue **#1** fecha sozinha e o card vai para **Done** (automação do Project).

### 8. Faça triagem
Filtros na aba **Issues**:
```text
is:open no:label
is:open label:"prioridade: alta"
is:open milestone:"Semana 1"
```
Mova as issues no quadro conforme o progresso.

### 9. (Opcional) Automatize com Actions
`.github/workflows/triagem.yml`
```yaml
name: Triagem automática
on:
  issues:
    types: [opened]
permissions:
  issues: write
jobs:
  triagem:
    runs-on: ubuntu-latest
    steps:
      - name: Marcar como pendente de triagem
        env:
          GH_TOKEN: ${{ github.token }}
          ISSUE_URL: ${{ github.event.issue.html_url }}
        run: |
          gh issue edit "$ISSUE_URL" --add-label "status: bloqueada" --remove-label "status: bloqueada" || true
```
> [!note] Exemplo didático
> O comando acima é só para ver o workflow reagir ao evento. Em uso real, troque por um rótulo de triagem (`status: triagem`) conforme [[Automações em Issues e Projects]].

## 🏁 Resultado esperado
- Repositório com **labels** próprias e **template de issue** funcionando.
- 5 issues, parte delas associadas ao **milestone** "Semana 1".
- Project com visões **Board** e **Table** e automações ativas.
- Issue #1 fechada via PR, com o card em **Done** automaticamente.

## 🚀 Desafio extra
1. Crie uma visão **Roadmap** com campo de datas.
2. Adicione `.github/pull_request_template.md` com checklist ([[Templates de Pull Request]]).
3. Configure `actions/labeler` para rotular PRs por arquivos alterados ([[Automações em Issues e Projects]]).
4. Ative **Discussions** e mova uma dúvida de issue para discussão ([[Triagem e Discussions]]).
5. Feche o milestone e gere uma release com as notas ([[Releases com tags e GitHub Releases]]).

## ❓ Se algo deu errado
- Template não aparece → está na **branch padrão**? YAML com **espaços** (não tabs)? ([[Templates de issue]])
- `gh project`: erro de escopo → `gh auth refresh -s project`
- Card não vai para *Done* → verifique os **Workflows** do Project

## ☑️ Checklist
- [ ] Labels e template de issue criados
- [ ] Milestone com issues associadas
- [ ] Project com Board e Table
- [ ] Issue fechada por PR (`Closes #N`)
- [ ] Triagem com filtros

Próximo projeto: [[Projeto 12 - Hooks e Conventional Commits automatizados]]

---
⬅️ Voltar ao MOC: [[MOC 17 - Projetos Práticos]]
