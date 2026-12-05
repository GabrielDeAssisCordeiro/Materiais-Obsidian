---
titulo: "Code review"
aliases:
  - "Revisão de código"
  - "Code Review"
tags:
  - "gitgithub"
  - "pull-request"
  - "workflow"
tipo: "guia"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Pull Requests - conceito e fluxo]]"
  - "[[Boas práticas para Pull Requests]]"
  - "[[Atualizando e resolvendo conflitos em um PR]]"
---
# Code review

> [!info] Objetivo
> Revisão de código serve para **melhorar a qualidade**, **compartilhar conhecimento** e **prevenir defeitos** — não para julgar pessoas.

## Como revisar no GitHub
1. Abra o PR e vá em **Files changed**.
2. Leia o diff; passe o mouse na linha e clique em **+** para **comentar**. Arraste para selecionar várias linhas.
3. Marque arquivos como **Viewed** conforme avança.
4. Clique em **Review changes** e escolha:

| Opção | Quando usar |
|---|---|
| **Comment** | Feedback geral, sem aprovar nem bloquear |
| **Approve** | Está bom para mesclar |
| **Request changes** | Há problemas que **precisam** ser corrigidos |

### Sugestões aplicáveis com um clique
Em um comentário, use o botão de sugestão (ou o bloco abaixo). A pessoa autora pode aceitar com **Commit suggestion**:
````markdown
```suggestion
total = sum(item.preco for item in itens)
```
````

## O que olhar
| Aspecto | Perguntas |
|---|---|
| **Correção** | Faz o que promete? Casos de borda? |
| **Testes** | Há testes? Cobrem o essencial? |
| **Legibilidade** | Nomes claros? Funções pequenas? |
| **Design** | Encaixa na arquitetura? Duplicação? |
| **Segurança** | Validação de entradas? Segredos expostos? |
| **Escopo** | O PR faz **só** o que anuncia? |
| **Documentação** | README/comentários atualizados? |

## Como escrever bons comentários
- **Seja específico** e aponte o *porquê*.
- **Pergunte** em vez de ordenar: "Faria sentido extrair isto para uma função?"
- **Elogie** o que está bom.
- Marque a gravidade com prefixos (convenção da comunidade, *Conventional Comments*):

| Prefixo | Significado |
|---|---|
| `nit:` | Detalhe estético, opcional |
| `suggestion:` | Ideia de melhoria |
| `question:` | Dúvida, sem exigir mudança |
| `issue:` / `blocking:` | Precisa ser resolvido antes do merge |
| `praise:` | Reconhecimento |

**Exemplos**
```text
nit: renomear `x` para `total_itens` deixaria mais claro.
question: este laço pode receber lista vazia? Não vi tratamento.
blocking: a senha está sendo gravada no log (linha 42).
praise: ótimo uso de testes parametrizados!
```

## Sendo revisado
- **Não leve para o lado pessoal**: o alvo é o código.
- Responda a cada comentário: corrigindo, ou explicando por que não.
- Use **Resolve conversation** quando o ponto estiver tratado.
- Corrija com **novos commits** na mesma branch (o PR atualiza sozinho).
- Peça nova revisão com o ícone 🔄 ao lado do revisor.

```mermaid
flowchart LR
    A[Autor abre PR] --> B[Revisor comenta]
    B --> C{Precisa<br/>de mudanças?}
    C -- Sim --> D[Autor ajusta e envia commits]
    D --> B
    C -- Não --> E[Approve]
    E --> F[Merge]
```

## Revisando localmente
Para rodar o código do PR na sua máquina:
```bash
$ gh pr checkout 15
Switched to branch 'feature/busca'
$ pytest
```
Sem o `gh`:
```bash
$ git fetch origin pull/15/head:pr-15
$ git switch pr-15
```

## Tempo e etiqueta
- Responda dentro do prazo combinado pela equipe (ex.: 1 dia útil).
- PRs menores ⇒ revisões melhores.
- Não aprove "no escuro"; se não entendeu, pergunte.

> [!warning] Não reescreva o histórico depois que a revisão começou
> `rebase` + `force push` durante a revisão faz os comentários perderem contexto. Prefira novos commits e deixe o *squash* para o merge ([[Estratégias de merge em Pull Requests]]).

Próximo: [[Boas práticas para Pull Requests]]

---
⬅️ Voltar ao MOC: [[MOC 09 - Pull Requests e Code Review]]
