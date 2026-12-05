---
titulo: "Configurar o editor padrão"
aliases:
  - "core.editor"
  - "Editor do commit"
tags:
  - "gitgithub"
  - "configuracao"
tipo: "guia"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[git config]]"
  - "[[O arquivo .gitconfig]]"
  - "[[Interfaces gráficas e editores]]"
---
# Configurar o editor padrão

Quando você roda `git commit` sem `-m`, `git rebase -i` ou resolve certas operações, o Git abre um **editor de texto** para você escrever a mensagem. Por padrão costuma ser o **Vim**, e muita gente fica "presa" nele.

## Definir o seu editor
```bash
# Visual Studio Code
$ git config --global core.editor "code --wait"

# Nano (simples, no terminal)
$ git config --global core.editor "nano"

# Vim
$ git config --global core.editor "vim"

# Notepad++ (Windows, caminho no estilo Git Bash)
$ git config --global core.editor "'C:/Program Files/Notepad++/notepad++.exe' -multiInst -notabbar -nosession -noPlugin"
```

> [!warning] `--wait` é essencial em editores gráficos
> O Git precisa **esperar** você fechar o arquivo. Sem `--wait`, o VS Code abre e volta imediatamente, e o Git conclui que a mensagem está vazia: `Aborting commit due to empty commit message.`

## Ordem de decisão do Git
1. Variável de ambiente `GIT_EDITOR`
2. Configuração `core.editor`
3. Variável `VISUAL`
4. Variável `EDITOR`
5. Padrão do sistema (geralmente `vi`)

## Testando
```bash
$ git config --global core.editor
code --wait
$ git commit          # abre o VS Code com o arquivo COMMIT_EDITMSG
```

## Saindo do Vim (se cair nele)
| Objetivo | Teclas |
|---|---|
| Começar a digitar | `i` |
| Salvar e sair | `Esc`, depois `:wq` e `Enter` |
| Sair sem salvar | `Esc`, depois `:q!` e `Enter` |

> [!tip] Mensagens curtas dispensam o editor
> `git commit -m "Mensagem curta"` não abre editor algum. Use o editor quando quiser escrever corpo e contexto (veja [[MOC 15 - Boas Práticas]]).

Próximo: [[Branch padrão e opções iniciais]]

---
⬅️ Voltar ao MOC: [[MOC 02 - Configuração]]
