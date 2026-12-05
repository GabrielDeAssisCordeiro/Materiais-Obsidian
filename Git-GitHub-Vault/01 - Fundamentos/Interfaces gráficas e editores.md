---
titulo: "Interfaces gráficas e editores"
aliases:
  - "GUI"
  - "Ferramentas gráficas"
tags:
  - "gitgithub"
  - "fundamentos"
tipo: "guia"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[Terminal básico para Git]]"
  - "[[Git vs GitHub]]"
  - "[[Verificar a instalação]]"
---
# Interfaces gráficas e editores

Aprender pela linha de comando dá a melhor compreensão do que acontece, mas as interfaces gráficas ajudam a **visualizar** o histórico e a resolver conflitos.

| Ferramenta | Plataforma | Destaque |
|---|---|---|
| **Visual Studio Code** (Source Control) | Windows, Linux, macOS | Integrado ao editor; diffs e resolução de conflitos |
| **GitHub Desktop** | Windows, macOS | Simples; focado em quem usa GitHub |
| **GitKraken** | Windows, Linux, macOS | Grafo de commits visual |
| **Sourcetree** | Windows, macOS | Interface completa e gratuita |
| **Git GUI / gitk** | Vêm com o Git | Básicos, sem instalação extra |
| **lazygit** | Terminal (TUI) | Interface no terminal, rápida para quem gosta de teclado |
| **GitHub CLI (`gh`)** | Windows, Linux, macOS | Pull Requests, issues e Actions pelo terminal |

```mermaid
flowchart LR
    T[Terminal<br/>git] --> N[Núcleo do Git]
    G[GUIs<br/>VS Code, GitKraken...] --> N
    H[GitHub CLI<br/>gh] --> GH[(GitHub)]
```

> [!tip] Recomendação
> Use o terminal para aprender e a interface gráfica para **visualizar** (grafo de branches, diffs, conflitos). Quando a GUI se confundir, você saberá o que fazer na linha de comando.

> [!info] `gitk`
> Para ver o grafo sem instalar nada: dentro de um repositório, rode `gitk --all`.

Próximo: [[MOC 02 - Configuração]]

---
⬅️ Voltar ao MOC: [[MOC 01 - Fundamentos]]
