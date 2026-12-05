---
titulo: "O que é controle de versão"
aliases:
  - "Version control"
  - "VCS"
  - "Controle de versões"
tags:
  - "gitgithub"
  - "fundamentos"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[Tipos de sistemas de controle de versão]]"
  - "[[História do Git]]"
  - "[[Git vs GitHub]]"
---
# O que é controle de versão

> [!info] Definição
> **Controle de versão** é um sistema que registra as mudanças feitas em arquivos ao longo do tempo, permitindo recuperar versões antigas, comparar alterações e colaborar sem sobrescrever o trabalho dos outros.

## O problema que ele resolve
Sem controle de versão, surgem pastas assim:

```text
relatorio.docx
relatorio_v2.docx
relatorio_v2_final.docx
relatorio_v2_final_REVISADO.docx
relatorio_v2_final_REVISADO_agora_vai.docx
```

Perguntas sem resposta nesse cenário: *quem mudou o quê? quando? por quê? como voltar ao que funcionava ontem?*

## O que um sistema de controle de versão oferece
| Recurso | Benefício |
|---|---|
| **Histórico completo** | Cada alteração fica registrada com autor, data e mensagem |
| **Reversão** | Voltar a qualquer ponto do passado |
| **Colaboração** | Várias pessoas trabalham em paralelo no mesmo projeto |
| **Ramificação (branches)** | Experimentar ideias sem afetar a versão estável |
| **Auditoria** | Descobrir quando e por que algo mudou (`git log`, `git blame`) |
| **Backup distribuído** | Cada cópia do repositório contém todo o histórico |

## Conceitos-chave
- **Repositório**: o projeto + todo o seu histórico.
- **Commit**: um ponto salvo no histórico (um "snapshot" com mensagem).
- **Branch**: uma linha independente de desenvolvimento.
- **Merge**: a junção de duas linhas de desenvolvimento.

```mermaid
flowchart LR
    A((Commit 1<br/>Primeira versão)) --> B((Commit 2<br/>Adiciona login))
    B --> C((Commit 3<br/>Corrige bug))
    C --> D((Commit 4<br/>Novo layout))
```

> [!example] Uma analogia
> Pense no controle de versão como o histórico de edições de um documento online, mas com superpoderes: você decide **quando** salvar cada ponto, **descreve** o que mudou e pode manter **várias versões paralelas** do mesmo documento.

> [!tip] Serve só para código?
> Não. Funciona melhor com arquivos de texto (código, Markdown, configurações, até este vault do Obsidian). Arquivos binários grandes exigem cuidados — veja [[MOC 14 - Git Avançado]] (Git LFS).

Próximo: [[Tipos de sistemas de controle de versão]]

---
⬅️ Voltar ao MOC: [[MOC 01 - Fundamentos]]
