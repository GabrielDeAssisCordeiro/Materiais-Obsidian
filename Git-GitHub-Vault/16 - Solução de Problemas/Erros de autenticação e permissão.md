---
titulo: "Erros de autenticação e permissão"
aliases:
  - "Permission denied publickey"
  - "Authentication failed"
  - "403"
tags:
  - "gitgithub"
  - "solucao-de-problemas"
  - "seguranca"
tipo: "guia"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Chaves SSH]]"
  - "[[Tokens de acesso e credenciais]]"
  - "[[Autenticação - HTTPS vs SSH]]"
  - "[[Guia de diagnóstico]]"
---
# Erros de autenticação e permissão

> [!info] Como usar esta nota
> Localize a **mensagem** (copie o início dela na busca do Obsidian). Cada item traz **causa** e **solução**.

## `Permission denied (publickey).`
```text
git@github.com: Permission denied (publickey).
fatal: Could not read from remote repository.

Please make sure you have the correct access rights
and the repository exists.
```
**Causa:** a chave SSH não está cadastrada no GitHub, não foi carregada no agente, ou você usa a conta errada.

**Solução**
```bash
$ ls ~/.ssh                       # existe id_ed25519 / id_ed25519.pub?
$ ssh-add -l                      # a chave está carregada no agente?
$ ssh-add ~/.ssh/id_ed25519       # se não estiver
$ ssh -vT git@github.com          # diagnóstico detalhado
```
- Confira em **Settings → SSH and GPG keys** se a chave pública está lá.
- Em Windows, o `ssh-agent` precisa estar rodando ([[Chaves SSH]]).
- Várias contas? Veja o arquivo `~/.ssh/config` na mesma nota.

## `Authentication failed` / senha não aceita (HTTPS)
```text
remote: Support for password authentication was removed on August 13, 2021.
remote: Please see https://docs.github.com/get-started/getting-started-with-git/about-remote-repositories#cloning-with-https-urls for information on currently recommended modes of authentication.
fatal: Authentication failed for 'https://github.com/anasouza/meu-projeto.git/'
```
**Causa:** o GitHub não aceita a senha da conta por HTTPS; é preciso **token** (PAT) ou Git Credential Manager. Credencial antiga salva no sistema também causa isso.

**Solução**
1. Gere um token ([[Tokens de acesso e credenciais]]) e use-o no lugar da senha.
2. Apague credenciais antigas:
   - Windows: *Gerenciador de Credenciais → Credenciais do Windows → `git:https://github.com`* → remover.
   - macOS: *Acesso às Chaves* → procurar `github.com` → apagar.
   - Linux: `git credential reject` (informe `protocol=https` e `host=github.com`) ou apague o cache.
3. Ou mude para SSH: `git remote set-url origin git@github.com:usuario/repo.git`.

## `remote: Repository not found.` / `fatal: repository '...' not found`
**Causa:** URL errada, nome do repositório/usuário com erro de digitação, repositório **privado** sem acesso, ou você está autenticado com **outra conta**.

**Solução**
```bash
$ git remote -v                  # confira a URL
$ gh auth status                 # quem é o usuário logado?
```
Peça acesso ao dono, ou corrija a URL.

## `The requested URL returned error: 403`
```text
fatal: unable to access 'https://github.com/org/repo.git/': The requested URL returned error: 403
```
**Causa:** autenticado, mas **sem permissão de escrita**; token sem escopo suficiente; ou organização com **SSO/SAML** exigindo autorização do token.

**Solução**
- Confirme seu papel no repositório ([[Visibilidade, permissões e organizações]]).
- No token, adicione a permissão *Contents: Read and write* (fine-grained) ou escopo `repo` (classic).
- Em organização com SSO: em **Settings → Developer settings → Tokens**, clique em **Configure SSO → Authorize**.
- Sem acesso de escrita? Use **fork + Pull Request** ([[Forks]]).

## `remote: Permission to usuario/repo.git denied to outra-pessoa.`
**Causa:** o Git usa as credenciais de **outra conta** (cache do sistema, ou chave SSH de outra conta).

**Solução:** apague a credencial salva e autentique com a conta certa; em SSH, use `~/.ssh/config` com `IdentitiesOnly yes` ([[Chaves SSH]]).

## `Host key verification failed.`
**Causa:** o SSH não conseguiu validar o servidor (primeira conexão não confirmada, `known_hosts` corrompido ou fingerprint alterado).

**Solução**
```bash
$ ssh-keygen -R github.com                  # remove a entrada antiga
$ ssh -T git@github.com                     # reconecte e confira o fingerprint
```
Compare o fingerprint exibido com o publicado na documentação oficial do GitHub **antes** de aceitar. Se ele mudou sem aviso, **não prossiga**.

## `ssh: connect to host github.com port 22: Connection timed out`
**Causa:** firewall/rede bloqueando a porta 22.

**Solução:** usar SSH pela porta 443. Em `~/.ssh/config`:
```text
Host github.com
  HostName ssh.github.com
  Port 443
  User git
```
```bash
$ ssh -T -p 443 git@ssh.github.com
```

## `Bad owner or permissions on ~/.ssh/config` / `UNPROTECTED PRIVATE KEY FILE`
**Causa:** permissões abertas demais.

**Solução**
```bash
$ chmod 700 ~/.ssh
$ chmod 600 ~/.ssh/id_ed25519 ~/.ssh/config
$ chmod 644 ~/.ssh/id_ed25519.pub
```

## `fatal: could not read Username for 'https://github.com': No such device or address`
**Causa:** ambiente sem terminal interativo (CI, script, IDE) tentando pedir credenciais.

**Solução:** em CI use `GITHUB_TOKEN`/PAT via variável de ambiente; em scripts, configure um *credential helper* ou use SSH.

## `error: ... SAML enforcement`
`Resource protected by organization SAML enforcement. You must grant your Personal Access token access to this organization.` → autorize o token para a organização (ver acima).

## Checklist de diagnóstico rápido
- [ ] `git remote -v`: URL é HTTPS ou SSH? Está certa?
- [ ] `gh auth status` / `ssh -T git@github.com`: quem sou eu para o GitHub?
- [ ] Tenho permissão neste repositório?
- [ ] O token/chave expirou ou foi revogado?
- [ ] Credenciais antigas salvas no sistema?

Próximo: [[Erros de push]]

---
⬅️ Voltar ao MOC: [[MOC 16 - Solução de Problemas]]
