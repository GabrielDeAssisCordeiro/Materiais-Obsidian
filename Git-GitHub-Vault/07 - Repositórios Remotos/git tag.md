---
titulo: "git tag"
aliases:
  - "Versionar com tags"
tags:
  - "gitgithub"
  - "remoto"
  - "release"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[Releases com tags e GitHub Releases]]"
  - "[[git push]]"
  - "[[git log]]"
  - "[[MOC 15 - Boas Práticas]]"
  - "[[Tags]]"
---
# git tag

> [!info] Para que serve
> Cria **rótulos permanentes** em commits específicos — normalmente marcando **versões** (`v1.0.0`). Diferente de uma branch, uma tag **não se move**.

## Tipos
| | **Leve** (*lightweight*) | **Anotada** (*annotated*) |
|---|---|---|
| O que é | Só um nome apontando para o commit | Objeto completo: autor, data, mensagem |
| Comando | `git tag v1.0.0` | `git tag -a v1.0.0 -m "msg"` |
| Recomendada para | Marcadores temporários | **Releases** |
| Pode ser assinada | Não | Sim (`-s`) |

## Sintaxe
```bash
git tag [-a | -s] <nome> [<commit>] [-m "<mensagem>"]
git tag [-l [<padrão>]]
git tag -d <nome>
git push <remoto> <nome>
```

## Opções principais
| Comando | O que faz |
|---|---|
| `git tag` / `git tag -l` | Lista as tags |
| `git tag -l "v1.*"` | Lista por padrão |
| `git tag -a v1.0.0 -m "msg"` | Cria tag anotada |
| `git tag v1.0.0-rc1` | Cria tag leve |
| `git tag -a v0.9.0 3f2a9c1` | Marca um commit antigo |
| `git tag -s v1.0.0 -m "msg"` | Tag **assinada** (GPG/SSH) |
| `git tag -d v1.0.0` | Apaga localmente |
| `git push origin v1.0.0` | Envia uma tag |
| `git push --tags` | Envia todas as tags |
| `git push origin --delete v1.0.0` | Apaga no remoto |
| `git describe` | Descreve o commit pela tag mais próxima |

## Exemplos reais
**1. Criar tag anotada**
```bash
$ git tag -a v1.0.0 -m "Primeira versão estável"
$ git tag
v1.0.0
```

**2. Ver os detalhes**
```bash
$ git show v1.0.0
tag v1.0.0
Tagger: Ana Souza <ana@exemplo.com>
Date:   Wed Nov 18 12:00:00 2026 -0300

Primeira versão estável

commit 7d1e4b2c9a3f8e5d6b1c0a9f8e7d6c5b4a392817 (HEAD -> main, tag: v1.0.0)
Author: Ana Souza <ana@exemplo.com>
Date:   Wed Nov 18 10:42:15 2026 -0300

    Adiciona tela de login
```

**3. Enviar para o GitHub**
```bash
$ git push origin v1.0.0
To github.com:anasouza/meu-projeto.git
 * [new tag]         v1.0.0 -> v1.0.0
```
> [!warning] `git push` **não envia tags** sozinho
> Você precisa enviá-las explicitamente (`git push origin <tag>` ou `--tags`).

**4. Marcar um commit do passado**
```bash
$ git tag -a v0.9.0 3f2a9c1 -m "Versão beta"
```

**5. Olhar o código da tag**
```bash
$ git switch --detach v1.0.0
HEAD is now at 7d1e4b2 Adiciona tela de login
```
Para trabalhar a partir dela: `git switch -c hotfix/1.0.1 v1.0.0`.

**6. Apagar (local e remota)**
```bash
$ git tag -d v1.0.0
Deleted tag 'v1.0.0' (was 4d5e6f7)
$ git push origin --delete v1.0.0
```

**7. Descrever o estado atual**
```bash
$ git describe --tags
v1.0.0-3-ga1b2c3d
```
Significa: 3 commits depois da `v1.0.0`, no commit `a1b2c3d`.

## Erros comuns
> [!warning] `fatal: tag 'v1.0.0' already exists`
> Já existe. Escolha outro nome ou apague a antiga. Para mover uma tag (evite se já publicada): `git tag -f v1.0.0 <commit>`.

> [!warning] Tag não aparece no GitHub
> Esqueceu de enviar: `git push origin <tag>`.

> [!warning] Mover tags já publicadas
> Quem já baixou a tag antiga fica com a versão errada. Em releases, **crie uma nova versão**.

## Dicas
> [!tip] Versionamento semântico
> Use `vMAIOR.MENOR.PATCH` (ex.: `v2.1.3`). Detalhes em [[MOC 15 - Boas Práticas]].

> [!tip] Use tags anotadas em releases
> Elas guardam quem criou e quando. O GitHub as mostra na aba de Releases ([[Releases com tags e GitHub Releases]]).

## Veja também

- [[Tags]]

Próximo: [[Releases com tags e GitHub Releases]]

---
⬅️ Voltar ao MOC: [[MOC 07 - Repositórios Remotos]]
