---
titulo: "Erros de repositório e arquivos"
aliases:
  - "index.lock"
  - "dubious ownership"
  - "not a git repository"
tags:
  - "gitgithub"
  - "solucao-de-problemas"
  - "github"
tipo: "guia"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Anatomia da pasta .git]]"
  - "[[Arquivo gitignore]]"
  - "[[Line endings e .gitattributes]]"
  - "[[git clean]]"
---
# Erros de repositório e arquivos

## `fatal: not a git repository (or any of the parent directories): .git`
**Causa:** você não está dentro de um repositório (ou a pasta `.git` foi apagada).
**Solução**
```bash
$ pwd                     # onde estou?
$ cd /caminho/do/projeto
$ git init                # se for um projeto novo
```
Se apagou `.git` sem querer: restaure de backup ou reclone do remoto.

## `fatal: detected dubious ownership in repository at '/caminho'`
```text
fatal: detected dubious ownership in repository at '/home/ana/projeto'
To add an exception for this directory, call:

	git config --global --add safe.directory /home/ana/projeto
```
**Causa:** a pasta pertence a **outro usuário** (comum em discos externos, WSL/Windows, contêineres, servidores).
**Solução:** se você **confia** na pasta, rode o comando sugerido. Evite `safe.directory '*'` em máquinas compartilhadas.

## `fatal: Unable to create '.../.git/index.lock': File exists.`
```text
fatal: Unable to create '/home/ana/projeto/.git/index.lock': File exists.

Another git process seems to be running in this repository...
```
**Causa:** outro processo Git está rodando (editor, IDE, terminal), **ou** um processo anterior travou e deixou o arquivo de trava.
**Solução**
```bash
$ ps aux | grep git                  # há Git rodando? Feche-o
$ rm -f .git/index.lock              # só se tiver certeza de que não há processo ativo
```
> [!warning] Não apague o lock com outro Git em execução
> Pode corromper o index.

## `error: object file ... is empty` / `fatal: loose object ... is corrupt`
**Causa:** objeto corrompido (queda de energia, disco cheio, sincronização por nuvem).
**Solução**
```bash
$ git fsck --full
# se o repositório tem remoto:
$ mv .git/objects/ab/cdef1234... /tmp/        # move o objeto corrompido
$ git fetch origin                            # recupera do remoto
$ git fsck --full
```
Se não resolver: faça backup da pasta, reclone e copie suas edições locais. **Evite** deixar repositórios dentro de pastas sincronizadas por nuvem (Dropbox, OneDrive).

## `error: unable to create file ...: Filename too long` (Windows)
**Causa:** limite de 260 caracteres de caminho.
**Solução**
```bash
$ git config --global core.longpaths true
```
Habilite também *caminhos longos* no Windows (Política de Grupo ou `LongPathsEnabled` no registro) e clone em uma pasta curta (`C:\dev`).

## `error: unable to unlink old '...': Permission denied` / `Invalid argument`
**Causa:** arquivo aberto em outro programa (IDE, antivírus), ou nome inválido no sistema de arquivos (ex.: `aux`, `con`, `:` no Windows).
**Solução:** feche programas que usam o arquivo; renomeie arquivos com nomes inválidos em outro sistema.

## Todos os arquivos aparecem como modificados (fim de linha)
```bash
$ git diff --stat           # linhas mudadas, mas "iguais" visualmente
$ git ls-files --eol
```
**Solução:** defina `.gitattributes` (`* text=auto`) e `core.autocrlf`, depois:
```bash
$ git add --renormalize .
$ git commit -m "Normaliza fins de linha"
```
([[Line endings e .gitattributes]])

## Mudanças de permissão (`old mode 100644 new mode 100755`)
```text
diff --git a/script.sh b/script.sh
old mode 100644
new mode 100755
```
**Causa:** sistemas de arquivos que não preservam permissões Unix (Windows/WSL, FAT).
**Solução:** `git config core.fileMode false` (neste repositório). Para tornar um script executável **no Git**: `git update-index --chmod=+x script.sh`.

## Arquivo `.gitignore` não funciona
**Causa:** o arquivo **já estava rastreado**, a regra está errada ou fora do lugar.
```bash
$ git check-ignore -v caminho/arquivo      # qual regra se aplica?
$ git rm --cached caminho/arquivo          # para de rastrear
$ git commit -m "Remove arquivo do rastreamento"
```
([[Arquivo gitignore]])

## Renomear só maiúsculas/minúsculas não é detectado (Windows/macOS)
**Causa:** sistemas de arquivos **insensíveis a maiúsculas**.
**Solução**
```bash
$ git mv readme.md README.md
# se reclamar:
$ git mv readme.md temp.md && git mv temp.md README.md
```

## Pasta vazia não vai para o repositório
O Git não versiona pastas vazias. Crie um `.gitkeep` dentro dela.

## Submódulo vazio depois do clone
`git submodule update --init --recursive` ([[Submódulos do Git]]).

## Repositório enorme / lento
Veja [[Desempenho e tamanho do repositório]].

## "Perdi arquivos que nunca commitei"
Sem commit/stash, o Git não tem como recuperar. Procure em lixeira, backups, histórico local do editor (VS Code: *Timeline*). Prevenção: commits frequentes e push regular.

Próximo: [[Erros de branches e HEAD]]

---
⬅️ Voltar ao MOC: [[MOC 16 - Solução de Problemas]]
