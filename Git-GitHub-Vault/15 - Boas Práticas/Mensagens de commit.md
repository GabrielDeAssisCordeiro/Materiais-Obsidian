---
titulo: "Mensagens de commit"
aliases:
  - "Boa mensagem de commit"
  - "Commit message"
tags:
  - "gitgithub"
  - "boas-praticas"
  - "commit"
tipo: "guia"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[git commit]]"
  - "[[Conventional Commits]]"
  - "[[Commits atômicos e histórico limpo]]"
  - "[[git blame e busca no histórico]]"
---
# Mensagens de commit

> [!info] Por que importam
> O histórico é a **documentação viva** do projeto. Uma boa mensagem responde **o que mudou** e, principalmente, **por que**. É o que você (ou outra pessoa) vai ler em `git log`, `git blame`, no PR e durante um `bisect`.

## Estrutura recomendada
```text
Resumo curto no imperativo (até ~50 caracteres)

Corpo opcional, separado por uma linha em branco. Explique o
contexto: por que a mudança é necessária, o que havia antes e
quais as consequências. Quebre as linhas em ~72 caracteres.

Rodapé opcional:
Closes #12
Co-authored-by: Maria Costa <maria@exemplo.com>
```

## Regras de ouro
| Regra | Motivo |
|---|---|
| **Linha de resumo curta** (≈50 caracteres, no máximo ~72) | Cabe em `git log --oneline` e nas telas |
| **Modo imperativo** ("Adiciona", "Corrige", "Remove") | Descreve **o que o commit faz**; mantém consistência |
| **Sem ponto final** no resumo | Convenção |
| **Linha em branco** entre resumo e corpo | Ferramentas dependem disso |
| **Corpo explica o porquê** | O diff já mostra o *o quê* |
| **Uma mudança lógica por commit** | Mensagem fica simples e verdadeira |
| **Referencie issues** | `Closes #12`, `Refs #30` |

> [!note] Imperativo em português
> Em inglês, usa-se o imperativo ("Add", "Fix"). Em português, duas convenções são comuns: **3ª pessoa do presente** ("Adiciona", "Corrige") ou **infinitivo** ("Adicionar", "Corrigir"). Escolha **uma** e mantenha na equipe. Este material usa a 3ª pessoa.

## Bons e maus exemplos
| ❌ Ruim | ✅ Bom |
|---|---|
| `ajustes` | `Corrige cálculo de frete para endereços do Norte` |
| `fix` | `Evita divisão por zero ao calcular a média` |
| `wip` | `Adiciona esqueleto da tela de busca` |
| `mudei umas coisas aí` | `Extrai validação de e-mail para função própria` |
| `Atualizações e correções diversas` | (separe em commits distintos) |
| `Corrigido bug do #12 que o João achou ontem` | `Corrige erro ao buscar nomes com acento (#12)` |

### Exemplo completo
```text
Valida e-mail no cadastro de usuários

O cadastro aceitava endereços sem domínio ("ana@"), o que gerava
falhas no envio de confirmações e acumulava e-mails devolvidos.

Passa a validar o formato com a biblioteca padrão e a exibir uma
mensagem clara. Endereços já cadastrados não são alterados.

Closes #12
```

## Como escrever sem pressa
```bash
$ git commit            # abre o editor para resumo + corpo
$ git commit -m "Resumo" -m "Parágrafo do corpo"
```
Com `-v`, o editor mostra o diff para você descrever com precisão. Configure: `git config --global commit.verbose true`.

### Modelo de mensagem (`commit.template`)
`~/.gitmessage`
```text
# <resumo no imperativo, até 50 caracteres>
#
# Por que esta mudança é necessária?
# O que havia antes e o que muda?
#
# Closes #
```
```bash
$ git config --global commit.template ~/.gitmessage
```
Linhas com `#` não entram na mensagem final.

## Corrigindo uma mensagem ruim
- **Último commit** (não publicado): `git commit --amend` ([[git commit --amend]]).
- **Commits mais antigos** (não publicados): `rebase -i` com `reword` ([[Rebase interativo]]).
- **Já publicado em branch compartilhada**: deixe como está; melhore as próximas.

## Armadilhas
> [!warning] Mensagens com segredos
> Mensagens ficam no histórico para sempre. Nunca inclua senhas ou tokens ([[Vazamento de segredos e credenciais]]).

> [!warning] "Commits-lixo" em PRs
> `fix`, `fix2`, `agora vai`: limpe antes de pedir revisão ([[Squash e fixup]]) ou use *squash and merge* com um bom título.

> [!tip] Teste do "se aplicado"
> Complete a frase: "Se aplicado, este commit **\_\_\_\_**". Ex.: "...**corrige cálculo de frete**". Se a frase faz sentido, o resumo está bom.

Próximo: [[Conventional Commits]]

---
⬅️ Voltar ao MOC: [[MOC 15 - Boas Práticas]]
