---
titulo: "Instalar Git no Windows"
aliases:
  - "Git Windows"
  - "Git for Windows"
tags:
  - "gitgithub"
  - "fundamentos"
tipo: "guia"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[Instalar Git no Linux]]"
  - "[[Instalar Git no macOS]]"
  - "[[Verificar a instalação]]"
  - "[[Terminal básico para Git]]"
---
# Instalar Git no Windows

## Opção 1: instalador oficial (recomendada para iniciantes)
1. Baixe o **Git for Windows** em [git-scm.com/download/win](https://git-scm.com/download/win).
2. Execute o instalador. Ele também instala o **Git Bash** (terminal estilo Linux).
3. Nas telas de opções, estas escolhas são seguras:

| Tela | Escolha sugerida |
|---|---|
| Editor padrão | O seu editor preferido (ex.: Visual Studio Code) |
| Nome da branch inicial | **Override → `main`** |
| Ajuste do PATH | *Git from the command line and also from 3rd-party software* |
| HTTPS | OpenSSL ou o padrão oferecido |
| Fim de linha | *Checkout Windows-style, commit Unix-style* (equivale a `core.autocrlf=true`) |
| Terminal do Git Bash | MinTTY (padrão) |
| Credenciais | **Git Credential Manager** |

4. Conclua e abra o **Git Bash** pelo menu Iniciar.

## Opção 2: winget (linha de comando)
```powershell
winget install --id Git.Git -e --source winget
```
Feche e reabra o terminal depois da instalação para o PATH ser atualizado.

## Opção 3: outros gerenciadores
```powershell
# Chocolatey
choco install git

# Scoop
scoop install git
```

## Opção 4: WSL (Windows Subsystem for Linux)
Se você usa WSL, instale o Git **dentro** da distribuição Linux (veja [[Instalar Git no Linux]]). O Git do Windows e o Git do WSL são instalações separadas, com configurações separadas.

## Verificação
```bash
$ git --version
git version 2.47.0.windows.1
```
O número muda conforme a versão instalada. Detalhes em [[Verificar a instalação]].

## Erros comuns
> [!warning] `git` não é reconhecido como comando
> Mensagem: `'git' is not recognized as an internal or external command` (ou `The term 'git' is not recognized...` no PowerShell).
> **Causa:** terminal aberto antes da instalação, ou Git fora do PATH.
> **Solução:** feche e reabra o terminal; se persistir, reinstale escolhendo a opção de PATH indicada acima.

> [!tip] Fim de linha
> Windows usa CRLF e Linux/macOS usam LF. A opção sugerida evita ruídos nos diffs. Veja [[MOC 02 - Configuração]].

Próximo: [[Verificar a instalação]]

---
⬅️ Voltar ao MOC: [[MOC 01 - Fundamentos]]
