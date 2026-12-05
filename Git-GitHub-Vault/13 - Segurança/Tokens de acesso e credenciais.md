---
titulo: "Tokens de acesso e credenciais"
aliases:
  - "PAT"
  - "Personal Access Token"
  - "Credential Manager"
tags:
  - "gitgithub"
  - "seguranca"
tipo: "guia"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Autenticação - HTTPS vs SSH]]"
  - "[[Secrets, variáveis e permissões]]"
  - "[[Vazamento de segredos e credenciais]]"
---
# Tokens de acesso e credenciais

Para acessar o GitHub por **HTTPS** (Git, API, `gh`), você usa **tokens** no lugar da senha.

## Tipos de token pessoal (PAT)
| | **Fine-grained** (recomendado) | **Classic** |
|---|---|---|
| Escopo | Repositórios **específicos** e permissões **granulares** | Escopos amplos (`repo`, `workflow`, ...) |
| Validade | **Obrigatoriamente** com expiração | Pode não expirar |
| Aprovação por organização | Suportada | Limitada |
| Prefixo | `github_pat_...` | `ghp_...` |
| Recomendação | **Prefira sempre que possível** | Só se a integração exigir |

## Criando um fine-grained PAT
1. **Settings → Developer settings → Personal access tokens → Fine-grained tokens → Generate new token**.
2. Defina **nome**, **validade** curta (ex.: 30 a 90 dias) e **repositórios** de acesso.
3. Dê as **permissões mínimas** (ex.: *Contents: Read and write*).
4. **Copie o token na hora**: ele não é mostrado novamente.

## Usando com Git (HTTPS)
```bash
$ git clone https://github.com/anasouza/meu-projeto-privado.git
Username for 'https://github.com': anasouza
Password for 'https://anasouza@github.com': <cole o TOKEN aqui>
```
No campo **Password**, informe o **token**, não a senha da conta.

## Credential helpers: guardando com segurança
| Sistema | Solução |
|---|---|
| **Windows** | **Git Credential Manager** (vem com o Git for Windows) |
| **macOS** | `osxkeychain` ou Git Credential Manager |
| **Linux** | Git Credential Manager, `libsecret` ou `cache` |

```bash
$ git config --global credential.helper manager        # Windows/GCM
$ git config --global credential.helper osxkeychain    # macOS
$ git config --global credential.helper 'cache --timeout=3600'   # Linux: 1 hora em memória
$ git config --global credential.helper
```
> [!warning] Evite `credential.helper store`
> Grava o token em **texto puro** em `~/.git-credentials`.

## GitHub CLI
```bash
$ gh auth login            # fluxo pelo navegador; guarda o token no cofre do sistema
$ gh auth status
github.com
  ✓ Logged in to github.com account anasouza (keyring)
  - Token scopes: 'gist', 'read:org', 'repo', 'workflow'
```
```bash
$ gh auth refresh -s project      # adiciona um escopo
```

## Outros tipos de credencial
| Credencial | Uso |
|---|---|
| **`GITHUB_TOKEN`** | Automático em workflows; expira ao fim do job ([[Secrets, variáveis e permissões]]) |
| **Deploy key** | Chave SSH **por repositório** (somente leitura por padrão), para servidores |
| **GitHub App** | Integrações com permissões granulares e tokens curtos; melhor que PAT em automações |
| **OAuth** | Apps de terceiros autorizados à sua conta (**Settings → Applications**) |

## Boas práticas
- **Escopo mínimo e validade curta.**
- **Um token por finalidade** (e nome descritivo), para revogar sem impactar o resto.
- **Nunca** coloque tokens em código, URLs de remoto, issues, logs ou prints.
- Prefira **variáveis de ambiente** ou cofres de segredos.
- Revise periodicamente **Settings → Developer settings** e revogue o que não usa.

## Se um token vazou
Veja o passo a passo em [[Vazamento de segredos e credenciais]]: **revogar primeiro**, depois limpar.

## Erros comuns
> [!warning] `remote: Invalid username or password.` / `Authentication failed`
> Usou a senha da conta, token expirado ou sem permissão. Gere outro token e atualize o cofre de credenciais: no Windows, *Gerenciador de Credenciais → Credenciais do Windows → git:https://github.com*.

> [!warning] `Resource protected by organization SAML enforcement`
> Em organizações com SSO, **autorize o token** para a organização (botão *Configure SSO* no token).

> [!tip] Remover credenciais antigas
> `git credential reject` ou apague a entrada no gerenciador do sistema.

Próximo: [[Vazamento de segredos e credenciais]]

---
⬅️ Voltar ao MOC: [[MOC 13 - Segurança]]
