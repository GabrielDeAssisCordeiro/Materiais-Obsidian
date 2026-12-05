---
titulo: "Guia de diagnóstico"
aliases:
  - "Como diagnosticar problemas no Git"
tags:
  - "gitgithub"
  - "solucao-de-problemas"
tipo: "guia"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[git status]]"
  - "[[git reflog]]"
  - "[[Chaves SSH]]"
  - "[[Recuperar commits perdidos]]"
---
# Guia de diagnóstico

Quando algo dá errado e você **não reconhece a mensagem**, siga um método.

## Fluxo geral
```mermaid
flowchart TD
    A[Erro] --> B["1. Pare e leia a mensagem inteira<br/>(inclusive as linhas hint:)"]
    B --> C["2. Descubra o estado:<br/>git status / git log / git branch -vv"]
    C --> D["3. Não é Git? Autenticação,<br/>rede, permissão, disco?"]
    D --> E["4. Faça um backup antes de agir"]
    E --> F["5. Aplique a menor correção possível"]
    F --> G["6. Verifique: git status"]
    G --> H{Resolveu?}
    H -- Não --> I["7. Reproduza com GIT_TRACE<br/>e busque a mensagem exata"]
    H -- Sim --> J[Registre o aprendizado]
```

## 1. Leia a mensagem
O Git costuma **dizer o que fazer** nas linhas `hint:` e `fatal:`. Copie a mensagem **exata** (sem editar) para buscar.

## 2. Descubra o estado do repositório
```bash
$ git status                                 # arquivos, branch, merge/rebase em andamento
$ git branch -vv                             # branches, upstream, ahead/behind
$ git log --oneline --graph --all -15        # forma do histórico
$ git remote -v                              # para onde eu envio?
$ git stash list                             # há algo guardado?
$ git reflog -10                             # o que eu fiz por último?
$ git config --list --show-origin            # de onde vêm as configurações?
$ git --version
```

## 3. Veja o que o Git está fazendo (modo verboso)
```bash
$ GIT_TRACE=1 git pull                       # comandos executados
$ GIT_CURL_VERBOSE=1 git fetch               # detalhes HTTPS
$ GIT_SSH_COMMAND="ssh -v" git fetch         # detalhes SSH
$ ssh -vT git@github.com                     # diagnóstico da chave
$ git -c core.pager=cat log -5               # sem paginador
```
No Windows (PowerShell):
```powershell
$env:GIT_TRACE = "1"; git pull
```

## 4. Faça backup antes de agir
```bash
$ git branch backup/antes-do-conserto                 # marca os commits
$ git diff > ~/mudancas-nao-commitadas.patch          # edições soltas (rastreadas)
$ git stash push -u -m "backup antes do conserto"     # edições + novos arquivos
```
Ou copie a **pasta inteira** do projeto (inclusive `.git`).

## 5. Tabela: sintoma → onde olhar
| Sintoma | Nota |
|---|---|
| Não consigo entrar/enviar (`Permission denied`, `403`) | [[Erros de autenticação e permissão]] |
| `rejected`, `no upstream`, push bloqueado | [[Erros de push]] |
| `divergent branches`, conflitos, `unrelated histories` | [[Erros de pull e merge]] |
| Rebase travado | [[Erros de rebase]] |
| Commit não sai, identidade, hooks, assinatura | [[Erros de commit e identidade]] |
| `not a git repository`, `index.lock`, CRLF, arquivos | [[Erros de repositório e arquivos]] |
| Branch some, `detached HEAD`, troca bloqueada | [[Erros de branches e HEAD]] |
| Lento ou gigante | [[Desempenho e tamanho do repositório]] |
| Actions, PR, Pages | [[Problemas no GitHub, Actions e Pages]] |
| Perdi commits | [[Recuperar commits perdidos]] |
| Quero desfazer algo | [[Guia - como desfazer cada situação]] |

## 6. Quando tudo parece perdido: reclone seguro
Às vezes é mais rápido recomeçar do que consertar, **sem perder nada**:
```bash
# 1. salve seu trabalho local
$ git branch backup/tudo-que-tenho
$ git diff > ~/pendencias.patch
$ git push origin backup/tudo-que-tenho        # opcional: guarda no GitHub

# 2. renomeie a pasta antiga (não apague!)
$ cd ..
$ mv meu-projeto meu-projeto-quebrado

# 3. clone novamente
$ git clone git@github.com:anasouza/meu-projeto.git
$ cd meu-projeto

# 4. traga o que importa
$ git fetch ../meu-projeto-quebrado backup/tudo-que-tenho:recuperada
$ git apply ~/pendencias.patch                 # se houver edições soltas
```
> [!warning] Só apague a pasta antiga quando tiver certeza
> Se a pasta quebrada tem commits que **nunca foram enviados**, copie-os antes (via `git fetch` da pasta local, como acima).

## 7. Perguntando ajuda de forma eficaz
Inclua:
1. **O que você queria fazer** e **o que aconteceu**.
2. A **mensagem de erro exata** (em bloco de código).
3. Saída de `git --version`, `git status`, `git log --oneline --graph --all -10`.
4. O que você **já tentou**.
5. Remova **segredos** de qualquer texto antes de colar.

## Boas práticas para evitar sustos
- **Commits frequentes + push**: o que está no remoto é seguro.
- **Estado limpo** antes de operações grandes (`git status`).
- **Branch de backup** antes de rebase/reset.
- **Entender antes de forçar**: `--force` e `reset --hard` só depois de saber o que perdem.
- Aprender o [[git reflog|reflog]]: ele resolve 90% dos "perdi tudo".

> [!tip] Praticar errando de propósito
> Crie um repositório de teste e provoque os erros deste capítulo (conflitos, detached HEAD, reset errado). Quem já errou no laboratório fica calmo no trabalho.

Próximo: [[MOC 17 - Projetos Práticos]]

---
⬅️ Voltar ao MOC: [[MOC 16 - Solução de Problemas]]
