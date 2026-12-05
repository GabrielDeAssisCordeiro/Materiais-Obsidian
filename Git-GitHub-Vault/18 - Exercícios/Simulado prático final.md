---
titulo: "Simulado prático final"
aliases:
  - "Prova prática"
tags:
  - "gitgithub"
  - "exercicios"
tipo: "exercicio"
nivel: "avancado"
criado: "2026-11-18"
relacionados:
  - "[[MOC 18 - Exercícios]]"
  - "[[MOC 17 - Projetos Práticos]]"
  - "[[Quiz - Conceitos de Git e GitHub]]"
---
# Simulado prático final

> [!abstract] Cenário
> Você vai criar **do zero** um pequeno projeto Python chamado `agenda-cli` e conduzi-lo como um projeto profissional: configuração, commits, branches, conflito, limpeza de histórico, publicação por SSH, CI, proteção de branch, PR com issue, release e recuperação de desastre.
> **Tempo sugerido:** 2 a 3 horas · **Pontuação:** 100 pontos · **Modo:** consulte apenas o vault e `git help`.

## Regras
1. Use um **repositório novo** (e uma pasta de laboratório).
2. Não abra o gabarito antes de tentar.
3. Troque `SEU-USUARIO` pelo seu usuário do GitHub.
4. Anote o tempo e os pontos.

## Mapa do simulado
```mermaid
flowchart LR
    T1[Config] --> T2[Commits]
    T2 --> T3[Feature + merge]
    T3 --> T4[Conflito]
    T4 --> T5[Rebase -i]
    T5 --> T6[GitHub via SSH]
    T6 --> T7[CI]
    T7 --> T8[Proteção + PR]
    T8 --> T9[Release]
    T9 --> T10[Reflog]
```

## Tarefas

### Tarefa 1 — Configuração *(5 pontos)*

Configure nome, e-mail, branch inicial `main` e o alias `lg` (log em grafo).

> [!success]- Gabarito
> ```bash
> git config --global user.name "Seu Nome"
> git config --global user.email "voce@exemplo.com"
> git config --global init.defaultBranch main
> git config --global alias.lg "log --oneline --graph --decorate --all"
> ```

### Tarefa 2 — Repositório e primeiros commits *(10 pontos)*

Crie `agenda-cli` com: (1) `README.md`; (2) `.gitignore` (ignorando `.venv/`, `__pycache__/` e `.env`); (3) `agenda.py` com uma função `adicionar(lista, item)`. Faça **3 commits** com mensagens em Conventional Commits.

> [!success]- Gabarito
> ```bash
> mkdir agenda-cli && cd agenda-cli && git init -b main
> echo "# Agenda CLI" > README.md
> git add README.md && git commit -m "docs: adiciona README"
> printf ".venv/\n__pycache__/\n.env\n" > .gitignore
> git add .gitignore && git commit -m "chore: adiciona .gitignore"
> printf "def adicionar(lista, item):\n    lista.append(item)\n    return lista\n" > agenda.py
> git add agenda.py && git commit -m "feat: adiciona função adicionar"
> ```
> Critérios: 3 commits, mensagens no padrão, `.gitignore` funcionando (`git check-ignore -v .env`).

### Tarefa 3 — Feature com merge sem fast-forward *(10 pontos)*

Crie `feature/listar` com a função `listar(lista)`, commit, e integre na `main` com **commit de merge** (mesmo que fosse possível fast-forward).

> [!success]- Gabarito
> ```bash
> git switch -c feature/listar
> printf "\n\ndef listar(lista):\n    return sorted(lista)\n" >> agenda.py
> git commit -am "feat: adiciona função listar"
> git switch main
> git merge --no-ff feature/listar -m "Integra feature/listar"
> git log --oneline --graph
> ```

### Tarefa 4 — Conflito de merge *(10 pontos)*

Provoque e resolva um conflito: em `main` e em `docs/titulo` altere a **primeira linha** do `README.md` de formas diferentes e integre. Resolva mantendo as duas ideias.

> [!success]- Gabarito
> ```bash
> git switch -c docs/titulo
> echo "# Agenda CLI (linha de comando)" > README.md
> git commit -am "docs: detalha título"
> git switch main
> echo "# Agenda CLI - v1" > README.md
> git commit -am "docs: indica versão no título"
> git merge docs/titulo             # CONFLICT
> # editar README.md: "# Agenda CLI (linha de comando) - v1" e remover os marcadores
> git add README.md
> git commit -m "Integra docs/titulo resolvendo conflito"
> ```
> Critério: nenhum marcador `<<<<<<<` restante (`git grep -n '^<<<<<<<'`). Veja [[Resolvendo conflitos de merge]].

### Tarefa 5 — Limpar histórico *(10 pontos)*

Crie quatro commits "wip" seguidos e **junte-os em um só** com mensagem clara, usando rebase interativo. Antes, crie uma branch de backup.

> [!success]- Gabarito
> ```bash
> git branch backup/pre-limpeza
> for i in 1 2 3 4; do echo "linha $i" >> notas.md; git add notas.md; git commit -m "wip $i"; done
> git rebase -i HEAD~4
> # pick no 1º; fixup/squash nos demais; reword para "docs: adiciona notas de uso"
> git log --oneline
> ```
> Critérios: 1 commit no lugar de 4, backup existente. Veja [[Rebase interativo]].

### Tarefa 6 — Publicar no GitHub por SSH *(10 pontos)*

