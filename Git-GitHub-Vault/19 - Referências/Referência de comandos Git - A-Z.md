---
titulo: "Referência de comandos Git - A-Z"
aliases:
  - "Comandos A-Z"
  - "Índice de comandos"
  - "Referência de comandos Git (A-Z)"
tags:
  - "gitgithub"
  - "referencia"
tipo: "referencia"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[Cheat Sheet - Comandos essenciais]]"
  - "[[Referência de configuração do Git]]"
  - "[[Links oficiais e recursos]]"
---
# Referência de comandos Git - A-Z

> [!abstract] Como usar
> Lista alfabética dos comandos abordados no vault, com link para a nota detalhada. Para o manual completo de qualquer comando: `git help <comando>`.

| Comando | O que faz | Opções-chave | Nota |
|---|---|---|---|
| `git add` | Prepara alterações para o próximo commit | `-p`, `-A`, `-u`, `-n` | [[git add]] |
| `git bisect` | Encontra o commit que introduziu um bug | `start`, `good`, `bad`, `run`, `reset` | [[git bisect]] |
| `git blame` | Mostra quem alterou cada linha | `-L`, `-w`, `-C` | [[git blame e busca no histórico]] |
| `git branch` | Lista, cria, renomeia e apaga branches | `-a`, `-vv`, `-m`, `-d`, `-D` | [[git branch]] |
| `git checkout` | Troca de branch/restaura arquivos (uso antigo) | Prefira `switch` e `restore` | [[git checkout - legado]] |
| `git cherry-pick` | Copia o efeito de commits para a branch atual | `-x`, `-n`, `-m` | [[git cherry-pick]] |
| `git clean` | Remove arquivos não rastreados | `-n`, `-f`, `-d`, `-x` | [[git clean]] |
| `git clone` | Copia um repositório remoto | `--depth`, `--branch`, `--filter` | [[git clone]] |
| `git commit` | Grava um snapshot no histórico | `-m`, `-a`, `--amend`, `-S` | [[git commit]] |
| `git config` | Lê e grava configurações | `--global`, `--list`, `--show-origin` | [[git config]] |
| `git describe` | Descreve um commit pela tag mais próxima | `--tags` | [[Comandos úteis do dia a dia]] |
| `git diff` | Mostra diferenças | `--staged`, `--stat`, `A..B`, `A...B` | [[git diff]] |
| `git fetch` | Baixa novidades do remoto sem integrar | `--all`, `--prune`, `--tags` | [[git fetch]] |
| `git grep` | Busca texto no código versionado | `-n` | [[git blame e busca no histórico]] |
| `git init` | Cria um repositório | `-b`, `--bare` | [[git init]] |
| `git log` | Lista o histórico | `--oneline`, `--graph`, `-S`, `-p` | [[git log]] |
| `git lfs` | Versiona arquivos grandes | `track`, `ls-files`, `migrate` | [[Git LFS]] |
| `git merge` | Integra branches | `--no-ff`, `--squash`, `--abort` | [[git merge]] |
| `git mv` | Move/renomeia arquivos | — | [[git rm e git mv]] |
| `git pull` | Fetch + integração | `--rebase`, `--ff-only` | [[git pull]] |
| `git push` | Envia commits ao remoto | `-u`, `--force-with-lease`, `--delete` | [[git push]] |
| `git rebase` | Reaplica commits sobre outra base | `-i`, `--onto`, `--abort` | [[git rebase]] |
| `git reflog` | Registro dos movimentos de HEAD | `HEAD@{n}` | [[git reflog]] |
| `git remote` | Gerencia remotos | `-v`, `add`, `set-url` | [[git remote]] |
| `git reset` | Move a branch e ajusta staging/arquivos | `--soft`, `--mixed`, `--hard` | [[git reset]] |
| `git restore` | Restaura arquivos e tira do staging | `--staged`, `--source` | [[git restore]] |
| `git revert` | Desfaz um commit com novo commit | `-m 1`, `-n` | [[git revert]] |
| `git rm` | Remove arquivos do projeto e do rastreamento | `--cached`, `-r` | [[git rm e git mv]] |
| `git shortlog` | Resumo de contribuições por autor | `-sn` | [[Comandos úteis do dia a dia]] |
| `git show` | Exibe um objeto (commit, tag) | `--stat`, `<commit>:<arquivo>` | [[git show]] |
| `git sparse-checkout` | Materializa só algumas pastas | `set`, `list`, `disable` | [[Sparse-checkout e clones parciais]] |
| `git stash` | Guarda edições temporariamente | `push -u`, `pop`, `list` | [[git stash]] |
| `git status` | Estado do repositório | `-s`, `-b` | [[git status]] |
| `git submodule` | Repositórios dentro de repositórios | `add`, `update --init` | [[Submódulos do Git]] |
| `git switch` | Troca/cria branches | `-c`, `-` | [[git switch]] |
| `git tag` | Cria rótulos (versões) | `-a`, `-d`, `-s` | [[git tag]] |
| `git worktree` | Vários diretórios de trabalho | `add`, `list`, `remove` | [[git worktree]] |

## Referências de revisões
| Notação | Significado |
|---|---|
| `HEAD` | Commit atual |
| `HEAD~N` | N commits antes (primeiro pai) |
| `HEAD^2` | Segundo pai (em merges) |
| `main..feature` | Commits que estão em `feature` e não em `main` |
| `main...feature` | Diferença simétrica (desde o ancestral comum) |
| `@{u}` | Upstream da branch atual |
| `ORIG_HEAD` | HEAD antes da última operação "grande" |
| `main@{yesterday}` | Onde a `main` estava ontem (reflog) |
| `v1.0.0` | Tag |
| `origin/main` | Branch de rastreamento remoto |

## Comandos "encanamento" (plumbing) úteis para entender o Git
| Comando | Uso |
|---|---|
| `git cat-file -p <objeto>` | Mostra o conteúdo de um objeto |
| `git cat-file -t <objeto>` | Mostra o tipo (blob, tree, commit, tag) |
| `git hash-object` | Calcula/grava o hash de um conteúdo |
| `git ls-files --stage` | Mostra o index |
| `git rev-parse` | Resolve nomes em hashes e caminhos |
| `git ls-tree` | Lista o conteúdo de uma tree |
| `git fsck` | Verifica a integridade |

Veja [[Anatomia da pasta .git]] e [[Como o Git pensa - snapshots]].

## Onde aprender mais
- Cheatsheets: [[Cheat Sheet - Comandos essenciais]], [[Cheat Sheet - Branches, merge e rebase]], [[Cheat Sheet - Desfazer e recuperar]]
- Opções de configuração: [[Referência de configuração do Git]]
- Links oficiais: [[Links oficiais e recursos]]

---
⬅️ Voltar ao MOC: [[MOC 19 - Referências]]
