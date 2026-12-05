---
titulo: "Projeto 06: SSH e commits assinados"
aliases:
  - "SSH e assinatura"
tags:
  - "gitgithub"
  - "projetos"
  - "seguranca"
tipo: "projeto"
nivel: "avancado"
criado: "2026-11-18"
relacionados:
  - "[[MOC 13 - Segurança]]"
  - "[[Chaves SSH]]"
  - "[[Commits assinados com SSH]]"
  - "[[Autenticação em dois fatores - 2FA]]"
---
# Projeto 06: SSH e commits assinados

> [!abstract] Resumo
> **Nível:** 🔴 avançado · **Tempo:** 45 min · **Você vai praticar:** gerar chave Ed25519, usar `ssh-agent`, autenticar no GitHub por SSH, **assinar commits com SSH** e conferir o selo **Verified**.

## 🎯 Objetivo
Trocar a autenticação por senha/token por **chaves SSH** e provar a autoria dos seus commits com **assinatura digital**.

## ✅ Pré-requisitos
- Conta no GitHub com **2FA ativo** ([[Autenticação em dois fatores - 2FA]])
- Git **2.34 ou superior** (`git --version`)
- O repositório do [[Projeto 01 - Primeiro repositório]]
- Leitura de [[Chaves SSH]] e [[Commits assinados com SSH]]

## 🪜 Passo a passo

### 1. Confira se já existe uma chave
```bash
$ ls -al ~/.ssh
```
Se existir `id_ed25519` e `id_ed25519.pub` e você já os usa, pode **reaproveitá-los**; este projeto gera uma chave de estudo com outro nome para não interferir.

### 2. Gere uma chave Ed25519
```bash
$ ssh-keygen -t ed25519 -C "ana@exemplo.com" -f ~/.ssh/id_ed25519_estudo
Generating public/private ed25519 key pair.
Enter passphrase (empty for no passphrase):
Enter same passphrase again:
Your identification has been saved in /home/ana/.ssh/id_ed25519_estudo
Your public key has been saved in /home/ana/.ssh/id_ed25519_estudo.pub
The key fingerprint is:
SHA256:AbCd1234... ana@exemplo.com
```
> [!warning] Use uma passphrase
> Ela protege a chave caso o arquivo seja copiado.

### 3. Carregue a chave no agente
```bash
$ eval "$(ssh-agent -s)"
Agent pid 24510
$ ssh-add ~/.ssh/id_ed25519_estudo
Identity added: /home/ana/.ssh/id_ed25519_estudo (ana@exemplo.com)
$ ssh-add -l
256 SHA256:AbCd1234... ana@exemplo.com (ED25519)
```
(macOS: `ssh-add --apple-use-keychain ...`; Windows: inicie o serviço `ssh-agent` — veja [[Chaves SSH]].)

### 4. Configure o SSH para usar essa chave com o GitHub
`~/.ssh/config`
```text
Host github.com
  HostName github.com
  User git
  IdentityFile ~/.ssh/id_ed25519_estudo
  IdentitiesOnly yes
```

### 5. Cadastre a chave pública no GitHub (autenticação)
```bash
$ cat ~/.ssh/id_ed25519_estudo.pub
ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAI... ana@exemplo.com
```
**Settings → SSH and GPG keys → New SSH key**
- **Title:** `Notebook - estudo`
- **Key type:** `Authentication Key`
- Cole a chave **pública** e salve.

### 6. Teste a conexão
```bash
$ ssh -T git@github.com
Hi SEU-USUARIO! You've successfully authenticated, but GitHub does not provide shell access.
```
Na primeira vez, confira o **fingerprint** com a documentação oficial antes de digitar `yes` ([[Chaves SSH]]).

### 7. Mude o remoto do projeto para SSH
```bash
$ cd meu-primeiro-repo
$ git remote -v
origin	https://github.com/SEU-USUARIO/meu-primeiro-repo.git (fetch)
$ git remote set-url origin git@github.com:SEU-USUARIO/meu-primeiro-repo.git
$ git fetch
$ git remote -v
origin	git@github.com:SEU-USUARIO/meu-primeiro-repo.git (fetch)
origin	git@github.com:SEU-USUARIO/meu-primeiro-repo.git (push)
```
`git fetch` funcionando **sem pedir senha** confirma que o SSH está ativo.

