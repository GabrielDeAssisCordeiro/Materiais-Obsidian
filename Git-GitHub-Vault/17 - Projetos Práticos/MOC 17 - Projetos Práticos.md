---
titulo: "MOC 17 - Projetos Práticos"
aliases: []
tags:
  - "gitgithub"
  - "projetos"
tipo: "moc"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Home - Git e GitHub]]"
  - "[[MOC 16 - Solução de Problemas]]"
  - "[[MOC 18 - Exercícios]]"
---
# MOC 17 - Projetos Práticos

> [!abstract] Objetivo da pasta
> Consolidar o aprendizado em **12 projetos** do simples ao complexo (10 principais + 2 extras). Cada projeto traz: **objetivo, pré-requisitos, passo a passo, resultado esperado e desafio extra**.

## Os projetos
| # | Projeto | Nível | Tempo | Pratica |
|---|---|---|---|---|
| 01 | [[Projeto 01 - Primeiro repositório]] | 🟢 | 30–45 min | `init`, `add`, `commit`, `.gitignore`, `push` |
| 02 | [[Projeto 02 - Resolver conflito de merge]] | 🟢 | 30 min | branches, merge, conflitos, `--abort` |
| 03 | [[Projeto 03 - Feature branch com Pull Request]] | 🟡 | 45–60 min | issue → branch → PR → squash merge |
| 04 | [[Projeto 04 - Limpar histórico com rebase interativo]] | 🟡 | 45 min | `rebase -i`, `fixup`, `autosquash` |
| 05 | [[Projeto 05 - Recuperar commit perdido com reflog]] | 🟡 | 40 min | `reflog`, `reset`, recuperar branch/stash |
| 06 | [[Projeto 06 - SSH e commits assinados]] | 🔴 | 45 min | chaves SSH, assinatura, Verified |
| 07 | [[Projeto 07 - Pipeline de CI com GitHub Actions]] | 🟡 | 60 min | workflow, testes, matriz, check obrigatório |
| 08 | [[Projeto 08 - Publicar site com GitHub Pages]] | 🟡 | 40 min | Pages por branch e por Actions |
| 09 | [[Projeto 09 - Contribuir via fork em projeto open source]] | 🟡 | 60–90 min | fork, `upstream`, PR externo |
| 10 | [[Projeto 10 - Automatizar releases com tags]] | 🔴 | 60 min | tags, SemVer, release automática |
| 11 | [[Projeto 11 - Issues, labels e Project para planejar trabalho]] *(extra)* | 🟡 | 60 min | issues, labels, milestones, Projects |
| 12 | [[Projeto 12 - Hooks e Conventional Commits automatizados]] *(extra)* | 🔴 | 60 min | hooks, `pre-commit`, validação de PR |

## Ordem sugerida e dependências
```mermaid
flowchart TD
    P1[01 Primeiro repositório] --> P2[02 Conflito de merge]
    P1 --> P3[03 Feature branch + PR]
    P2 --> P4[04 Rebase interativo]
    P4 --> P5[05 Reflog]
    P3 --> P6[06 SSH e assinatura]
    P3 --> P7[07 CI com Actions]
    P7 --> P8[08 GitHub Pages]
    P3 --> P9[09 Fork e open source]
    P7 --> P10[10 Releases automáticas]
    P3 --> P11[11 Issues e Projects]
    P7 --> P12[12 Hooks e Conventional Commits]
    P12 --> P10
```

## Trilhas de projetos
| Trilha | Projetos |
|---|---|
| 🟢 **Iniciante** | 01 → 02 → 03 |
| 🟡 **Colaborador** | 03 → 04 → 05 → 09 → 11 |
| 🔴 **Automação e DevOps** | 07 → 08 → 10 → 12 |
| 🔐 **Segurança** | 06 → 12 |

Relação com as [[Trilha de aprendizado - Git e GitHub]].

## Matriz: projeto × pasta do vault
| Projeto | Pastas relacionadas |
|---|---|
| 01 | [[MOC 03 - Fluxo Básico]], [[MOC 07 - Repositórios Remotos]] |
| 02 | [[MOC 04 - Branches e Merge]] |
| 03 | [[MOC 09 - Pull Requests e Code Review]], [[MOC 10 - Fluxos de Trabalho]] |
| 04 | [[MOC 05 - Rebase e Histórico]] |
| 05 | [[MOC 06 - Desfazendo Mudanças]] |
| 06 | [[MOC 13 - Segurança]] |
| 07 | [[MOC 12 - GitHub Actions]] |
| 08 | [[MOC 08 - GitHub Fundamentos]] |
| 09 | [[MOC 08 - GitHub Fundamentos]], [[MOC 09 - Pull Requests e Code Review]] |
| 10 | [[MOC 07 - Repositórios Remotos]], [[MOC 15 - Boas Práticas]] |
| 11 | [[MOC 11 - Issues e Projects]] |
| 12 | [[MOC 14 - Git Avançado]], [[MOC 15 - Boas Práticas]] |

## Como aproveitar melhor
1. **Digite** os comandos; não apenas copie.
2. Use um **repositório novo** por projeto (laboratórios são descartáveis).
3. Faça os **desafios extras** quando o básico estiver fácil.
4. Quebre as coisas de propósito, depois use [[MOC 16 - Solução de Problemas]].
5. Publique os resultados no seu GitHub como **portfólio** ([[Perfil README e portfólio]]).

> [!tip] Substitua os marcadores
> Nos exemplos, troque `SEU-USUARIO` pelo seu usuário do GitHub e os dados da "Ana Souza" pelos seus.

> [!warning] Cuidado com repositórios reais
> Os comandos destrutivos (`reset --hard`, `clean`, `push --force`) devem ser praticados **apenas em laboratórios**.

## Checklist de conclusão
- [ ] Concluí ao menos os 10 projetos principais
- [ ] Publiquei 3 ou mais projetos no meu GitHub
- [ ] Contribuí com um projeto de terceiros
- [ ] Tenho um site no ar e uma release automática

> [!tip] Próxima pasta
> Teste o que aprendeu: [[MOC 18 - Exercícios]].

---
⬅️ Voltar à [[Home - Git e GitHub]] · Anterior: [[MOC 16 - Solução de Problemas]]