Publique o projeto em um repositório novo (vazio) no GitHub usando **SSH**.

> [!success]- Gabarito
> ```bash
> ssh -T git@github.com
> git remote add origin git@github.com:SEU-USUARIO/agenda-cli.git
> git push -u origin main
> git status -sb          # ## main...origin/main
> ```
> Veja [[Chaves SSH]] e [[Conectando um repositório local ao GitHub]].

### Tarefa 7 — CI com matriz e badge *(15 pontos)*

Adicione `test_agenda.py` com 2 testes e um workflow de CI (push na `main` + PR) que rode `pytest` em Python **3.11 e 3.12**. Coloque o badge no README.

> [!success]- Gabarito
> `test_agenda.py`
> ```python
> from agenda import adicionar, listar
>
>
> def test_adicionar():
>     assert adicionar([], "a") == ["a"]
>
>
> def test_listar_ordena():
>     assert listar(["b", "a"]) == ["a", "b"]
> ```
> `.github/workflows/ci.yml`
> ```yaml
> name: CI
> on:
>   push:
>     branches: [main]
>   pull_request:
> permissions:
>   contents: read
> jobs:
>   test:
>     runs-on: ubuntu-latest
>     strategy:
>       fail-fast: false
>       matrix:
>         python-version: ["3.11", "3.12"]
>     steps:
>       - uses: actions/checkout@v4
>       - uses: actions/setup-python@v5
>         with:
>           python-version: ${{ matrix.python-version }}
>       - run: pip install pytest
>       - run: pytest -q
> ```
> Badge: `![CI](https://github.com/SEU-USUARIO/agenda-cli/actions/workflows/ci.yml/badge.svg)`. Critério: duas execuções verdes (3.11 e 3.12). Veja [[Projeto 07 - Pipeline de CI com GitHub Actions]].

### Tarefa 8 — Proteção da `main` e PR com issue *(10 pontos)*

Crie a issue #1 "Adicionar função remover", proteja a `main` (PR + check `test`) e entregue a função via PR que **feche a issue**, com *squash and merge*.

> [!success]- Gabarito
> ```bash
> gh issue create --title "Adicionar função remover" --body "Remover itens da agenda."
> # Settings → Branches/Rules: exigir PR e os checks "test (3.11)" e "test (3.12)"
> git switch -c feature/1-remover
> printf "\n\ndef remover(lista, item):\n    lista.remove(item)\n    return lista\n" >> agenda.py
> git commit -am "feat: adiciona função remover"
> git push -u origin feature/1-remover
> gh pr create --title "feat: adiciona função remover" --body "Closes #1" --base main
> gh pr merge --squash --delete-branch
> ```
> Critérios: issue fechada automaticamente, PR com CI verde, `git push origin main` direto recusado (GH006). Veja [[Proteção de branch e rulesets]].

### Tarefa 9 — Release v1.0.0 automática *(10 pontos)*

Crie um workflow que, ao enviar uma tag `v*`, publique uma **GitHub Release** com notas geradas. Depois lance a **v1.0.0** com tag anotada.

> [!success]- Gabarito
> `.github/workflows/release.yml`
> ```yaml
> name: Release
> on:
>   push:
>     tags:
>       - "v*"
> permissions:
>   contents: write
> jobs:
>   release:
>     runs-on: ubuntu-latest
>     steps:
>       - uses: actions/checkout@v4
>       - name: Criar release
>         env:
>           GH_TOKEN: ${{ github.token }}
>         run: gh release create "$GITHUB_REF_NAME" --title "$GITHUB_REF_NAME" --generate-notes
> ```
> ```bash
> git tag -a v1.0.0 -m "Versão 1.0.0"
> git push origin v1.0.0
> gh release view v1.0.0
> ```
> Veja [[Projeto 10 - Automatizar releases com tags]].

### Tarefa 10 — Desastre e recuperação *(10 pontos)*

Em um clone de laboratório, execute `git reset --hard HEAD~2` e **recupere** os dois commits perdidos. Explique em uma frase como soube o hash.

> [!success]- Gabarito
> ```bash
> git reset --hard HEAD~2
> git reflog
> git reset --hard HEAD@{1}
> git log --oneline -3
> ```
> O `git reflog` registra os movimentos de HEAD; a entrada `HEAD@{1}` aponta para o estado anterior ao reset. Veja [[Projeto 05 - Recuperar commit perdido com reflog]].

## 🧮 Pontuação
| Faixa | Resultado |
|---|---|
| 90–100 | 🏆 Domina o fluxo profissional com Git e GitHub |
| 75–89 | 🟢 Muito bom; revise os pontos perdidos |
| 55–74 | 🟡 Bom; refaça os projetos ligados às tarefas erradas |
| < 55 | 🔴 Volte às trilhas e aos [[MOC 17 - Projetos Práticos|projetos]] |

**Meu placar:** ____ / 100 · **Tempo:** ____ min

## ☑️ Checklist final
- [ ] Repositório publicado com histórico limpo
- [ ] CI verde com badge no README
- [ ] `main` protegida, PR com `Closes #1` mesclado
- [ ] Release `v1.0.0` publicada por workflow
- [ ] Sei me recuperar de um `reset --hard`

> [!tip] E depois?
> Contribua com um projeto de terceiros ([[Projeto 09 - Contribuir via fork em projeto open source]]) e mantenha seu perfil atualizado ([[Perfil README e portfólio]]).

---
⬅️ Voltar ao MOC: [[MOC 18 - Exercícios]]
