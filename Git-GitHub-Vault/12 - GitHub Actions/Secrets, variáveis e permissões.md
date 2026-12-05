---
titulo: "Secrets, variáveis e permissões"
aliases:
  - "Secrets do Actions"
  - "GITHUB_TOKEN"
  - "Variáveis do Actions"
tags:
  - "gitgithub"
  - "actions"
  - "seguranca"
tipo: "guia"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Jobs, steps e runners]]"
  - "[[Segurança de workflows do Actions]]"
  - "[[Vazamento de segredos e credenciais]]"
  - "[[CD e deploy com environments]]"
---
# Secrets, variáveis e permissões

## Secrets
**Secrets** são valores sensíveis (tokens, senhas, chaves de API) guardados **criptografados** no GitHub e disponibilizados aos workflows. Os valores aparecem **mascarados** (`***`) nos logs.

### Onde criar
| Nível | Local | Alcance |
|---|---|---|
| **Repositório** | *Settings → Secrets and variables → Actions* | Todos os workflows do repositório |
| **Environment** | *Settings → Environments → (ambiente)* | Só jobs que usam aquele ambiente |
| **Organização** | Configurações da organização | Repositórios escolhidos |

```bash
$ gh secret set DEPLOY_TOKEN
? Paste your secret: ****
✓ Set Actions secret DEPLOY_TOKEN for anasouza/meu-projeto
$ gh secret list
```

### Usando
```yaml
steps:
  - name: Publicar
    env:
      TOKEN: ${{ secrets.DEPLOY_TOKEN }}
    run: ./publicar.sh
```
> [!warning] Passe secrets por `env`, não direto no comando
> Evita vazar o valor por histórico de shell ou injeção. Veja [[Segurança de workflows do Actions]].

> [!warning] Regras
> - Secrets **não** são passados a workflows disparados por PRs de **forks** (exceto `GITHUB_TOKEN` somente leitura).
> - Nunca imprima secrets (`echo $TOKEN`). O mascaramento falha com transformações (Base64, dividir texto).
> - Se vazar, **revogue** e crie outro ([[Vazamento de segredos e credenciais]]).

## Variáveis (não sensíveis)
Para valores **não secretos** (URLs, nomes, flags), use **variáveis**: *Settings → Secrets and variables → Actions → Variables*.
```yaml
steps:
  - run: echo "Ambiente ${{ vars.AMBIENTE }}"
```
```bash
$ gh variable set AMBIENTE --body "staging"
```

| | **Secret** | **Variable** |
|---|---|---|
| Visível nos logs | Mascarado | Sim |
| Editável depois de salvo | Só substituir | Sim, mostra o valor |
| Uso | Credenciais | Configuração |

## `GITHUB_TOKEN`
Em cada execução, o GitHub cria automaticamente um token temporário (`secrets.GITHUB_TOKEN`) com permissões limitadas ao repositório, que **expira ao fim do job**.

### Defina o mínimo necessário
```yaml
permissions:
  contents: read          # padrão seguro
```
Por job:
```yaml
jobs:
  release:
    runs-on: ubuntu-latest
    permissions:
      contents: write        # criar releases/tags
      pull-requests: write   # comentar em PRs
    steps:
      - run: echo "com permissões específicas"
```
Permissões comuns: `contents`, `pull-requests`, `issues`, `packages`, `pages`, `id-token`, `security-events`, `actions`.

> [!tip] Padrão restritivo
> Em **Settings → Actions → General → Workflow permissions**, escolha **Read repository contents** como padrão e eleve permissões apenas onde necessário.

## `GITHUB_TOKEN` não dispara outros workflows
Ações feitas com o `GITHUB_TOKEN` (como um push) **não** acionam novos workflows, para evitar laços. Se precisar, use um PAT ou GitHub App ([[Tokens de acesso e credenciais]]).

## Environments
Agrupam secrets e regras de proteção para um destino (`staging`, `production`): aprovações manuais, espera e restrição de branches ([[CD e deploy com environments]]).

## OIDC (sem segredos de longa duração)
Para fazer deploy em AWS, Azure ou GCP, prefira **OpenID Connect**: o workflow obtém credenciais temporárias, sem guardar chaves.
```yaml
permissions:
  id-token: write
  contents: read
```
(Cada provedor tem uma action oficial; veja a documentação do provedor.)

Próximo: [[Cache e artefatos]]

---
⬅️ Voltar ao MOC: [[MOC 12 - GitHub Actions]]
