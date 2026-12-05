---
titulo: "Cheat Sheet - Comandos essenciais"
aliases:
  - "Cheatsheet Git básico"
  - "Cheatsheet - Comandos essenciais"
tags:
  - "gitgithub"
  - "referencia"
  - "cheat-sheet"
  - "fundamentos"
tipo: "referencia"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[Cheat Sheet - Branches, merge e rebase]]"
  - "[[Cheat Sheet - Desfazer e recuperar]]"
  - "[[Referência de comandos Git - A-Z]]"
---
# Cheat Sheet - Comandos essenciais

## Configurar (uma vez)
```bash
git config --global user.name "Seu Nome"
git config --global user.email "voce@exemplo.com"
git config --global init.defaultBranch main
git config --global core.editor "code --wait"
git config --global --list
```

## Criar e obter repositórios
```bash
git init -b main                 # novo repositório
git clone <url> [pasta]          # copiar um remoto
git clone --depth 1 <url>        # clone raso
```

## Ciclo diário
```bash
git status -sb                   # estado resumido
git diff                         # mudanças não preparadas
git add arquivo                  # preparar (git add -p para trechos)
git diff --staged                # revisar o que vai entrar
git commit -m "Mensagem"         # gravar
git log --oneline --graph --all  # histórico
git show <hash>                  # ver um commit
```

## Remotos
```bash
git remote -v
git remote add origin <url>
git fetch --prune
git pull --ff-only
git push -u origin <branch>
```

## Tabela-resumo
| Quero... | Comando |
|---|---|
| Ver o estado | `git status` |
| Preparar tudo | `git add .` |
| Preparar partes | `git add -p` |
| Commitar | `git commit -m "msg"` |
| Ver histórico compacto | `git log --oneline` |
| Ver o que mudou | `git diff` / `git diff --staged` |
| Baixar sem integrar | `git fetch` |
| Baixar e integrar | `git pull` |
| Enviar | `git push` |
| Ignorar arquivos | editar `.gitignore` |
| Remover arquivo | `git rm arquivo` |
| Renomear | `git mv antigo novo` |
| Marcar versão | `git tag -a v1.0.0 -m "msg"` |
| Ver quem mudou a linha | `git blame arquivo` |
| Guardar edições | `git stash` |

## Mapa de áreas
```mermaid
flowchart LR
    W[Diretório de trabalho] -- add --> S[Staging]
    S -- commit --> R[(Repositório local)]
    R -- push --> O[(Remoto)]
    O -- fetch --> R
    R -- "switch / restore" --> W
```

Detalhes: [[MOC 03 - Fluxo Básico]] · [[MOC 07 - Repositórios Remotos]] · [[MOC 02 - Configuração]]

---
⬅️ Voltar ao MOC: [[MOC 19 - Referências]]
