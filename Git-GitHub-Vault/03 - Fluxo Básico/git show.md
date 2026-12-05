---
titulo: "git show"
aliases:
  - "Ver um commit"
tags:
  - "gitgithub"
  - "fluxo-basico"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[git log]]"
  - "[[git diff]]"
  - "[[Anatomia da pasta .git]]"
---
# git show

> [!info] Para que serve
> Exibe **um objeto** do Git — normalmente um commit com sua mensagem e o diff que ele introduziu.

## Sintaxe
```bash
git show [<opções>] [<objeto>]            # padrão: HEAD
git show <commit>:<caminho>               # conteúdo de um arquivo naquele commit
```

## Opções principais
| Forma | O que faz |
|---|---|
| `git show` | Último commit |
| `git show <hash>` | Um commit específico |
| `git show HEAD~2` | O antepenúltimo commit (2 antes de HEAD) |
| `git show --stat` | Só o resumo de arquivos |
| `git show --name-only` | Só os nomes dos arquivos |
| `git show <tag>` | Uma tag (com mensagem, se anotada) |
| `git show <commit>:<arquivo>` | Conteúdo do arquivo em outro ponto do histórico |

## Exemplos reais
**1. Último commit**
```bash
$ git show
commit 7d1e4b2c9a3f8e5d6b1c0a9f8e7d6c5b4a392817 (HEAD -> main)
Author: Ana Souza <ana@exemplo.com>
Date:   Wed Nov 18 10:42:15 2026 -0300

    Adiciona tela de login

diff --git a/login.py b/login.py
new file mode 100644
index 0000000..5c2b1a4
--- /dev/null
+++ b/login.py
@@ -0,0 +1,3 @@
+def login(usuario, senha):
+    return usuario == "admin"
+
```

**2. Um commit mais antigo, só resumo**
```bash
$ git show 3f2a9c1 --stat
commit 3f2a9c1d8e7b6a5f4e3d2c1b0a9f8e7d6c5b4a39
Author: Ana Souza <ana@exemplo.com>
Date:   Tue Nov 17 16:05:41 2026 -0300

    Adiciona README

 README.md | 1 +
 1 file changed, 1 insertion(+)
```

**3. Arquivo em uma versão antiga**
```bash
$ git show HEAD~1:README.md
# Meu projeto
```

## Notação de revisões
| Sintaxe | Significado |
|---|---|
| `HEAD` | Commit atual |
| `HEAD~1` ou `HEAD~` | Pai do commit atual |
| `HEAD~3` | Três commits atrás (seguindo o primeiro pai) |
| `HEAD^2` | Segundo pai (em merges) |
| `main@{yesterday}` | Onde a `main` estava ontem (via reflog) |

## Erros comuns
> [!warning] `fatal: ambiguous argument 'abc': unknown revision or path not in the working tree.`
> Hash ou nome inexistente. Confira com `git log --oneline`.

> [!warning] `fatal: path 'x' exists on disk, but not in 'HEAD'`
> O arquivo existe na pasta, mas não naquele commit. Confira o nome e o commit.

## Dicas
> [!tip] `git show` vs `git diff`
> `show` mostra **um commit**; `diff` compara **dois pontos** quaisquer.

> [!tip] Recuperar uma versão antiga sem checkout
> `git show <commit>:<arquivo> > velho.txt`

Próximo: [[Arquivo gitignore]]

---
⬅️ Voltar ao MOC: [[MOC 03 - Fluxo Básico]]
