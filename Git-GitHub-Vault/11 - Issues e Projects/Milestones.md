---
titulo: "Milestones"
aliases:
  - "Marcos"
  - "Milestone"
tags:
  - "gitgithub"
  - "issues"
tipo: "guia"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[Issues]]"
  - "[[Labels]]"
  - "[[GitHub Projects]]"
  - "[[Releases com tags e GitHub Releases]]"
---
# Milestones

> [!info] O que são
> **Milestones (marcos)** agrupam issues e PRs em torno de uma **meta**, geralmente uma **versão** (`v1.2.0`) ou um **período** (`Sprint 14`), com data limite opcional. O GitHub mostra uma **barra de progresso** (% de itens fechados).

## Criando
**Issues → Milestones → New milestone**
| Campo | Exemplo |
|---|---|
| Título | `v1.2.0` |
| Data (opcional) | `31 de dezembro de 2026` |
| Descrição | "Busca por nome e correções de acessibilidade" |

**Pelo `gh`** (via API):
```bash
$ gh api repos/{owner}/{repo}/milestones -f title="v1.2.0" -f due_on="2026-12-31T00:00:00Z"
```

## Associando itens
- Na lateral da issue/PR: **Milestone → escolher**.
- Pela CLI:
  ```bash
  $ gh issue edit 12 --milestone "v1.2.0"
  $ gh pr edit 15 --milestone "v1.2.0"
  ```
- Em lote: na lista de issues, selecione várias e use **Milestone**.

## Acompanhando
```mermaid
flowchart LR
    M["Milestone v1.2.0"] --> I1["#12 Busca ✅"]
    M --> I2["#14 Acessibilidade ✅"]
    M --> I3["#17 Exportar CSV ⏳"]
    M --> P["Progresso: 67%"]
```
Na página do milestone você vê itens **abertos** e **fechados**, o percentual e a data.

## Filtrando
```text
is:open milestone:"v1.2.0"
is:closed milestone:"v1.2.0" is:pr
```

## Milestones e releases
Quando todos os itens do milestone são fechados, é hora de:
1. Fechar o milestone.
2. Criar a tag e a release ([[Releases com tags e GitHub Releases]]).
3. Usar o conteúdo fechado como base das notas de versão.

## Milestone vs Projects
| | **Milestone** | **Project** |
|---|---|---|
| Foco | Uma **meta/versão** | **Fluxo** de trabalho (quadro, tabela) |
| Escopo | Dentro de **um repositório** | Pode reunir **vários repositórios** |
| Campos | Título, data | Campos customizados (status, prioridade, sprint) |
| Uso típico | "O que entra na v1.2?" | "Em que etapa está cada tarefa?" |

Podem ser usados **juntos** ([[GitHub Projects]]).

> [!tip] Metas realistas
> Datas servem para foco, não para punir. Reavalie o escopo, não a qualidade.

Próximo: [[GitHub Projects]]

---
⬅️ Voltar ao MOC: [[MOC 11 - Issues e Projects]]
