---
titulo: "Git vs GitHub"
aliases:
  - "Diferença entre Git e GitHub"
tags:
  - "gitgithub"
  - "fundamentos"
  - "git"
  - "github"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[GitHub vs GitLab vs Bitbucket]]"
  - "[[Repositório local e remoto]]"
  - "[[MOC 08 - GitHub Fundamentos]]"
---
# Git vs GitHub

> [!info] Em uma frase
> **Git** é a ferramenta de controle de versão que roda no seu computador. **GitHub** é um serviço na internet que hospeda repositórios Git e adiciona recursos de colaboração.

## Diferenças
| | **Git** | **GitHub** |
|---|---|---|
| O que é | Software de controle de versão | Plataforma web de hospedagem e colaboração |
| Onde roda | Na sua máquina | Na nuvem (github.com) |
| Funciona offline | ✅ | ❌ (precisa de internet) |
| Criado por | Linus Torvalds (2005) | Fundado em 2008; hoje pertence à Microsoft |
| Interface | Linha de comando (e GUIs) | Site, aplicativos, API |
| Obrigatório? | Sim, para usar GitHub com Git | Não: Git funciona sem GitHub |

## O que o GitHub acrescenta ao Git
- Hospedagem de repositórios remotos
- **Pull Requests** e revisão de código
- **Issues** e **Projects** para planejamento
- **Actions** para automação e CI/CD
- **Pages** para publicar sites
- Gestão de permissões, equipes e organizações
- Segurança: Dependabot, varredura de segredos, 2FA

```mermaid
flowchart LR
    subgraph Local[Seu computador - Git]
        WT[Diretório de trabalho] --> ST[Staging] --> REPO[(Repositório local)]
    end
    subgraph Nuvem[GitHub]
        REM[(Repositório remoto)]
        PR[Pull Requests]
        ISS[Issues]
        ACT[Actions]
    end
    REPO -- git push --> REM
    REM -- git pull / fetch --> REPO
    REM --- PR
    REM --- ISS
    REM --- ACT
```

> [!example] Analogia
> Git é o **motor** do carro; o GitHub é a **estrada com pedágio, oficina e estacionamento** onde muita gente se encontra. Você pode ter motor sem estrada, mas a estrada não anda sem motor.

> [!warning] Erro frequente de iniciante
> Instalar o Git **não** cria conta no GitHub, e criar conta no GitHub **não** instala o Git. São duas etapas separadas.

Próximo: [[GitHub vs GitLab vs Bitbucket]]

---
⬅️ Voltar ao MOC: [[MOC 01 - Fundamentos]]
