---
titulo: "Hotfixes e release branches"
aliases:
  - "Hotfix"
  - "Release branch"
tags:
  - "gitgithub"
  - "workflow"
  - "release"
tipo: "guia"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Git Flow]]"
  - "[[git tag]]"
  - "[[Releases com tags e GitHub Releases]]"
  - "[[MOC 14 - Git Avançado]]"
---
# Hotfixes e release branches

## Release branch
Uma **branch de release** congela um conjunto de mudanças para **estabilizar** uma versão enquanto o desenvolvimento continua na `main`/`develop`.

```bash
$ git switch -c release/1.4 main
$ git push -u origin release/1.4
```
Nela entram **apenas**: correção de bugs, ajuste de versão e documentação/changelog. Ao final:
```bash
$ git tag -a v1.4.0 -m "Versão 1.4.0"
$ git push origin v1.4.0
```
Veja [[git tag]] e [[Releases com tags e GitHub Releases]].

## Hotfix: corrigir produção com urgência
Um **hotfix** é uma correção crítica sobre a versão que está em produção.

```mermaid
flowchart TD
    A[Bug crítico em produção v1.4.0] --> B["git switch -c hotfix/1.4.1 v1.4.0"]
    B --> C[Corrigir + testar]
    C --> D[PR para main]
    D --> E["Tag v1.4.1 + deploy"]
    E --> F["Levar a correção para<br/>develop / outras releases"]
```

### Passo a passo (a partir da tag)
```bash
$ git fetch --tags
$ git switch -c hotfix/1.4.1 v1.4.0
Switched to a new branch 'hotfix/1.4.1'
# corrige o bug
$ git commit -am "Corrige cálculo de desconto negativo"
$ git push -u origin hotfix/1.4.1
$ gh pr create --base main --title "Hotfix 1.4.1: desconto negativo" --fill
# após aprovação e merge:
$ git switch main && git pull --ff-only
$ git tag -a v1.4.1 -m "Hotfix 1.4.1"
$ git push origin v1.4.1
```

## Levar a correção para outras linhas
Se a correção precisa estar também em `develop` ou em branches de versões antigas:
```bash
$ git switch release/1.3
$ git cherry-pick <hash-do-hotfix>
```
`cherry-pick` copia o efeito de um commit para a branch atual ([[MOC 14 - Git Avançado]]).

## Boas práticas
- **Corrija primeiro na linha principal** quando possível e depois leve para as releases (*upstream first*), evitando regressões.
- Hotfix deve ser **o menor possível**: sem refatorações aproveitadas.
- Escreva um **teste que reproduz o bug** antes de corrigir.
- Registre no changelog e comunique a equipe.
- Mantenha as proteções de branch: mesmo urgente, passe por PR e CI.

> [!warning] Evite "hotfix direto em produção"
> Alterações fora do repositório criam divergência entre o código e o que está no ar. Sempre volte ao Git.

> [!tip] Se precisar desfazer
> Em vez de consertar às pressas, às vezes é melhor **reverter** o commit problemático ([[git revert]]) e corrigir com calma.

Próximo: [[Escolhendo fluxo e estratégia de merge]]

---
⬅️ Voltar ao MOC: [[MOC 10 - Fluxos de Trabalho]]
