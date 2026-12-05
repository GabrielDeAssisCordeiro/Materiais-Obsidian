---
titulo: "Triagem e Discussions"
aliases:
  - "Triage"
  - "GitHub Discussions"
  - "Manutenção de issues"
tags:
  - "gitgithub"
  - "issues"
  - "github"
tipo: "guia"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Issues]]"
  - "[[Labels]]"
  - "[[GitHub Projects]]"
  - "[[Arquivos de saúde da comunidade]]"
---
# Triagem e Discussions

## O que é triagem
**Triagem (*triage*)** é o processo de **ler, classificar e priorizar** o que chega: issues novas, PRs e perguntas. Sem triagem, o backlog vira um depósito.

```mermaid
flowchart TD
    N[Nova issue] --> Q{Informação<br/>suficiente?}
    Q -- Não --> P[Pedir detalhes<br/>label: status: precisa de info]
    Q -- Sim --> D{Duplicada?}
    D -- Sim --> X[Fechar como duplicate<br/>apontando a original]
    D -- Não --> T{Procede?}
    T -- Não --> W[Fechar: not planned / wontfix<br/>explicando]
    T -- Sim --> L[Rotular tipo e prioridade]
    L --> A[Atribuir / adicionar ao Project ou Milestone]
```

## Rotina sugerida
1. Filtre o que falta classificar: `is:open is:issue no:label`.
2. Para cada item: **entender → reproduzir (se bug) → rotular → priorizar**.
3. Responda com gentileza e rapidez, mesmo que seja "não vamos fazer isto agora".
4. Direcione dúvidas para as **Discussions**.
5. Revise itens antigos e use automações para inativos ([[Automações em Issues e Projects]]).

## Modelo de respostas
```text
Precisa de informação:
"Obrigado por reportar! Poderia informar a versão e os passos para reproduzir?"

Duplicada:
"Isto parece o mesmo problema de #7. Vou fechar esta; continue lá, por favor."

Não será feito:
"Agradecemos a sugestão. No momento não faz parte do escopo porque ... 
Fechando como 'not planned', mas vamos reavaliar se houver mais demanda."
```

## GitHub Discussions
**Discussions** é um fórum dentro do repositório, para **conversas que não são tarefas**: perguntas, ideias, anúncios, tira-dúvidas.

| | **Issues** | **Discussions** |
|---|---|---|
| Natureza | Trabalho acionável (bug, tarefa) | Conversa aberta |
| Estados | Aberta / fechada | Respondida / não respondida |
| Resposta aceita | — | **Marcar melhor resposta** |
| Categorias | Labels | Categorias (Q&A, Ideias, Anúncios...) |
| Vira tarefa? | — | **Convertível** em issue |

**Ativar:** **Settings → General → Features → Discussions**.

**Uso saudável**
- Dúvidas de uso → Discussions (categoria *Q&A*).
- Bug confirmado → Issue.
- Ideia vaga → Discussions; ao amadurecer, converter em issue.

No `config.yml` das issues, direcione perguntas para Discussions ([[Templates de issue]]).

## Moderação
- **Código de conduta** ([[Arquivos de saúde da comunidade]]).
- Ferramentas: ocultar comentários, travar conversa, bloquear usuário.
- Aja cedo e com firmeza **educada**.

## Papel *Triage*
O papel **Triage** em permissões permite gerenciar issues/PRs (labels, assignees, fechar) **sem acesso de escrita ao código**. Ideal para voluntários que ajudam na triagem ([[Visibilidade, permissões e organizações]]).

> [!tip] Tempo de resposta
> Responder rápido (mesmo que curto) mantém a comunidade engajada.

> [!tip] Archive o que ficou obsoleto
> Fechar com explicação é melhor do que deixar aberto "para sempre".

Próximo: [[MOC 12 - GitHub Actions]]

---
⬅️ Voltar ao MOC: [[MOC 11 - Issues e Projects]]
