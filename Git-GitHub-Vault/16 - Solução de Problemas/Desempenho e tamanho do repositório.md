---
titulo: "Desempenho e tamanho do repositório"
aliases:
  - "Repositório lento"
  - "Repositório grande"
tags:
  - "gitgithub"
  - "solucao-de-problemas"
tipo: "guia"
nivel: "avancado"
criado: "2026-11-18"
relacionados:
  - "[[Sparse-checkout e clones parciais]]"
  - "[[Git LFS]]"
  - "[[Comandos úteis do dia a dia]]"
  - "[[Vazamento de segredos e credenciais]]"
---
# Desempenho e tamanho do repositório

## `git status` está lento
**Causas comuns**
1. Pastas enormes **não ignoradas** (`node_modules/`, `build/`, `.venv/`).
2. Repositório muito grande ou em disco de rede/nuvem.
3. Antivírus escaneando `.git`.

**Soluções**
```bash
$ git status --ignored | head            # o que está sendo varrido?
$ git config core.fsmonitor true         # monitor de arquivos (acelera muito)
$ git config core.untrackedCache true
$ git config feature.manyFiles true      # otimizações para muitos arquivos
```
Inclua as pastas pesadas no `.gitignore` ([[Arquivo gitignore]]) e exclua a pasta do projeto da varredura do antivírus.

## O clone demora ou ocupa muito espaço
```bash
$ git clone --depth 1 <url>                          # só o último commit
$ git clone --filter=blob:none <url>                 # clone parcial (blobs sob demanda)
$ git clone --filter=blob:none --sparse <url>        # + só algumas pastas
```
Veja [[Sparse-checkout e clones parciais]].

> [!warning] Clone raso limita o histórico
> `git log`, `blame` e `bisect` só enxergam o trecho baixado. `git fetch --unshallow` completa.

## Quanto o repositório ocupa e o que pesa?
```bash
$ git count-objects -vH
count: 120
size: 480.00 KiB
in-pack: 3200
packs: 2
size-pack: 85.40 MiB
...
```
**Arquivos maiores no histórico**
```bash
$ git rev-list --objects --all \
  | git cat-file --batch-check='%(objecttype) %(objectname) %(objectsize) %(rest)' \
  | awk '$1=="blob"' | sort -k3 -n -r | head -10
blob 4d7a5b1c... 215483392 assets/banner.psd
blob 9c8b7a6d... 52428800 dados/exportacao.csv
```
Mostra os 10 maiores blobs (tamanho em bytes e caminho).

## Removendo arquivos grandes do histórico
```bash
$ git filter-repo --strip-blobs-bigger-than 50M
```
ou por caminho (`--invert-paths --path assets/banner.psd`). Reescreve o histórico: faça backup, `push --force` e peça que todos reclonem ([[Vazamento de segredos e credenciais]], [[Reescrita segura do histórico]]).

Para arquivos que **precisam** ser versionados: [[Git LFS]].

## Manutenção
```bash
$ git gc                         # compacta objetos soltos
$ git gc --prune=now             # (cuidado: apaga objetos inalcançáveis, inclusive do reflog expirado)
$ git maintenance start          # agenda gc, commit-graph e prefetch em segundo plano
$ git fsck                       # verifica a integridade
```
> [!warning] Evite `git gc --aggressive`
> É lento e raramente compensa; `git maintenance` já faz o necessário.

## `git log`/`git blame` lentos
```bash
$ git commit-graph write --reachable       # acelera o log
$ git config core.commitGraph true
```

## `git push`/`fetch` lentos
- Use **SSH** ou HTTPS com compressão adequada.
- Evite enviar arquivos grandes por HTTPS (`http.postBuffer`).
- Em CI: `fetch-depth: 1` (clone raso) em `actions/checkout`.

## Repositório do Windows lento (WSL/Defender)
- Clone dentro do sistema de arquivos do **WSL** (`~/projetos`), não em `/mnt/c/...`.
- Exclua a pasta do repositório do Microsoft Defender (Windows).

## Prevenção
- `.gitignore` desde o primeiro commit.
- Revise tamanho dos arquivos antes de commitar (`git diff --stat --staged`).
- Dependências por gerenciador de pacotes, não versionadas.
- Dados/binários grandes em LFS ou armazenamento externo.
- Repositórios gigantes: monorepo com sparse ou divisão em vários repositórios ([[Monorepo vs multi-repo]]).

Próximo: [[Problemas no GitHub, Actions e Pages]]

---
⬅️ Voltar ao MOC: [[MOC 16 - Solução de Problemas]]
