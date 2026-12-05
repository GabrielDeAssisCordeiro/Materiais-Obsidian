---
titulo: "MOC 15 - Boas Práticas"
aliases: []
tags:
  - "gitgithub"
  - "boas-praticas"
tipo: "moc"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Home - Git e GitHub]]"
  - "[[MOC 14 - Git Avançado]]"
  - "[[MOC 16 - Solução de Problemas]]"
---
# MOC 15 - Boas Práticas

> [!abstract] Objetivo da pasta
> Hábitos e convenções que tornam o histórico legível, o trabalho em equipe fluido e os lançamentos previsíveis.

## Notas
| Nota | Conteúdo |
|---|---|
| [[Mensagens de commit]] | Estrutura, imperativo, bons e maus exemplos |
| [[Conventional Commits]] | `feat`, `fix`, `!`, relação com SemVer |
| [[Versionamento semântico e changelog]] | MAJOR.MINOR.PATCH, tags, Keep a Changelog |
| [[Commits atômicos e histórico limpo]] | Uma mudança lógica por commit |
| [[Convenções de nomes - branches, tags e remotos]] | Prefixos, regras do Git, tags |
| [[Colaboração em equipe]] | Rotina, revisão, ADRs, onboarding |
| [[Monorepo vs multi-repo]] | Trade-offs e como operar cada um |
| [[Automatizando convenções]] | commitlint, hooks, validação de PR, release-please |
| [[Checklist de repositório saudável]] | Lista de verificação completa |

## Mapa
```mermaid
flowchart TD
    A[Boas práticas] --> B[Commits]
    A --> C[Versões]
    A --> D[Equipe]
    A --> E[Estrutura]
    B --> B1[Mensagens] --> B2[Conventional Commits] --> B3[Atômicos]
    C --> C1[SemVer] --> C2[Changelog e releases]
    D --> D1[Nomes] --> D2[Colaboração]
    E --> E1[Monorepo vs multi-repo]
    A --> F[Automação]
```

## Cola rápida
```text
Resumo imperativo (≤50 caracteres)         feat(busca): adiciona filtro por nome
                                           fix(login)!: remove login anônimo
Branch:  feature/12-busca-por-nome         Tag:  v1.5.0 (anotada)
Versão:  fix → PATCH | feat → MINOR | BREAKING → MAJOR
```

## Checklist de conclusão
- [ ] Escrevo mensagens com resumo imperativo e corpo explicando o porquê
- [ ] Adotei Conventional Commits em um projeto
- [ ] Publiquei uma release SemVer com changelog
- [ ] Defini convenções de nomes e as documentei
- [ ] Validei o título de PR por automação
- [ ] Apliquei o checklist de repositório saudável em um projeto

> [!tip] Próxima pasta
> Quando algo não funcionar como esperado: [[MOC 16 - Solução de Problemas]].

---
⬅️ Voltar à [[Home - Git e GitHub]] · Anterior: [[MOC 14 - Git Avançado]]
