---
titulo: "git diff"
aliases:
  - "Ver diferenças"
tags:
  - "gitgithub"
  - "fluxo-basico"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[git status]]"
  - "[[git add]]"
  - "[[git commit]]"
  - "[[git show]]"
---
# git diff

> [!info] Para que serve
> Mostra **o que mudou**, linha a linha, entre duas áreas ou dois pontos do histórico.

## Sintaxe
```bash
git diff [<opções>] [<commit>] [<commit>] [-- <caminho>]
```

## O que cada forma compara
```mermaid
flowchart LR
    W[Diretório de trabalho] -- "git diff" --> S[Staging]
    S -- "git diff --staged" --> H[Último commit HEAD]
    W -- "git diff HEAD" --> H
```

| Comando | Compara |
|---|---|
| `git diff` | Diretório de trabalho × staging (mudanças **não preparadas**) |
| `git diff --staged` (ou `--cached`) | Staging × último commit (o que **entrará** no commit) |
| `git diff HEAD` | Diretório de trabalho × último commit (tudo) |
| `git diff A B` | Commit/branch A × B |
| `git diff main..feature` | Diferença entre as pontas de duas branches |
| `git diff main...feature` | O que `feature` mudou desde o ancestral comum com `main` |

## Opções úteis
| Opção | Efeito |
|---|---|
| `--stat` | Resumo por arquivo, sem as linhas |
| `--name-only` | Apenas nomes dos arquivos alterados |
| `--name-status` | Nomes com tipo da mudança (A, M, D) |
| `-w` | Ignora diferenças de espaço em branco |
| `--word-diff` | Destaca por palavra, não por linha |
| `-- <caminho>` | Limita a um arquivo ou pasta |

## Exemplo real
```bash
$ git diff
diff --git a/README.md b/README.md
index 3b18e51..a9d4f2c 100644
--- a/README.md
+++ b/README.md
@@ -1,2 +1,3 @@
 # Meu projeto
 Projeto de estudos de Git.
+Autora: Ana Souza
```

**Como ler**
- `--- a/...` e `+++ b/...`: versão antiga (a) e nova (b).
- `@@ -1,2 +1,3 @@`: trecho que começa na linha 1; eram 2 linhas, agora são 3.
- Linhas com `+` foram **adicionadas**; com `-`, **removidas**; sem sinal, contexto.

**Resumo**
```bash
$ git diff --stat
 README.md | 1 +
 login.py  | 8 ++++++--
 2 files changed, 7 insertions(+), 2 deletions(-)
```

**Entre branches**
```bash
$ git diff main...feature --name-status
M	app.py
A	login.py
```

## Erros comuns
> [!warning] `git diff` não mostra nada
> Possíveis causas: (1) as mudanças já estão no staging — use `git diff --staged`; (2) o arquivo é novo/não rastreado — `git diff` ignora arquivos untracked; (3) nada mudou de fato.

> [!warning] Saída longa presa na tela
> O diff abre num paginador. Use `q` para sair.

> [!warning] `fatal: ambiguous argument 'x': unknown revision or path not in the working tree`
> O Git não achou o commit/branch/arquivo `x`. Se for caminho, use `--` antes dele: `git diff -- x`.

## Dicas
> [!tip] Revise antes de commitar
> `git diff --staged` é a revisão final do que vai para o histórico.

> [!tip] Ferramenta visual
> `git difftool` abre o diff no seu editor/ferramenta (VS Code, Meld...).

Próximo: [[git log]]

---
⬅️ Voltar ao MOC: [[MOC 03 - Fluxo Básico]]
