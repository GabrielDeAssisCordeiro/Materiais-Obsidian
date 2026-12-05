---
titulo: "Como o Git pensa: snapshots"
aliases:
  - "Modelo de objetos do Git"
  - "Objetos do Git"
tags:
  - "gitgithub"
  - "fundamentos"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[As três áreas do Git]]"
  - "[[Hashes SHA e integridade]]"
  - "[[História do Git]]"
---
# Como o Git pensa: snapshots

> [!info] Ideia central
> O Git não guarda "diferenças entre versões". Ele guarda **fotografias (snapshots)** do projeto inteiro a cada commit. Arquivos que não mudaram são apenas referenciados, não duplicados.

## Deltas vs snapshots
Sistemas baseados em **deltas** registram, para cada arquivo, a lista de mudanças ao longo do tempo. O Git registra, a cada commit, **o estado de todos os arquivos** e reaproveita o que não mudou.

```mermaid
flowchart LR
    subgraph C1[Commit 1]
        a1[A]; b1[B]; c1[C]
    end
    subgraph C2[Commit 2]
        a2[A1]; b2[B]; c2[C]
    end
    subgraph C3[Commit 3]
        a3[A1]; b3[B1]; c3[C]
    end
    C1 --> C2 --> C3
```
No Commit 2 só o arquivo A mudou (A1); B e C são os mesmos objetos do commit anterior.

## Os quatro tipos de objeto
Tudo no Git é um **objeto** identificado por um hash.

| Objeto | O que guarda |
|---|---|
| **blob** | O conteúdo de um arquivo |
| **tree** | Um diretório: lista de nomes apontando para blobs e outras trees |
| **commit** | Aponta para uma tree (o snapshot), para o(s) commit(s) pai(s), autor e mensagem |
| **tag** (anotada) | Rótulo permanente apontando para um objeto, com mensagem |

```mermaid
flowchart TD
    C[commit 9fceb02<br/>mensagem, autor, pai] --> T[tree<br/>raiz do projeto]
    T --> B1[blob<br/>README.md]
    T --> B2[blob<br/>app.py]
    T --> T2[tree<br/>src/]
    T2 --> B3[blob<br/>util.py]
```

## Histórico como grafo
Cada commit aponta para o seu pai. Um merge tem **dois pais**. O resultado é um grafo acíclico dirigido (DAG).

```mermaid
gitGraph
    commit id: "A"
    commit id: "B"
    branch feature
    checkout feature
    commit id: "C"
    commit id: "D"
    checkout main
    commit id: "E"
    merge feature id: "M"
```

## Branches e HEAD são só ponteiros
- Uma **branch** é um arquivo minúsculo com o hash do commit mais recente dela.
- **HEAD** aponta para a branch (ou commit) em que você está.

> [!tip] Por isso é barato
> Criar uma branch é escrever 41 bytes em um arquivo. Não há cópia de arquivos, e é por isso que o Git incentiva branches para tudo.

Próximo: [[As três áreas do Git]]

---
⬅️ Voltar ao MOC: [[MOC 01 - Fundamentos]]
