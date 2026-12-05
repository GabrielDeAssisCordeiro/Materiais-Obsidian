---
titulo: "Proteção de branch e rulesets"
aliases:
  - "Branch protection"
  - "Rulesets"
  - "Proteger a main"
tags:
  - "gitgithub"
  - "pull-request"
  - "seguranca"
tipo: "guia"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[CODEOWNERS]]"
  - "[[Estratégias de merge em Pull Requests]]"
  - "[[Reescrita segura do histórico]]"
  - "[[MOC 12 - GitHub Actions]]"
---
# Proteção de branch e rulesets

> [!info] Para que serve
> Impede que a `main` (ou outras branches importantes) seja alterada **sem passar por revisão e testes**. É a principal ferramenta para **forçar** o fluxo de PRs.

> [!note] Disponibilidade
> Em repositórios **públicos** costuma estar disponível em contas gratuitas; em **privados**, alguns recursos dependem do plano. A interface também muda: confirme em [docs.github.com](https://docs.github.com).

## Dois mecanismos
| | **Branch protection rules** (clássico) | **Rulesets** (moderno) |
|---|---|---|
| Onde | *Settings → Branches* | *Settings → Rules → Rulesets* |
| Alvos | Padrões de nome de branch | Branches **e tags**, vários padrões, por repositório ou organização |
| Extras | — | Modo *Evaluate* (teste sem bloquear), lista de bypass, camadas |

## Principais regras
| Regra | O que faz |
|---|---|
| **Require a pull request before merging** | Proíbe push direto; exige PR |
| **Required approvals** | Número mínimo de aprovações |
| **Dismiss stale approvals** | Novos commits invalidam aprovações anteriores |
| **Require review from Code Owners** | Exige aprovação dos donos ([[CODEOWNERS]]) |
| **Require status checks to pass** | Exige CI verde (escolha os checks, ex.: `build`, `lint`) |
| **Require branches to be up to date** | A branch precisa estar atualizada com a base antes do merge |
| **Require conversation resolution** | Todos os comentários resolvidos |
| **Require signed commits** | Somente commits assinados ([[MOC 13 - Segurança]]) |
| **Require linear history** | Bloqueia merge commits (só squash/rebase) |
| **Require merge queue** | Fila de merge que testa antes de integrar |
| **Restrict who can push** | Limita quem escreve na branch |
| **Block force pushes** | Impede `push --force` |
| **Restrict deletions** | Impede apagar a branch |

## Configuração mínima recomendada para a `main`
```mermaid
flowchart TD
    A[Proteger main] --> B[Exigir PR]
    B --> C[1+ aprovação]
    C --> D[CI obrigatório]
    D --> E[Bloquear force push<br/>e deleção]
```
1. **Settings → Branches → Add branch protection rule** (ou crie um *ruleset*).
2. **Branch name pattern:** `main`.
3. Marque: **Require a pull request before merging**, **Require approvals (1)**, **Require status checks to pass** (adicione o job de CI), **Block force pushes**.
4. (Opcional) **Do not allow bypassing the above settings** para valer inclusive para administradores.
5. **Create** / **Save changes**.

## O que acontece quando a regra bloqueia
```bash
$ git push origin main
remote: error: GH006: Protected branch update failed for refs/heads/main.
remote: error: Changes must be made through a pull request.
To github.com:anasouza/meu-projeto.git
 ! [remote rejected] main -> main (protected branch hook declined)
error: failed to push some refs to 'github.com:anasouza/meu-projeto.git'
```
Solução: crie uma branch, faça push dela e abra um PR ([[Criando um Pull Request]]).

> [!warning] Commitei na `main` local por engano
> Mova o commit para uma branch antes do push: `git branch feature/x && git reset --hard origin/main` ([[Guia - como desfazer cada situação]]).

## Via CLI (consulta)
```bash
$ gh api repos/anasouza/meu-projeto/branches/main/protection
```
(Retorna JSON; precisa de permissão de administrador.)

## Dicas
> [!tip] Comece no modo de teste
> Em *rulesets*, use **Evaluate** para ver o que seria bloqueado antes de ativar.

> [!tip] Nome do check
> O nome exigido deve coincidir com o **job** do workflow. Se o check nunca aparecer, a regra bloqueará o merge indefinidamente: confira em [[MOC 12 - GitHub Actions]].

> [!warning] Proteção não substitui a cultura de revisão
> Aprovação "de carimbo" não protege nada. Combine regras com bons hábitos ([[Code review]]).

Próximo: [[Estratégias de merge em Pull Requests]]

---
⬅️ Voltar ao MOC: [[MOC 09 - Pull Requests e Code Review]]
