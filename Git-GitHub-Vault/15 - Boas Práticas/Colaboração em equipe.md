---
titulo: "Colaboração em equipe"
aliases:
  - "Trabalho em equipe"
  - "Team workflow"
tags:
  - "gitgithub"
  - "boas-praticas"
  - "workflow"
tipo: "guia"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Boas práticas para Pull Requests]]"
  - "[[Visão geral dos fluxos de trabalho]]"
  - "[[Code review]]"
  - "[[CODEOWNERS]]"
---
# Colaboração em equipe

Ferramentas boas não substituem **acordos claros**. Esta nota reúne hábitos que fazem equipes com Git funcionarem bem.

## 1. Combine o fluxo e escreva
Documente em `CONTRIBUTING.md` ([[Arquivos de saúde da comunidade]]):
- Modelo de branches ([[Escolhendo fluxo e estratégia de merge]]).
- Padrão de commits e PRs.
- Quem revisa e em quanto tempo.
- Como rodar testes e o projeto localmente.
- Como lançar versões.

## 2. Rotina diária
```mermaid
flowchart LR
    A["Manhã:<br/>git fetch / pull --ff-only"] --> B[Criar/continuar<br/>branch curta]
    B --> C[Commits pequenos]
    C --> D[Push frequente]
    D --> E[PR cedo<br/>pode ser draft]
    E --> F[Revisar PRs<br/>dos colegas]
    F --> G["Fim do dia:<br/>push do que existe"]
```

## 3. Hábitos que evitam problemas
| Hábito | Efeito |
|---|---|
| **Atualize a base** antes de começar e antes do PR | Menos conflitos |
| **Branches curtas** (dias, não semanas) | Integração fácil |
| **PRs pequenos** (< ~400 linhas) | Revisão rápida e de qualidade |
| **Push diário** | Backup e visibilidade |
| **Não force-push em branches compartilhadas** | Ninguém perde trabalho ([[Reescrita segura do histórico]]) |
| **Apague branches mescladas** | Repositório organizado |
| **Não commite arquivos gerados** (`dist/`, `node_modules/`) | Menos conflitos e peso |
| **`.gitignore` e `.gitattributes` corretos** | Sem ruído entre sistemas |
| **CI obrigatório** | `main` sempre verde ([[Proteção de branch e rulesets]]) |

## 4. Revisão de código saudável
- Revise **em até 1 dia útil** (combine o prazo).
- **Comente com respeito**; pergunte antes de afirmar.
- Autor: descrição boa, contexto, testes.
- Revisor: foque em **correção, clareza e riscos**; deixe o estilo para o *linter*.
- Veja [[Code review]] e [[Boas práticas para Pull Requests]].

## 5. Responsabilidades
| Ferramenta | Uso |
|---|---|
| [[CODEOWNERS]] | Quem revisa o quê |
| **Labels e milestones** ([[MOC 11 - Issues e Projects]]) | Prioridade e versão |
| **Projects** | Quem faz o quê e em que etapa |
| **Reuniões curtas** | Alinhar bloqueios; decisões vão para issues/ADRs |

## 6. Trabalho em pares e co-autoria
Registre quem colaborou no commit:
```text
feat(busca): adiciona filtro por nome

Co-authored-by: Maria Costa <maria@exemplo.com>
Co-authored-by: João Lima <joao@exemplo.com>
```
O GitHub exibe todos como autores.

## 7. Registrando decisões (ADRs)
**Architecture Decision Records**: pequenos arquivos Markdown em `docs/adr/` explicando decisões importantes (contexto, decisão, consequências).
```markdown
# ADR-003: Adotar squash and merge

## Contexto
Muitos commits "wip" poluíam a main.

## Decisão
Usar Squash and merge, com título do PR em Conventional Commits.

## Consequências
Histórico linear; perdemos commits intermediários.
```

## 8. Onboarding de novas pessoas
- `README` com **passo a passo de instalação**.
- Issues com `good first issue`.
- Um PR "de boas-vindas" para conhecer o fluxo.
- Mentor para as primeiras revisões.

## 9. Quando há conflito (de código e de opinião)
- Converse antes de reescrever o código dos outros.
- Resolva conflitos de merge **com** quem mexeu na área, se não for óbvio.
- Opiniões divergentes: registre prós e contras na issue/ADR e decida.

## Armadilhas
> [!warning] "Só eu mexo nessa branch"
> Em equipe, assuma que alguém pode ter baixado. Pergunte antes de reescrever.

> [!warning] PRs que ficam parados
> Combine um prazo e peça revisão ativamente; PR velho vira conflito.

> [!warning] `main` quebrada
> Prioridade número 1: reverta ([[git revert]]) ou corrija em minutos.

> [!tip] Cultura sem culpa
> Erros acontecem. Corrija o processo (testes, proteções), não culpe pessoas.

Próximo: [[Monorepo vs multi-repo]]

---
⬅️ Voltar ao MOC: [[MOC 15 - Boas Práticas]]
