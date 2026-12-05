---
titulo: "git commit --amend"
aliases:
  - "amend"
  - "Corrigir último commit"
tags:
  - "gitgithub"
  - "rebase"
  - "historico"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[git commit]]"
  - "[[Rebase interativo]]"
  - "[[Reescrita segura do histórico]]"
---
# git commit --amend

> [!info] Para que serve
> **Refaz o último commit**: corrige a mensagem, acrescenta arquivos esquecidos ou ajusta o conteúdo. Na prática, ele **substitui** o commit por um novo, com outro hash.

## Sintaxe
```bash
git commit --amend [-m "<nova mensagem>"] [--no-edit]
```

## Opções principais
| Opção | O que faz |
|---|---|
| `--amend` | Substitui o último commit |
| `-m "msg"` | Nova mensagem direto na linha de comando |
| `--no-edit` | Mantém a mensagem anterior (não abre o editor) |
| `--reset-author` | Passa a autoria para a identidade atual |
| `--date="<data>"` | Altera a data do commit |
| `-a` | Inclui também arquivos rastreados modificados |

## Exemplos reais
**1. Corrigir a mensagem**
```bash
$ git commit --amend -m "Adiciona tela de login com validação"
[main 9a3c5e1] Adiciona tela de login com validação
 Date: Wed Nov 18 10:42:15 2026 -0300
 2 files changed, 34 insertions(+)
```

**2. Esqueci um arquivo**
```bash
$ git add validacao.py
$ git commit --amend --no-edit
[main 4c5d6e7] Adiciona tela de login
 Date: Wed Nov 18 10:42:15 2026 -0300
 3 files changed, 52 insertions(+)
 create mode 100644 validacao.py
```

**3. Corrigir o e-mail do autor**
```bash
$ git config user.email "ana@exemplo.com"
$ git commit --amend --reset-author --no-edit
```

**4. Antes e depois**
```mermaid
flowchart LR
    subgraph Antes
        A1[B] --> A2[C<br/>7d1e4b2]
    end
    subgraph Depois
        B1[B] --> B2["C'<br/>9a3c5e1"]
    end
```
O commit original (`7d1e4b2`) deixa de fazer parte da branch; só continua no reflog por algum tempo.

## Quando NÃO usar
> [!warning] Commit já enviado (`push`)
> Se outras pessoas já baixaram o commit antigo, o `amend` cria divergência. O push será rejeitado e só passará com `--force-with-lease`. Em branches compartilhadas, faça um **novo commit** em vez de `amend` ([[Reescrita segura do histórico]]).

## Erros comuns
> [!warning] `amend` dentro de um rebase/merge
> Em meio a um rebase ou merge em andamento, o `amend` altera o commit que está sendo processado; use-o apenas quando o Git instruir (`edit`).

> [!warning] Editor abre com a mensagem antiga
> É o comportamento esperado; edite e salve. Use `--no-edit` para pular.

> [!warning] Sem commit anterior
> Em repositório vazio: `fatal: You have nothing to amend.`

## Dicas
> [!tip] Corrigindo um commit **mais antigo**
> `amend` só mexe no último. Para os anteriores, use [[Rebase interativo]] com `reword` ou `fixup`.

> [!tip] Desfaça um `amend` errado
> `git reset --soft HEAD@{1}` volta ao estado anterior, usando o reflog ([[MOC 06 - Desfazendo Mudanças]]).

Próximo: [[Reescrita segura do histórico]]

---
⬅️ Voltar ao MOC: [[MOC 05 - Rebase e Histórico]]
