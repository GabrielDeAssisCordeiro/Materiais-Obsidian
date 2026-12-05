---
titulo: "Submódulos do Git"
aliases:
  - "git submodule"
  - "Submodules"
tags:
  - "gitgithub"
  - "git-avancado"
tipo: "conceito"
nivel: "avancado"
criado: "2026-11-18"
relacionados:
  - "[[git clone]]"
  - "[[git add]]"
  - "[[git status]]"
---
# Submódulos do Git

> [!info] Para que serve
> Um **submódulo** inclui **outro repositório Git** dentro do seu, **fixado em um commit específico**. Útil para bibliotecas compartilhadas, temas e *vendor code*.

## Como funciona
O repositório "pai" guarda apenas: (1) o **endereço** do submódulo em `.gitmodules` e (2) o **hash do commit** que deve ser usado.

```mermaid
flowchart TD
    P[Repositório pai] --> G[".gitmodules<br/>(path + url)"]
    P --> L["libs/util → commit 3f2a9c1<br/>(ponteiro)"]
    L -. aponta para .-> S[(Repositório util)]
```

## Sintaxe
```bash
git submodule add <url> [<caminho>]
git submodule update --init --recursive
git submodule status | foreach '<cmd>' | deinit
```

## Comandos principais
| Comando | O que faz |
|---|---|
| `git submodule add <url> [<caminho>]` | Adiciona |
| `git clone --recurse-submodules <url>` | Clona o pai **e** os submódulos |
| `git submodule update --init --recursive` | Baixa submódulos de um clone que não os trouxe |
| `git submodule status` | Mostra commit de cada um |
| `git submodule update --remote` | Atualiza para o commit mais novo da branch remota configurada |
| `git submodule foreach '<cmd>'` | Executa um comando em cada submódulo |
| `git submodule deinit` | Desativa (parte da remoção) |

## Exemplos reais
**1. Adicionar**
```bash
$ git submodule add https://github.com/org/util.git libs/util
Cloning into '/home/ana/projeto/libs/util'...
done.
$ git status -s
A  .gitmodules
A  libs/util
$ git commit -m "Adiciona submódulo libs/util"
```
`.gitmodules`:
```ini
[submodule "libs/util"]
	path = libs/util
	url = https://github.com/org/util.git
```

**2. Clonar já com submódulos**
```bash
$ git clone --recurse-submodules https://github.com/org/projeto.git
```
Se esqueceu:
```bash
$ git submodule update --init --recursive
Submodule 'libs/util' (https://github.com/org/util.git) registered for path 'libs/util'
Submodule path 'libs/util': checked out '3f2a9c1...'
```

**3. Atualizar a versão do submódulo**
```bash
$ cd libs/util
$ git switch main && git pull
$ cd ../..
$ git status -s
 M libs/util
$ git add libs/util
$ git commit -m "Atualiza util para a versão mais recente"
```
Ou, de fora: `git submodule update --remote libs/util`.

**4. Ver o estado**
```bash
$ git submodule status
 3f2a9c1d8e7b6a5f4e3d2c1b0a9f8e7d6c5b4a39 libs/util (v1.2.0)
```
Prefixos: `+` (commit diferente do registrado), `-` (não inicializado), `U` (conflito).

**5. Remover**
```bash
$ git submodule deinit -f libs/util
$ git rm -f libs/util
$ rm -rf .git/modules/libs/util
$ git commit -m "Remove submódulo libs/util"
```

## Dicas de rotina
```bash
$ git config --global submodule.recurse true            # checkout/pull atualizam os submódulos
$ git config --global push.recurseSubmodules check      # impede push sem enviar o submódulo
$ git pull --recurse-submodules
```

## Erros comuns
> [!warning] Pasta do submódulo vazia depois do clone
> Faltou `--recurse-submodules`. Rode `git submodule update --init --recursive`.

> [!warning] "Esqueci de dar push no submódulo"
> O pai aponta para um commit que **só existe na sua máquina**: os colegas recebem `fatal: remote error: upload-pack: not our ref`. **Sempre** envie o submódulo **antes** do pai.

> [!warning] HEAD destacado dentro do submódulo
> É o normal: o submódulo fica fixo em um commit. Para trabalhar nele, entre e faça `git switch <branch>`.

> [!warning] `git status` do pai mostra `modified: libs/util (new commits)`
> O submódulo avançou e o pai ainda aponta para o commit antigo. Faça `git add libs/util` + commit para registrar a nova versão.

## Alternativas
| Alternativa | Quando |
|---|---|
| **Gerenciador de pacotes** (pip, npm, Maven) | Dependências versionadas e publicadas |
| **`git subtree`** | Copiar o histórico do outro repo para dentro do seu, sem comandos extras para quem clona |
| **Monorepo** | Tudo em um só repositório ([[Monorepo vs multi-repo]]) |

> [!tip] Use com moderação
> Submódulos exigem disciplina da equipe. Se a biblioteca é publicável, prefira o gerenciador de pacotes.

Próximo: [[Git hooks]]

---
⬅️ Voltar ao MOC: [[MOC 14 - Git Avançado]]
