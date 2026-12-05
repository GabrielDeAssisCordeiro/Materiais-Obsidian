---
titulo: "Branch padrão e opções iniciais"
aliases:
  - "init.defaultBranch"
  - "Opções recomendadas"
tags:
  - "gitgithub"
  - "configuracao"
  - "branches"
tipo: "guia"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[git config]]"
  - "[[Configurar identidade]]"
  - "[[MOC 04 - Branches e Merge]]"
---
# Branch padrão e opções iniciais

## Definir `main` como branch inicial
Desde o Git 2.28, é possível escolher o nome da branch criada por `git init`:

```bash
$ git config --global init.defaultBranch main
```

Agora todo `git init` cria a branch `main`:

```bash
$ git init projeto
Initialized empty Git repository in /home/ana/projeto/.git/
$ cd projeto
$ git branch --show-current
main
```
> [!info] Sem passar pela configuração
> `git init -b main` define o nome só naquela chamada.

## Repositório antigo com `master`?
```bash
$ git branch -m master main
```
Se o repositório já estiver publicado, avise a equipe e atualize o remoto e a branch padrão no GitHub (veja [[MOC 07 - Repositórios Remotos]]).

## Pacote de configurações iniciais recomendadas
```bash
git config --global user.name "Seu Nome"
git config --global user.email "voce@exemplo.com"
git config --global init.defaultBranch main
git config --global core.editor "code --wait"
```

## Outras opções muito úteis
| Chave | Valor | Efeito |
|---|---|---|
| `pull.ff` | `only` | `git pull` só avança se for fast-forward; evita merges acidentais |
| `pull.rebase` | `true` ou `false` | Define se o `pull` usa rebase ou merge (evita o aviso de branches divergentes) |
| `push.autoSetupRemote` | `true` | O primeiro `git push` já cria o vínculo com a branch remota (Git 2.37+) |
| `fetch.prune` | `true` | Remove referências a branches remotas já apagadas |
| `rerere.enabled` | `true` | Lembra como você resolveu um conflito e reaplica automaticamente |
| `merge.conflictStyle` | `zdiff3` | Mostra o ancestral comum nos marcadores de conflito (Git 2.35+) |
| `commit.verbose` | `true` | Mostra o diff no editor ao escrever a mensagem |
| `core.autocrlf` | `true`/`input` | Tratamento de fim de linha (veja [[Line endings e .gitattributes]]) |

```bash
$ git config --global push.autoSetupRemote true
$ git config --global fetch.prune true
$ git config --global pull.rebase false
```

> [!warning] Divergência no `pull`
> Se você vir `hint: You have divergent branches and need to specify how to reconcile them.`, o Git está pedindo que você escolha entre merge e rebase. Defina `pull.rebase` (ou `pull.ff`) uma vez e o aviso some.

> [!tip] Revise sua configuração de tempos em tempos
> `git config --global --list` mostra tudo; remova o que não usa.

Próximo: [[Aliases do Git]]

---
⬅️ Voltar ao MOC: [[MOC 02 - Configuração]]
