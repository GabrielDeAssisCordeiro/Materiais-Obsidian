---
titulo: "git log"
aliases:
  - "Histórico de commits"
tags:
  - "gitgithub"
  - "fluxo-basico"
  - "historico"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[git show]]"
  - "[[git commit]]"
  - "[[git diff]]"
  - "[[MOC 04 - Branches e Merge]]"
---
# git log

> [!info] Para que serve
> Lista o **histórico de commits**, do mais recente para o mais antigo.

## Sintaxe
```bash
git log [<opções>] [<revisão>] [-- <caminho>]
```

## Opções principais
| Opção | O que faz |
|---|---|
| `--oneline` | Uma linha por commit (hash curto + mensagem) |
| `--graph` | Desenha o grafo de branches e merges |
| `--decorate` | Mostra branches e tags nos commits |
| `--all` | Inclui todas as branches, não só a atual |
| `-n <N>` ou `-<N>` | Limita a N commits |
| `--stat` | Mostra arquivos alterados em cada commit |
| `-p` | Mostra o diff de cada commit |
| `--author="nome"` | Filtra por autor |
| `--since="2 weeks ago"` / `--until` | Filtra por data |
| `--grep="texto"` | Filtra pela mensagem |
| `-S"texto"` | Commits que adicionaram/removeram aquele texto |
| `--follow -- arquivo` | Histórico de um arquivo, mesmo renomeado |
| `--pretty=format:"..."` | Formato personalizado |

## Exemplos reais
**1. Formato padrão**
```bash
$ git log
commit 7d1e4b2c9a3f8e5d6b1c0a9f8e7d6c5b4a392817 (HEAD -> main, origin/main)
Author: Ana Souza <ana@exemplo.com>
Date:   Wed Nov 18 10:42:15 2026 -0300

    Adiciona tela de login

commit 3f2a9c1d8e7b6a5f4e3d2c1b0a9f8e7d6c5b4a39
Author: Ana Souza <ana@exemplo.com>
Date:   Tue Nov 17 16:05:41 2026 -0300

    Adiciona README
```

**2. Compacto**
```bash
$ git log --oneline
7d1e4b2 (HEAD -> main, origin/main) Adiciona tela de login
3f2a9c1 Adiciona README
```

**3. Com grafo (após um merge)**
```bash
$ git log --oneline --graph --decorate --all
*   a1b2c3d (HEAD -> main) Merge branch 'feature'
|\
| * 9e8d7c6 (feature) Implementa busca
* | 5f4e3d2 Corrige typo
|/
* 3f2a9c1 Adiciona README
```

**4. Filtros**
```bash
$ git log --author="Ana" --since="1 week ago" --oneline
$ git log --grep="login" --oneline
$ git log -3 --stat
$ git log --oneline -- README.md
```

**5. Formato personalizado**
```bash
$ git log --pretty=format:"%h | %an | %ad | %s" --date=short
7d1e4b2 | Ana Souza | 2026-11-18 | Adiciona tela de login
3f2a9c1 | Ana Souza | 2026-11-17 | Adiciona README
```
Códigos: `%h` hash curto, `%an` autor, `%ad` data, `%s` assunto.

**6. Comparar branches**
```bash
$ git log main..feature --oneline      # commits que só a feature tem
9e8d7c6 Implementa busca
```

## Erros comuns
> [!warning] `fatal: your current branch 'main' does not have any commits yet`
> O repositório não tem commits ainda. Faça o primeiro [[git commit]].

> [!warning] Preso no paginador
> Pressione `q` para sair. Para desativar por uma execução: `git --no-pager log`.

> [!warning] Não vejo os commits de outra branch
> `git log` mostra só a branch atual; use `--all` para ver todas.

## Dicas
> [!tip] O alias que todo mundo cria
> `git config --global alias.lg "log --oneline --graph --decorate --all"` ([[Aliases do Git]]).

> [!tip] Procurar quando algo surgiu
> `git log -S"nome_da_funcao" --oneline` encontra o commit que introduziu (ou removeu) aquele trecho.

Próximo: [[git show]]

---
⬅️ Voltar ao MOC: [[MOC 03 - Fluxo Básico]]
