---
titulo: "Problemas no GitHub, Actions e Pages"
aliases:
  - "Problemas no Actions"
  - "Pages 404"
  - "PR bloqueado"
tags:
  - "gitgithub"
  - "solucao-de-problemas"
  - "github"
  - "actions"
tipo: "guia"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Boas práticas e depuração de workflows]]"
  - "[[GitHub Pages]]"
  - "[[Proteção de branch e rulesets]]"
  - "[[Erros de push]]"
---
# Problemas no GitHub, Actions e Pages

## Actions

### O workflow não dispara
| Verifique | Detalhe |
|---|---|
| **Local do arquivo** | Deve estar em `.github/workflows/` (com `s`) e ter extensão `.yml`/`.yaml` |
| **Branch** | Workflows com `on: push` valem na branch onde o arquivo existe; `schedule` e `workflow_dispatch` só valem na **branch padrão** |
| **Filtros** | `branches`, `paths`, `tags` podem estar excluindo o evento |
| **YAML válido** | Em **Actions** aparece "Invalid workflow file" com a linha do erro |
| **Actions habilitado** | *Settings → Actions → General* (forks vêm com workflows desativados) |
| **Evento causado por `GITHUB_TOKEN`** | Pushes/PRs criados com o token padrão **não** disparam outros workflows |
| **Mensagem do commit** | `[skip ci]`/`[ci skip]` pula execuções |

### `Resource not accessible by integration`
**Causa:** o `GITHUB_TOKEN` não tem permissão para a operação.
**Solução:** declare `permissions` (ex.: `contents: write`, `pull-requests: write`) ([[Secrets, variáveis e permissões]]).

### `Error: Process completed with exit code 1`
Um comando falhou. Abra o passo e leia as linhas **acima** da mensagem. Reproduza localmente. Para ver só os logs com erro:
```bash
$ gh run view <id> --log-failed
```

### `command not found` no runner
Ferramenta não instalada. Use `setup-*` (`actions/setup-python`, `setup-node`) ou `sudo apt-get install -y <pacote>`.

### Segredo vazio
- PR de **fork**: secrets não são passados (proteção).
- Nome diferente (maiúsculas importam): `secrets.MEU_TOKEN`.
- Secret definido em **environment** que o job não declarou.
- PRs do **Dependabot** usam secrets próprios (*Settings → Secrets → Dependabot*).

### Cache nunca acerta
A `key` muda a cada execução (ex.: inclui `github.sha`). Use `hashFiles('arquivo-de-dependencias')` ([[Cache e artefatos]]).

### Job preso em "Queued"/"Waiting"
- Runner `self-hosted` offline ou com labels diferentes.
- Aguardando **aprovação** de environment ([[CD e deploy com environments]]).
- Limite de execuções simultâneas do plano.

### "Expected — Waiting for status to be reported" no PR
**Causa:** o check é **obrigatório**, mas o workflow não rodou (filtrado por `paths`, desativado, ou nome do job diferente).
**Solução:** ajuste os filtros ou use um job "agregador" sempre executado; confira o nome do check na regra ([[Proteção de branch e rulesets]]).

### Dois workflows rodando para o mesmo commit
Ocorre com `push` + `pull_request`. Restrinja `push` à `main` ou use `concurrency` ([[Gatilhos - on]]).

## Pull Requests

### Botão de merge desabilitado
Possíveis razões (mostradas no PR): checks falhando/pendentes, falta de aprovações, conversas não resolvidas, branch desatualizada, conflitos, commits não assinados, regra de *merge queue*.

### "This branch has conflicts that must be resolved"
Resolva localmente (`git merge origin/main`) ou pelo botão **Resolve conflicts** ([[Atualizando e resolvendo conflitos em um PR]]).

### O PR inclui commits que não são meus
A branch partiu de uma base antiga/outra branch. `git rebase --onto main <base-antiga>` ([[git rebase]]).

### `Closes #12` não fechou a issue
O PR precisa ser mesclado na **branch padrão**; a palavra-chave deve estar na **descrição** do PR (ou em commit que chega à padrão) e usar a sintaxe correta (`Closes #12`).

## GitHub Pages

### 404 depois de publicar
- Existe `index.html` (ou `index.md`) na pasta publicada?
- *Settings → Pages*: branch e pasta corretas? O **deploy** terminou (aba Actions)?
- Em sites de projeto, a URL inclui o nome do repositório: `usuario.github.io/repo/`.

### CSS/imagens não carregam
Caminhos absolutos (`/estilo.css`) quebram em sites de projeto. Use relativos (`./estilo.css`) ([[GitHub Pages]]).

### Mudanças não aparecem
Cache do navegador e atraso de poucos minutos. Force atualização (`Ctrl+F5`) e confira o último deploy.

### Domínio customizado com erro de certificado/DNS
Confirme o registro **CNAME** (`www` → `usuario.github.io`) ou os registros **A** da apex, e aguarde a propagação; depois ative *Enforce HTTPS*.

## Git LFS no GitHub
- `This repository is over its data quota`: cota de armazenamento/banda estourada ([[Git LFS]]).
- Arquivo aparece como ponteiro de texto: `git lfs install && git lfs pull`.

## Dependabot
- PR de atualização falha no CI: pode faltar secret do Dependabot ou haver incompatibilidade real; leia o log.
- Muitos PRs: use `groups` e `open-pull-requests-limit` ([[Dependabot e alertas de segurança]]).

## Notificações demais ou de menos
**Settings → Notifications** e o botão **Watch** em cada repositório (*Participating and @mentions* é um bom padrão).

> [!tip] Status do GitHub
> Quando "nada funciona", confira [githubstatus.com](https://www.githubstatus.com) antes de depurar por horas.

Próximo: [[Guia de diagnóstico]]

---
⬅️ Voltar ao MOC: [[MOC 16 - Solução de Problemas]]
