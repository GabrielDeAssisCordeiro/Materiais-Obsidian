---
titulo: "Issues"
aliases:
  - "Issue"
  - "Rastrear bugs"
tags:
  - "gitgithub"
  - "issues"
  - "github"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[Templates de issue]]"
  - "[[Labels]]"
  - "[[Milestones]]"
  - "[[Criando um Pull Request]]"
---
# Issues

> [!info] O que são
> **Issues** são itens de acompanhamento dentro de um repositório: **bugs**, **tarefas**, **ideias** e **perguntas**. Cada issue tem número (`#12`), título, descrição, comentários, responsáveis, rótulos e estado (*open*/*closed*).

## Anatomia
| Elemento | Função |
|---|---|
| **Título** | Resumo curto e específico |
| **Descrição** | Contexto, passos, comportamento esperado |
| **Assignees** | Quem vai trabalhar |
| **Labels** | Categorias ([[Labels]]) |
| **Milestone** | Marco/versão ([[Milestones]]) |
| **Projects** | Quadros em que aparece ([[GitHub Projects]]) |
| **Development** | PRs e branches vinculados |
| **Comentários** | Discussão e histórico |

## Criando uma issue
**Pela interface:** aba **Issues → New issue**.

**Pelo `gh`:**
```bash
$ gh issue create --title "Erro ao buscar nomes com acento" \
                  --body "Ao digitar 'João', nenhum resultado aparece." \
                  --label bug --assignee @me
https://github.com/anasouza/meu-projeto/issues/12
```

## Como escrever uma boa issue de bug
```markdown
## O que acontece
A busca não retorna resultados para nomes com acento.

## Passos para reproduzir
1. Abrir a tela inicial
2. Digitar "João" no campo de busca
3. Clicar em "Buscar"

## Resultado esperado
O contato "João Silva" aparece na lista.

## Ambiente
- Versão: 1.2.0
- Sistema: Windows 11
- Navegador: Firefox 130
```
**Boas práticas**
- Um problema por issue.
- Procure antes: pode ser duplicada.
- Seja **reproduzível**: passos, versão, mensagens de erro (em bloco de código).
- Anexe capturas de tela ou logs (sem dados sensíveis).

## Referências e vínculos
| Escrita | Resultado |
|---|---|
| `#12` | Link para a issue/PR 12 do mesmo repositório |
| `usuario/repo#12` | Issue de outro repositório |
| `@usuario` | Menciona e notifica a pessoa |
| Hash de commit (`7d1e4b2`) | Vira link para o commit |
| `Closes #12`, `Fixes #12`, `Resolves #12` | Em PR/commit na branch padrão: **fecha a issue** ao mesclar |

```mermaid
flowchart LR
    I["Issue #12<br/>Erro na busca"] --> B["Branch<br/>fix/12-busca-acento"]
    B --> PR["PR #15<br/>Closes #12"]
    PR -- merge --> C[Issue #12 fechada]
```

## Lista de tarefas
```markdown
- [x] Reproduzir o erro
- [ ] Corrigir normalização de acentos
- [ ] Adicionar teste
```
O GitHub mostra o progresso (`1 of 3`) e permite transformar itens em issues próprias. Também há **sub-issues** (issues aninhadas), quando disponíveis na sua conta.

## Fechar, reabrir e transferir
| Ação | Como |
|---|---|
| Fechar | Botão **Close issue** (com motivo: *completed* ou *not planned*) |
| Reabrir | **Reopen** |
| Transferir | **Transfer issue** (para outro repositório da mesma conta/org) |
| Fixar | **Pin issue** (destaque no topo, até 3) |
| Travar | **Lock conversation** (para discussões que fugiram do controle) |

## Via CLI
```bash
$ gh issue list --label bug --state open
$ gh issue view 12 --comments
$ gh issue close 12 --reason completed
$ gh issue comment 12 --body "Vou assumir esta."
```

> [!tip] Issue antes do código
> Em projetos de terceiros, abra uma issue para **alinhar a abordagem** antes de gastar horas em um PR que talvez não seja aceito.

> [!warning] Não coloque segredos em issues
> Elas são públicas em repositórios públicos e ficam no histórico (mesmo que editadas).

Próximo: [[Templates de issue]]

---
⬅️ Voltar ao MOC: [[MOC 11 - Issues e Projects]]
