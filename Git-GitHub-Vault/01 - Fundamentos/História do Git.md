---
titulo: "História do Git"
aliases:
  - "Origem do Git"
  - "Linus Torvalds e o Git"
tags:
  - "gitgithub"
  - "fundamentos"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[Tipos de sistemas de controle de versão]]"
  - "[[Git vs GitHub]]"
  - "[[GitHub vs GitLab vs Bitbucket]]"
---
# História do Git

## Origem (2005)
Até 2005, o desenvolvimento do **kernel Linux** usava uma ferramenta proprietária distribuída, o **BitKeeper**. Quando a relação entre a comunidade e a empresa por trás da ferramenta se desfez, **Linus Torvalds** decidiu criar um sistema próprio, em abril de 2005.

### Objetivos de projeto
- **Velocidade**
- Design simples
- Suporte forte a desenvolvimento **não linear** (milhares de branches paralelas)
- Totalmente **distribuído**
- Capaz de lidar com projetos enormes, como o kernel Linux

Pouco depois, **Junio Hamano** assumiu a manutenção do projeto, papel que exerce até hoje.

## Linha do tempo
```mermaid
flowchart LR
    A[1972<br/>SCCS] --> B[1982<br/>RCS]
    B --> C[1990<br/>CVS]
    C --> D[2000<br/>Subversion]
    D --> E[2005<br/>Git e Mercurial]
    E --> F[2008<br/>GitHub e Bitbucket]
    F --> G[2011<br/>GitLab]
    G --> H[2018<br/>Microsoft compra o GitHub]
    H --> I[2019<br/>git switch e restore]
    I --> J[2020<br/>Branch padrão main]
```

| Ano | Marco |
|---|---|
| 2005 | Primeira versão do Git, escrita por Linus Torvalds |
| 2008 | Lançamento do GitHub |
| 2018 | Microsoft anuncia a compra do GitHub |
| 2019 | Git 2.23 introduz `git switch` e `git restore` |
| 2020 | Git 2.28 adiciona `init.defaultBranch`; o GitHub passa a usar `main` em novos repositórios |

> [!info] Por que `main` e não `master`?
> Historicamente a branch inicial se chamava `master`. A partir de 2020, a comunidade e o GitHub migraram para `main` como padrão em novos repositórios. Neste material **usamos sempre `main`**. Repositórios antigos ainda podem usar `master`.

## Git hoje
- É o sistema de controle de versão mais usado do mundo.
- É **software livre** (licença GPLv2).
- Evolui constantemente; consulte as notas de versão em [git-scm.com](https://git-scm.com).

> [!tip] Curiosidade
> O Git foi concebido para ser rápido o bastante para aplicar dezenas de patches por segundo. Essa obsessão por desempenho explica muitas decisões de design, como os [[Como o Git pensa - snapshots|snapshots]] e o uso de [[Hashes SHA e integridade|hashes]].

Próximo: [[Como o Git pensa - snapshots]]

---
⬅️ Voltar ao MOC: [[MOC 01 - Fundamentos]]