### 8. Configure a assinatura com SSH
```bash
$ git config --global gpg.format ssh
$ git config --global user.signingkey ~/.ssh/id_ed25519_estudo.pub
$ git config --global commit.gpgsign true
$ git config --global tag.gpgsign true
```

### 9. Cadastre a **mesma** chave como *Signing Key*
No GitHub: **Settings → SSH and GPG keys → New SSH key**
- **Key type:** `Signing Key`
- Cole a **mesma** chave pública.

> [!note] São dois cadastros
> Uma entrada autentica (push/pull); a outra valida assinaturas.

### 10. Faça um commit assinado e envie
O e-mail do commit precisa ser um e-mail **verificado** da sua conta GitHub (ou o `noreply`).
```bash
$ git config user.email
ana@exemplo.com
$ echo "Commits deste repositório são assinados." >> README.md
$ git commit -am "docs: informa que commits são assinados"
[main 9f8e7d6] docs: informa que commits são assinados
 1 file changed, 1 insertion(+)
$ git push
```
No GitHub, abra o commit: deve aparecer o selo **Verified**.

### 11. Verifique localmente
```bash
$ mkdir -p ~/.config/git
$ echo "ana@exemplo.com $(cat ~/.ssh/id_ed25519_estudo.pub)" >> ~/.config/git/allowed_signers
$ git config --global gpg.ssh.allowedSignersFile ~/.config/git/allowed_signers
$ git log --show-signature -1
commit 9f8e7d6c5b4a39281706f5e4d3c2b1a09f8e7d6c (HEAD -> main, origin/main)
Good "git" signature for ana@exemplo.com with ED25519 key SHA256:AbCd1234...
Author: Ana Souza <ana@exemplo.com>
Date:   Wed Nov 18 15:20:00 2026 -0300

    docs: informa que commits são assinados
```

### 12. Veja o que acontece com um commit **não** verificado
```bash
$ git -c commit.gpgsign=false commit --allow-empty -m "chore: commit sem assinatura"
$ git push
```
No GitHub, este commit **não** exibe o selo. Depois, com **Vigilant mode** ativado (*Settings → SSH and GPG keys → Flag unsigned commits as unverified*), ele passa a aparecer como **Unverified**.

## 🏁 Resultado esperado
- `ssh -T git@github.com` responde com seu usuário.
- `git fetch`/`push` funcionam por SSH sem senha.
- Seus commits recentes exibem **Verified** no GitHub e `Good "git" signature` no `git log --show-signature`.
- Você sabe a diferença entre *Authentication Key* e *Signing Key*.

## 🚀 Desafio extra
1. Repita a assinatura usando **GPG** ([[Commits assinados com GPG]]) e compare a complexidade.
2. Em um repositório de teste, crie um *ruleset* **Require signed commits** na `main` e veja um push de commit sem assinatura ser recusado ([[Proteção de branch e rulesets]]).
3. Configure **duas contas** (pessoal/trabalho) com `~/.ssh/config` e hosts diferentes (`github-trabalho`).
4. Gere uma chave de hardware `ed25519-sk` (se tiver uma chave FIDO2).
5. **Revogue** a chave de estudo: remova-a do GitHub, apague os arquivos e limpe `allowed_signers` e as configurações `gpg.*`.

## ❓ Se algo deu errado
- `Permission denied (publickey)` → [[Erros de autenticação e permissão]]
- Commit aparece **Unverified** → e-mail não verificado, chave sem o tipo *Signing Key*, ou `user.signingkey` incorreto ([[Erros de commit e identidade]])
- `fatal: failed to write commit object` → agente sem a chave carregada: `ssh-add -l`

## ☑️ Checklist
- [ ] Chave Ed25519 com passphrase
- [ ] SSH autenticando sem senha
- [ ] Commit com selo **Verified**
- [ ] Entendi por que a chave privada nunca sai da minha máquina
- [ ] Sei revogar uma chave

Próximo projeto: [[Projeto 07 - Pipeline de CI com GitHub Actions]]

---
⬅️ Voltar ao MOC: [[MOC 17 - Projetos Práticos]]
