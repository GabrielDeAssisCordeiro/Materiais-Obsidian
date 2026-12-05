---
titulo: "Anatomia da pasta .git"
aliases:
  - "Pasta .git"
  - "Estrutura interna do Git"
  - ".git"
tags:
  - "gitgithub"
  - "fluxo-basico"
  - "fundamentos"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[As três áreas do Git]]"
  - "[[Hashes SHA e integridade]]"
  - "[[Como o Git pensa - snapshots]]"
  - "[[git init]]"
---
# Anatomia da pasta .git

A pasta `.git` **é** o repositório: contém todo o histórico e a configuração. O restante do projeto é apenas o diretório de trabalho.

## Estrutura
```text
meu-projeto/
├── .git/
│   ├── HEAD              ← aponta para a branch atual
│   ├── config            ← configuração local do repositório
│   ├── description       ← usado por interfaces web antigas
│   ├── index             ← o staging (área de preparação)
│   ├── hooks/            ← scripts de exemplo (*.sample)
│   ├── info/
│   │   └── exclude       ← ignores pessoais do repositório
│   ├── logs/             ← histórico do reflog
│   ├── objects/          ← banco de objetos (blobs, trees, commits, tags)
│   │   ├── 3f/2a9c1...
│   │   ├── info/
│   │   └── pack/         ← objetos compactados
│   └── refs/
│       ├── heads/        ← branches locais
│       ├── remotes/      ← branches remotas rastreadas
│       └── tags/         ← tags
├── README.md
└── login.py
```
Alguns itens (como `logs/`) só existem depois dos primeiros commits.

## Explorando na prática
```bash
$ cat .git/HEAD
ref: refs/heads/main

$ cat .git/refs/heads/main
7d1e4b2c9a3f8e5d6b1c0a9f8e7d6c5b4a392817
```
`HEAD` aponta para a branch `main`, e a branch `main` é um arquivo com o hash do último commit.

**Tipo e conteúdo de um objeto**
```bash
$ git cat-file -t HEAD
commit

$ git cat-file -p HEAD
tree 9c4d1e8a7b6f5e4d3c2b1a09f8e7d6c5b4a39281
parent 3f2a9c1d8e7b6a5f4e3d2c1b0a9f8e7d6c5b4a39
author Ana Souza <ana@exemplo.com> 1795000000 -0300
committer Ana Souza <ana@exemplo.com> 1795000000 -0300

Adiciona tela de login
```

**A tree (o diretório) do commit**
```bash
$ git cat-file -p HEAD^{tree}
100644 blob 2b0c8f5a1d3e4f6a7b8c9d0e1f2a3b4c5d6e7f80	README.md
100644 blob 5c2b1a4e9f8d7c6b5a4938271605f4e3d2c1b0a9	login.py
```

**O index (staging)**
```bash
$ git ls-files --stage
100644 2b0c8f5a1d3e4f6a7b8c9d0e1f2a3b4c5d6e7f80 0	README.md
100644 5c2b1a4e9f8d7c6b5a4938271605f4e3d2c1b0a9 0	login.py
```

**Onde ficam os objetos**
Os dois primeiros caracteres do hash viram o nome da pasta; o restante, o nome do arquivo:
```text
.git/objects/7d/1e4b2c9a3f8e5d6b1c0a9f8e7d6c5b4a392817
```
(Os hashes desta nota são ilustrativos; os seus serão diferentes.)

## Arquivos especiais que aparecem durante operações
| Arquivo | Quando aparece |
|---|---|
| `ORIG_HEAD` | Após operações que movem HEAD (merge, reset, rebase) |
| `MERGE_HEAD` | Durante um merge em andamento |
| `FETCH_HEAD` | Após `git fetch` |
| `COMMIT_EDITMSG` | Última mensagem de commit escrita no editor |
| `packed-refs` | Referências compactadas |

## Relação com os três tipos de objeto
```mermaid
flowchart LR
    HEAD[".git/HEAD<br/>ref: refs/heads/main"] --> BR[".git/refs/heads/main<br/>7d1e4b2..."]
    BR --> CM["objeto commit"]
    CM --> TR["objeto tree"]
    TR --> BL1["blob README.md"]
    TR --> BL2["blob login.py"]
    CM -. pai .-> CP["commit anterior"]
```

## Erros comuns
> [!warning] Apagar a pasta `.git`
> Remove **todo o histórico**: o projeto vira uma pasta comum. Sem backup ou remoto, não há volta.

> [!warning] Editar arquivos de `.git` à mão
> Pode corromper o repositório. Use comandos do Git. Para verificar a integridade: `git fsck`.

> [!warning] Clonar com a pasta `.git` dentro de outro repositório
> Se `git status` na pasta de cima mostrar a pasta inteira como "untracked", você criou um repositório aninhado.

## Dicas
> [!tip] Backup simples
> Copiar a pasta do projeto **com** o `.git` preserva tudo, inclusive o histórico.

> [!tip] Curiosidade
> `git count-objects -vH` mostra quantos objetos e quanto espaço o repositório usa.

Próximo: [[git rm e git mv]]

---
⬅️ Voltar ao MOC: [[MOC 03 - Fluxo Básico]]
