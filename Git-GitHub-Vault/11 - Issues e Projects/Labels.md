---
titulo: "Labels"
aliases: []
tags:
  - "gitgithub"
  - "issues"
  - "github"
tipo: "guia"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[Issues]]"
  - "[[Templates de issue]]"
  - "[[Milestones]]"
  - "[[GitHub Projects]]"
---
# Labels

> [!info] O que são
> **Labels (rótulos)** são etiquetas coloridas em issues e PRs. Servem para **categorizar, filtrar e priorizar**.

## Labels padrão do GitHub
| Label | Uso |
|---|---|
| `bug` | Algo não funciona |
| `documentation` | Melhorias na documentação |
| `duplicate` | Já existe outra issue igual |
| `enhancement` | Nova funcionalidade ou melhoria |
| `good first issue` | Boa para iniciantes |
| `help wanted` | Pede ajuda externa |
| `invalid` | Não procede |
| `question` | Dúvida |
| `wontfix` | Não será tratada |

## Organização por categorias (sugestão)
Use **prefixos** para facilitar a leitura e filtros:
| Grupo | Exemplos |
|---|---|
| `tipo:` | `tipo: bug`, `tipo: feature`, `tipo: docs`, `tipo: chore` |
| `prioridade:` | `prioridade: alta`, `prioridade: média`, `prioridade: baixa` |
| `status:` | `status: triagem`, `status: bloqueada`, `status: em revisão` |
| `área:` | `área: api`, `área: frontend`, `área: infra` |

> [!tip] Poucos e consistentes
> Dezenas de labels viram ruído. Comece com 10 a 15 e ajuste.

## Criando e gerenciando
**Pela interface:** **Issues → Labels → New label** (nome, descrição, cor).

**Pelo `gh`:**
```bash
$ gh label create "prioridade: alta" --color D93F0B --description "Resolver primeiro"
✓ Label "prioridade: alta" created in anasouza/meu-projeto
$ gh label list
$ gh label edit "prioridade: alta" --color B60205
$ gh label delete "wontfix"
```

**Aplicando**
```bash
$ gh issue edit 12 --add-label "tipo: bug,prioridade: alta"
$ gh pr edit 15 --add-label "tipo: feature"
```

## Filtrando
Na busca de issues:
```text
is:open is:issue label:bug
is:open label:"prioridade: alta" -label:"status: bloqueada"
no:label
```
`no:label` mostra o que ainda não foi triado.

## Rótulos automáticos
- Templates de issue podem aplicar labels ([[Templates de issue]]).
- A action `actions/labeler` rotula PRs conforme os arquivos alterados ([[Automações em Issues e Projects]]).

## Boas práticas para open source
- Mantenha `good first issue` e `help wanted` atualizados: atraem contribuidores ([[Forks]]).
- Descreva o significado de cada label no `CONTRIBUTING.md`.

Próximo: [[Milestones]]

---
⬅️ Voltar ao MOC: [[MOC 11 - Issues e Projects]]
