---
titulo: "MOC 02 - Configuração"
aliases: []
tags:
  - "gitgithub"
  - "configuracao"
tipo: "moc"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[Home - Git e GitHub]]"
  - "[[MOC 01 - Fundamentos]]"
  - "[[MOC 03 - Fluxo Básico]]"
---
# MOC 02 - Configuração

> [!abstract] Objetivo da pasta
> Deixar o Git pronto para uso: identidade, editor, branch padrão, aliases e fim de linha.

## Notas
| Nota | Conteúdo |
|---|---|
| [[git config]] | O comando que lê e grava toda a configuração |
| [[Níveis de configuração]] | system, global, local, worktree e `includeIf` |
| [[Configurar identidade]] | `user.name`, `user.email` e e-mail no GitHub |
| [[Configurar o editor padrão]] | `core.editor` e como sair do Vim |
| [[Branch padrão e opções iniciais]] | `init.defaultBranch` e opções recomendadas |
| [[Aliases do Git]] | Atalhos para comandos frequentes |
| [[O arquivo .gitconfig]] | Formato e exemplo completo do arquivo |
| [[Line endings e .gitattributes]] | CRLF vs LF e normalização |

## Roteiro rápido (5 minutos)
```bash
git config --global user.name "Seu Nome"
git config --global user.email "voce@exemplo.com"
git config --global init.defaultBranch main
git config --global core.editor "code --wait"
git config --global core.autocrlf input   # Windows: true
git config --global --list
```

```mermaid
flowchart LR
    A[Identidade] --> B[Editor]
    B --> C[Branch padrão]
    C --> D[Fim de linha]
    D --> E[Aliases]
    E --> F((Pronto para commitar))
```

## Checklist de conclusão
- [ ] `git config --global --list` mostra nome e e-mail
- [ ] Sei de qual nível vem cada valor (`--show-origin`)
- [ ] Meu editor abre e espera ao rodar `git commit`
- [ ] Escolhi o tratamento de fim de linha da minha plataforma

> [!tip] Próxima pasta
> Com tudo configurado, siga para [[MOC 03 - Fluxo Básico]].

---
⬅️ Voltar à [[Home - Git e GitHub]] · Anterior: [[MOC 01 - Fundamentos]]
