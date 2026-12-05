---
titulo: "Conventional Commits"
aliases:
  - "Conventional Commit"
  - "feat fix chore"
tags:
  - "gitgithub"
  - "boas-praticas"
  - "release"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Mensagens de commit]]"
  - "[[Versionamento semântico e changelog]]"
  - "[[Automatizando convenções]]"
  - "[[Git hooks]]"
---
# Conventional Commits

> [!info] O que é
> Uma **convenção leve** para mensagens de commit, com formato previsível. Facilita ler o histórico, **gerar changelogs** e **calcular versões automaticamente** (SemVer). Especificação: [conventionalcommits.org](https://www.conventionalcommits.org).

## Formato
```text
<tipo>[escopo opcional][!]: <descrição>

[corpo opcional]

[rodapé(s) opcional(is)]
```

## Tipos
| Tipo | Quando usar | Impacto na versão |
|---|---|---|
| `feat` | Nova funcionalidade | **MINOR** |
| `fix` | Correção de bug | **PATCH** |
| `docs` | Somente documentação | — |
| `style` | Formatação, ponto e vírgula (sem mudar lógica) | — |
| `refactor` | Reestruturação sem mudar comportamento | — |
| `perf` | Melhoria de desempenho | PATCH |
| `test` | Testes | — |
| `build` | Sistema de build, dependências | — |
| `ci` | Configuração de CI (Actions etc.) | — |
| `chore` | Tarefas de manutenção | — |
| `revert` | Reverte um commit | depende |

> [!note] Só `feat` e `fix` são obrigatórios pela especificação
> Os outros tipos são sugestão amplamente adotada (vêm do guia do Angular).

## Escopo
Entre parênteses, indica **a área** afetada: `feat(busca): ...`, `fix(api): ...`, `docs(readme): ...`.

## Mudanças incompatíveis (*breaking changes*)
Duas formas, que impactam a versão **MAJOR**:
```text
feat(api)!: remove o endpoint /v1/usuarios

BREAKING CHANGE: use /v2/usuarios; o campo "nome" agora é "nome_completo".
```
O `!` após o tipo/escopo **e/ou** o rodapé `BREAKING CHANGE:` sinalizam a quebra.

## Exemplos
```text
feat(busca): adiciona filtro por nome
fix(login): corrige erro com senhas contendo acentos
docs: atualiza instruções de instalação
refactor(precos): extrai cálculo de desconto para função própria
perf(lista): evita recarregar contatos a cada tecla digitada
ci: executa testes também no Windows
chore(deps): atualiza pytest para 8.3
revert: reverte "feat(busca): adiciona filtro por nome"
```

## Relação com SemVer
```mermaid
flowchart LR
    F["fix: ..."] --> P["PATCH<br/>1.2.3 → 1.2.4"]
    E["feat: ..."] --> M["MINOR<br/>1.2.3 → 1.3.0"]
    B["BREAKING CHANGE<br/>ou tipo!"] --> J["MAJOR<br/>1.2.3 → 2.0.0"]
```
Veja [[Versionamento semântico e changelog]].

## Benefícios
- **Histórico legível** e filtrável (`git log --grep="^feat"`).
- **Changelog automático** a partir das mensagens.
- **Versão e release automáticas** ([[Automatizando convenções]]).
- Facilita revisão: o tipo comunica a intenção.

## Dica para PRs com *squash*
Se a equipe faz **Squash and merge**, o que importa é o **título do PR** (vira a mensagem do commit na `main`). Valide o título com uma Action ([[Automatizando convenções]]).

## Como aplicar e fiscalizar
| Camada | Ferramenta |
|---|---|
| Ao escrever | **commitizen** (`cz commit`), assistente interativo |
| Ao commitar | Hook `commit-msg` ou **commitlint** + Husky ([[Git hooks]]) |
| No PR | Action que valida o título |
| No CI | `commitlint --from <base> --to HEAD` |

## Erros comuns
> [!warning] Tipos demais e inconsistentes
> Combine a lista **da equipe** e documente no `CONTRIBUTING.md`.

> [!warning] Misturar várias mudanças em um commit
> Um commit `feat` + `fix` + `refactor` não cabe em um tipo só. Separe ([[Commits atômicos e histórico limpo]]).

> [!warning] Usar `feat` para tudo
> Isso infla a versão MINOR e polui o changelog.

> [!tip] Idioma
> Tipos ficam em inglês (`feat`, `fix`); a descrição pode ser em português. Mantenha o padrão do projeto.

Próximo: [[Versionamento semântico e changelog]]

---
⬅️ Voltar ao MOC: [[MOC 15 - Boas Práticas]]
