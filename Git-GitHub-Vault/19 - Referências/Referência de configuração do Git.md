---
titulo: "Referência de configuração do Git"
aliases:
  - "Opções do git config"
  - "Chaves de configuração"
tags:
  - "gitgithub"
  - "referencia"
  - "configuracao"
tipo: "referencia"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[git config]]"
  - "[[O arquivo .gitconfig]]"
  - "[[Branch padrão e opções iniciais]]"
---
# Referência de configuração do Git

Chaves mais úteis (use `git config [--global] <chave> <valor>`). Lista completa: `git help config`.

## Identidade e editor
| Chave | Exemplo | Efeito |
|---|---|---|
| `user.name` | `"Ana Souza"` | Nome dos commits |
| `user.email` | `ana@exemplo.com` | E-mail dos commits |
| `core.editor` | `"code --wait"` | Editor para mensagens/rebase |
| `commit.template` | `~/.gitmessage` | Modelo de mensagem |
| `commit.verbose` | `true` | Mostra o diff ao escrever a mensagem |

## Branches e comportamento
| Chave | Valor sugerido | Efeito |
|---|---|---|
| `init.defaultBranch` | `main` | Branch inicial de `git init` |
| `pull.rebase` | `false` / `true` | Merge ou rebase no `pull` |
| `pull.ff` | `only` | `pull` só com fast-forward |
| `merge.ff` | `only` | Impede merges não fast-forward por acidente |
| `push.autoSetupRemote` | `true` | 1º `push` cria o upstream |
| `push.default` | `simple` | Padrão seguro |
| `fetch.prune` | `true` | Remove refs remotas apagadas |
| `rebase.autoSquash` | `true` | `--autosquash` por padrão |
| `rebase.autoStash` | `true` | Guarda edições durante o rebase |
| `rerere.enabled` | `true` | Reaproveita resoluções de conflito |
| `merge.conflictStyle` | `zdiff3` | Mostra o ancestral nos conflitos |
| `diff.algorithm` | `histogram` | Diffs mais legíveis |
| `help.autocorrect` | `prompt` | Sugere o comando certo (Git 2.46+) |

## Arquivos, fim de linha e permissões
| Chave | Valor | Efeito |
|---|---|---|
| `core.autocrlf` | `true` (Windows) / `input` (Linux, macOS) | Conversão de fim de linha |
| `core.longpaths` | `true` | Caminhos longos no Windows |
| `core.fileMode` | `false` | Ignora mudanças de permissão |
| `core.excludesFile` | `~/.gitignore_global` | `.gitignore` global |
| `core.hooksPath` | `.githooks` | Pasta de hooks versionada |
| `core.fsmonitor` | `true` | Acelera `status` |
| `core.untrackedCache` | `true` | Acelera `status` |
| `safe.directory` | `/caminho` | Confia em uma pasta de outro dono |

## Autenticação e assinatura
| Chave | Valor | Efeito |
|---|---|---|
| `credential.helper` | `manager` / `osxkeychain` / `cache` | Guarda credenciais HTTPS |
| `commit.gpgsign` | `true` | Assina todos os commits |
| `tag.gpgsign` | `true` | Assina tags |
| `user.signingkey` | ID da chave GPG ou caminho da `.pub` | Chave de assinatura |
| `gpg.format` | `ssh` | Assinar com SSH |
| `gpg.ssh.allowedSignersFile` | `~/.config/git/allowed_signers` | Verificação local |

## Submódulos e LFS
| Chave | Valor | Efeito |
|---|---|---|
| `submodule.recurse` | `true` | Comandos acompanham submódulos |
| `push.recurseSubmodules` | `check` | Impede push sem enviar submódulos |

## Aliases
```ini
[alias]
	st = status -sb
	sw = switch
	lg = log --oneline --graph --decorate --all
	unstage = restore --staged
	last = log -1 HEAD --stat
```

## Exemplo de `~/.gitconfig` recomendado
```ini
[user]
	name = Ana Souza
	email = ana@exemplo.com
[init]
	defaultBranch = main
[core]
	editor = code --wait
	autocrlf = input
[pull]
	ff = only
[push]
	autoSetupRemote = true
[fetch]
	prune = true
[rerere]
	enabled = true
[merge]
	conflictStyle = zdiff3
[commit]
	verbose = true
[alias]
	st = status -sb
	lg = log --oneline --graph --decorate --all
```

## Descobrir de onde vem um valor
```bash
$ git config --show-origin --get user.email
file:/home/ana/.gitconfig	ana@exemplo.com
$ git config --list --show-scope
```

Veja também: [[Níveis de configuração]], [[Aliases do Git]], [[Line endings e .gitattributes]].

---
⬅️ Voltar ao MOC: [[MOC 19 - Referências]]
