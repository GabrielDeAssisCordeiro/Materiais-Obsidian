---
titulo: "git bisect"
aliases:
  - "Busca binária de bugs"
  - "bisect run"
tags:
  - "gitgithub"
  - "git-avancado"
  - "solucao-de-problemas"
tipo: "conceito"
nivel: "avancado"
criado: "2026-11-18"
relacionados:
  - "[[git log]]"
  - "[[git tag]]"
  - "[[git reset]]"
---
# git bisect

> [!info] Para que serve
> Encontra **qual commit introduziu um bug** usando **busca binária** no histórico: em vez de testar 1000 commits, você testa cerca de 10.

```mermaid
flowchart LR
    G["✅ bom<br/>v1.0.0"] --- M1["testa o meio"] --- M2["testa o meio<br/>do trecho restante"] --- B["❌ ruim<br/>HEAD"]
```

## Sintaxe
```bash
git bisect start [<ruim> [<bom>]]
git bisect good | bad | skip [<commit>]
git bisect run <comando>
git bisect reset
```

## Comandos principais
| Comando | O que faz |
|---|---|
| `git bisect start` | Inicia a sessão |
| `git bisect bad [<commit>]` | Marca como **com o bug** (padrão: o atual) |
| `git bisect good <commit>` | Marca como **sem o bug** |
| `git bisect skip` | Pula um commit que não dá para testar |
| `git bisect run <cmd>` | **Automatiza** com um script/teste |
| `git bisect log` | Mostra o histórico da sessão |
| `git bisect reset` | Encerra e volta à branch original |

(Há também `git bisect old` e `git bisect new`, úteis quando você procura algo além de "bug", como quando o desempenho melhorou.)

## Exemplos reais: passo a passo manual
```bash
$ git bisect start
status: waiting for both good and bad commits
$ git bisect bad                    # o commit atual tem o bug
status: waiting for good commit(s), bad commit known
$ git bisect good v1.0.0            # esta versão funcionava
Bisecting: 12 revisions left to test after this (roughly 4 steps)
[3c4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d] Refatora módulo de preços
```
O Git faz checkout de um commit no meio. **Teste** (rode o programa/testes) e informe:
```bash
$ git bisect good        # ou: git bisect bad
Bisecting: 6 revisions left to test after this (roughly 3 steps)
...
```
Ao final:
```text
a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0 is the first bad commit
commit a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0
Author: João Lima <joao@exemplo.com>
Date:   Mon Nov 9 14:20:00 2026 -0300

    Altera arredondamento de preços
```
Encerre:
```bash
$ git bisect reset
Previous HEAD position was a1b2c3d... Altera arredondamento de preços
Switched to branch 'main'
```

## Automatizando com `bisect run`
O comando deve terminar com **código de saída**:
| Código | Significado |
|---|---|
| `0` | Commit **bom** |
| `1` a `127` (exceto `125`) | Commit **ruim** |
| `125` | **Pular** (não dá para testar) |
| `≥ 128` | Aborta o bisect |

```bash
$ git bisect start HEAD v1.0.0
$ git bisect run pytest tests/test_precos.py -q
running 'pytest' 'tests/test_precos.py' '-q'
...
a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0 is the first bad commit
bisect found first bad commit
$ git bisect reset
```
Com script próprio (`teste.sh`):
```bash
#!/usr/bin/env bash
make build || exit 125        # não compila: pular
./app --calcula 10 | grep -q "10.50"
```
```bash
$ git bisect run ./teste.sh
```

## Erros comuns
> [!warning] Edições locais atrapalham
> Faça commit ou `git stash` antes de iniciar. O bisect troca de commit várias vezes.

> [!warning] Marcou errado
> Use `git bisect log > log.txt`, edite e `git bisect replay log.txt`; ou recomece com `git bisect reset`.

> [!warning] Bug intermitente
> O bisect assume resultado **determinístico**. Com testes instáveis, repita o teste várias vezes no script.

> [!warning] Clone raso
> Em clones `--depth`, o histórico pode não ter o commit bom. Rode `git fetch --unshallow`.

## Dicas
> [!tip] Commits pequenos facilitam
> Commits atômicos que sempre compilam ([[Commits atômicos e histórico limpo]]) tornam o bisect muito mais certeiro.

> [!tip] Depois de achar
> `git show <commit>` mostra a mudança; use [[git revert]] ou corrija o erro.

Próximo: [[git worktree]]

---
⬅️ Voltar ao MOC: [[MOC 14 - Git Avançado]]
