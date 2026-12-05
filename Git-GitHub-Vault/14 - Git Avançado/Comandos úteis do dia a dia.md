---
titulo: "Comandos úteis do dia a dia"
aliases:
  - "Cheatsheet avançado"
  - "Utilitários do Git"
tags:
  - "gitgithub"
  - "referencia"
  - "git-avancado"
tipo: "referencia"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[git log]]"
  - "[[git tag]]"
  - "[[Git LFS]]"
---
# Comandos úteis do dia a dia

Pequenos comandos que poupam tempo e resolvem problemas reais.

## Consultar
| Comando | O que faz | Exemplo de saída |
|---|---|---|
| `git rev-parse --show-toplevel` | Raiz do repositório | `/home/ana/meu-projeto` |
| `git rev-parse --abbrev-ref HEAD` | Nome da branch atual | `feature/busca` |
| `git rev-parse --short HEAD` | Hash curto do commit atual | `7d1e4b2` |
| `git ls-files` | Arquivos rastreados | `README.md` ... |
| `git ls-files --others --exclude-standard` | Arquivos não rastreados e não ignorados | `notas.txt` |
| `git describe --tags` | Descrição pela tag mais próxima | `v1.0.0-3-g7d1e4b2` |
| `git shortlog -sn` | Contribuições por autor | `42  Ana Souza` |
| `git count-objects -vH` | Tamanho do repositório | `size-pack: 1.20 MiB` |
| `git branch --contains <commit>` | Branches que contêm o commit | `main` |
| `git merge-base main feature` | Ancestral comum | `3f2a9c1...` |

```bash
$ git shortlog -sn
    42  Ana Souza
    17  João Lima
     5  Maria Costa
```

## Exportar
```bash
$ git archive --format=zip --output=release-v1.0.0.zip v1.0.0
$ git archive --format=tar.gz --prefix=meu-projeto/ -o fonte.tar.gz HEAD
```
Gera um arquivo com o conteúdo de um commit/tag, **sem** a pasta `.git`.

**Backup completo em um arquivo (`bundle`)**
```bash
$ git bundle create backup.bundle --all
Enumerating objects: 120, done.
...
$ git clone backup.bundle restaurado        # recupera o repositório depois
```

## Limpar e manter
| Comando | O que faz |
|---|---|
| `git fetch --prune` | Remove referências a branches remotas apagadas |
| `git branch --merged main` | Lista branches já integradas (candidatas a apagar) |
| `git remote prune origin` | Limpa referências remotas obsoletas |
| `git gc` | Coleta de lixo e compactação |
| `git maintenance start` | Agenda manutenção automática em segundo plano |
| `git fsck` | Verifica a integridade |

**Apagar todas as branches locais já mescladas na `main`** (com cuidado):
```bash
$ git branch --merged main | grep -vE '^\*|main' | xargs -r git branch -d
Deleted branch feature/login (was 9e8d7c6).
```

## Diferenças e comparações
```bash
$ git diff --stat main...feature          # o que a feature mudou desde a bifurcação
$ git diff --name-only HEAD~3            # arquivos mudados nos últimos 3 commits
$ git range-diff main old-feature new-feature   # compara versões de uma série de commits (após rebase)
$ git log --left-right --oneline main...feature
```

## Configurações que valem a pena
```bash
$ git config --global rerere.enabled true         # lembra resoluções de conflito
$ git config --global diff.algorithm histogram    # diffs mais legíveis
$ git config --global help.autocorrect prompt     # sugere o comando certo ao errar (Git 2.46+)
$ git config --global core.fsmonitor true         # acelera `git status` em repos grandes
$ git config --global core.untrackedCache true
```

> [!warning] Teste antes de automatizar remoções
> Comandos com `xargs` e `-D` são destrutivos. Rode a parte da listagem primeiro, confira, e só então execute.

> [!tip] Descoberta
> `git help -a` lista todos os comandos e `git help -g` os guias conceituais ([[Verificar a instalação]]).

Próximo: [[MOC 15 - Boas Práticas]]

---
⬅️ Voltar ao MOC: [[MOC 14 - Git Avançado]]
