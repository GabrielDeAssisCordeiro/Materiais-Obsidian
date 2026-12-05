---
titulo: "GitHub Projects"
aliases:
  - "Projects"
  - "Quadro Kanban"
  - "Projects v2"
tags:
  - "gitgithub"
  - "issues"
tipo: "guia"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Issues]]"
  - "[[Milestones]]"
  - "[[Automações em Issues e Projects]]"
  - "[[Triagem e Discussions]]"
---
# GitHub Projects

> [!info] O que é
> **GitHub Projects** é uma ferramenta de planejamento integrada às issues e PRs. Funciona como **tabela**, **quadro Kanban** e **roadmap**, sempre atualizada com o que acontece nos repositórios.

> [!note] Versão atual
> O recurso atual (às vezes chamado *Projects v2*) pertence a uma **conta pessoal** ou **organização** e pode reunir itens de **vários repositórios**. A interface evolui; consulte [docs.github.com](https://docs.github.com).

## Layouts (visões)
| Visão | Para que serve |
|---|---|
| **Table** | Planilha: filtrar, ordenar, agrupar, editar campos em massa |
| **Board** | Kanban com colunas por status (arrastar e soltar) |
| **Roadmap** | Linha do tempo por datas e iterações |

Um mesmo projeto pode ter **várias visões** (ex.: "Sprint atual", "Backlog", "Roadmap do trimestre").

```mermaid
flowchart LR
    A[Backlog] --> B[Todo]
    B --> C[In progress]
    C --> D[In review]
    D --> E[Done]
```

## Campos
| Tipo | Exemplo |
|---|---|
| **Status** (single select) | Todo, In progress, Done |
| **Priority** (single select) | Alta, Média, Baixa |
| **Estimate** (number) | Pontos ou horas |
| **Iteration** | Sprint de 2 semanas |
| **Date** | Data de entrega |
| **Text** | Observações |

Itens podem ser **issues**, **PRs** ou **rascunhos** (*draft issues*, apenas dentro do projeto).

## Criando um projeto
1. Perfil ou organização → aba **Projects** → **New project**.
2. Escolha um modelo (**Board**, **Table**, **Roadmap**, ou comece em branco).
3. **Add item**: digite `#` para buscar issues/PRs, ou escreva um título para criar rascunho.
4. Ajuste campos e visões.
5. Vincule o projeto a repositórios (aba **Projects** do repositório).

## Pelo `gh`
Exige o escopo `project`:
```bash
$ gh auth refresh -s project
$ gh project create --owner @me --title "Sprint 1"
$ gh project list --owner @me
$ gh project item-add 1 --owner @me --url https://github.com/anasouza/meu-projeto/issues/12
```

## Automações integradas
Em **⋯ → Workflows** do projeto:
| Automação | Efeito |
|---|---|
| **Item added to project** | Define `Status = Todo` |
| **Item closed** | Define `Status = Done` |
| **Pull request merged** | Define `Status = Done` |
| **Auto-add to project** | Adiciona automaticamente itens de repositórios que atendem a um filtro |
| **Auto-archive items** | Arquiva itens concluídos após um tempo |

Mais em [[Automações em Issues e Projects]].

## Exemplo de rotina de sprint
1. **Planejamento:** mover issues do *Backlog* para a iteração atual e estimar.
2. **Diário:** o quadro mostra o que está *In progress*.
3. **Revisão:** PRs vinculados mudam o status sozinhos ao abrir/mesclar.
4. **Retrospectiva:** visão Table agrupada por status e iteração.

## Filtros úteis
```text
status:"In progress" assignee:@me
iteration:@current -status:Done
label:bug priority:Alta
```

## Boas práticas
- Pouca burocracia: **Status, Prioridade e Iteração** resolvem a maioria dos casos.
- Mantenha o **WIP** (trabalho em andamento) baixo.
- Revise o backlog regularmente.
- Use **milestones** para versões e **projects** para o fluxo ([[Milestones]]).

> [!tip] Visão pública ou privada
> A visibilidade do projeto é independente da do repositório. Um projeto privado pode conter itens de repositórios públicos.

Próximo: [[Automações em Issues e Projects]]

---
⬅️ Voltar ao MOC: [[MOC 11 - Issues e Projects]]
