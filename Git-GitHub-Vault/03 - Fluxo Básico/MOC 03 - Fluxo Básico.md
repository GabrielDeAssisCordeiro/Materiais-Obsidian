---
titulo: "MOC 03 - Fluxo Básico"
aliases: []
tags:
  - "gitgithub"
  - "fluxo-basico"
tipo: "moc"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[Home - Git e GitHub]]"
  - "[[MOC 02 - Configuração]]"
  - "[[MOC 04 - Branches e Merge]]"
---
# MOC 03 - Fluxo Básico

> [!abstract] Objetivo da pasta
> Dominar o ciclo local do Git: criar ou clonar um repositório, acompanhar mudanças, registrar commits, consultar o histórico e entender o que há dentro de `.git`.

## Comandos
| Nota | Para que serve |
|---|---|
| [[git init]] | Criar um repositório |
| [[git clone]] | Copiar um repositório remoto |
| [[git status]] | Ver o estado atual |
| [[git add]] | Preparar mudanças (staging) |
| [[git commit]] | Gravar um snapshot no histórico |
| [[git diff]] | Ver o que mudou |
| [[git log]] | Consultar o histórico |
| [[git show]] | Examinar um commit |
| [[git rm e git mv]] | Remover e renomear arquivos |

## Conceitos e guias
| Nota | Conteúdo |
|---|---|
| [[Arquivo gitignore]] | O que não versionar e como |
| [[Anatomia da pasta .git]] | HEAD, refs, objects, index |
| [[Ciclo básico de trabalho]] | Fluxo completo com sessão de exemplo |

## Visão geral
```mermaid
flowchart LR
    I[git init / clone] --> E[Editar]
    E --> S[git status / diff]
    S --> A[git add]
    A --> C[git commit]
    C --> L[git log / show]
    L --> E
```

## Cola rápida
```bash
git init -b main          # novo repositório
git status -sb            # estado resumido
git add -p                # escolher trechos
git commit -m "mensagem"  # gravar
git diff --staged         # revisar o que vai entrar
git log --oneline --graph # histórico compacto
```

## Checklist de conclusão
- [ ] Criei um repositório e fiz pelo menos 3 commits
- [ ] Sei ler a saída de `git status` e `git diff`
- [ ] Sei montar um commit com `git add -p`
- [ ] Criei um `.gitignore` adequado ao meu projeto
- [ ] Consigo explicar o que são `HEAD`, `refs` e `objects`

> [!tip] Próxima pasta
> Hora de trabalhar em linhas paralelas: [[MOC 04 - Branches e Merge]].

---
⬅️ Voltar à [[Home - Git e GitHub]] · Anterior: [[MOC 02 - Configuração]]
