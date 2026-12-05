---
titulo: "Cheat Sheet - Markdown, callouts e Mermaid"
aliases:
  - "Cheatsheet Mermaid"
  - "Cheatsheet - Markdown, callouts e Mermaid"
tags:
  - "gitgithub"
  - "referencia"
  - "cheat-sheet"
  - "markdown"
tipo: "referencia"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[README e Markdown no GitHub]]"
  - "[[MOC - Templates]]"
  - "[[Cheat Sheet - Markdown]]"
---
# Cheat Sheet - Markdown, callouts e Mermaid

## Markdown básico
| Resultado | Sintaxe |
|---|---|
| Título | `# H1`, `## H2`, `### H3` |
| **Negrito** | `**texto**` |
| *Itálico* | `*texto*` |
| ~~Tachado~~ | `~~texto~~` |
| `Código inline` | `` `git status` `` |
| Link externo | `[texto](https://exemplo.com)` |
| Lista | `- item` / `1. item` |
| Tarefa | `- [ ] a fazer` / `- [x] feito` |
| Citação | `> texto` |
| Linha | `---` |
| Tabela | `\| a \| b \|` + linha `\|---\|---\|` |

## Links do Obsidian
| Sintaxe | Resultado |
|---|---|
| `[[Nota]]` | Link para a nota |
| `[[Nota\|texto]]` | Link com texto alternativo |
| `[[Nota#Título]]` | Link para uma seção |
| `![[Nota]]` | Incorpora a nota |
| `#tag` | Tag |

## Blocos de código
````markdown
```bash
git status
```
````
Linguagens usadas neste vault: `bash`, `yaml`, `ini`, `text`, `markdown`, `python`, `powershell`, `gitignore`, `gitattributes`.

## Callouts
```markdown
> [!tip] Dica
> Texto.

> [!warning] Atenção
> Cuidado.

> [!example] Exemplo
> Demonstração.

> [!info] Contexto
> Informação.

> [!note] Nota
> Observação.

> [!abstract] Resumo
> Objetivo.
```
Callout recolhível: `> [!tip]- Título` (fechado) ou `> [!tip]+ Título` (aberto).

## Frontmatter (propriedades)
```yaml
---
tags: [git, basico]
aliases: ["staging", "index"]
tipo: conceito
nivel: iniciante
criado: 2026-11-18
relacionados: ["[[Outra nota]]"]
---
```

## Mermaid
**Fluxograma**
````markdown
```mermaid
flowchart LR
    A[Início] --> B{Decisão?}
    B -- Sim --> C[Faz]
    B -- Não --> D[Pula]
```
````
**Sequência**
````markdown
```mermaid
sequenceDiagram
    Dev->>GitHub: git push
    GitHub-->>Dev: ok
```
````
**Estados**
````markdown
```mermaid
stateDiagram-v2
    [*] --> Untracked
    Untracked --> Staged: git add
```
````
**Grafo de commits (Git)**
````markdown
```mermaid
gitGraph
    commit id: "A"
    branch feature
    checkout feature
    commit id: "B"
    checkout main
    merge feature
```
````

> [!tip] Dica para gitGraph
> Evite `/` e `.` em nomes de branch dentro do diagrama (`feature-login` em vez de `feature/login`).

## Atalhos úteis
| Ação | Atalho |
|---|---|
| Abrir nota | `Ctrl/Cmd + O` |
| Buscar em todo o vault | `Ctrl/Cmd + Shift + F` |
| Grafo | `Ctrl/Cmd + G` |
| Nova nota | `Ctrl/Cmd + N` |
| Alternar edição/leitura | `Ctrl/Cmd + E` |
| Paleta de comandos | `Ctrl/Cmd + P` |

## Veja também

- [[Cheat Sheet - Markdown]]

---
⬅️ Voltar ao MOC: [[MOC 19 - Referências]]
