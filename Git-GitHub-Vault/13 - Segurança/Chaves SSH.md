---
titulo: "Chaves SSH"
aliases:
  - "SSH"
  - "ssh-keygen"
  - "Chave SSH no GitHub"
tags:
  - "gitgithub"
  - "seguranca"
tipo: "guia"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Autenticação - HTTPS vs SSH]]"
  - "[[Conectando um repositório local ao GitHub]]"
  - "[[Commits assinados com SSH]]"
---
# Chaves SSH

> [!info] Como funciona
> Você cria um **par de chaves**: a **privada** (fica só no seu computador, **nunca** compartilhe) e a **pública** (cadastrada no GitHub). O GitHub usa a pública para verificar que quem se conecta possui a privada, sem trocar senhas.

```mermaid
sequenceDiagram
    participant PC as Seu computador<br/>(chave privada)
    participant GH as GitHub<br/>(chave pública)
    PC->>GH: Quero me conectar (ssh git@github.com)
    GH->>PC: Prove que tem a chave (desafio)
    PC->>GH: Resposta assinada com a chave privada
    GH-->>PC: ✅ Autenticado
```

## 1. Verificar se já existe uma chave
```bash
$ ls -al ~/.ssh
id_ed25519  id_ed25519.pub  known_hosts
```
Arquivos `id_*.pub` são chaves públicas.

## 2. Gerar uma chave Ed25519
```bash
$ ssh-keygen -t ed25519 -C "ana@exemplo.com"
Generating public/private ed25519 key pair.
Enter file in which to save the key (/home/ana/.ssh/id_ed25519):
Enter passphrase (empty for no passphrase):
Enter same passphrase again:
Your identification has been saved in /home/ana/.ssh/id_ed25519
Your public key has been saved in /home/ana/.ssh/id_ed25519.pub
The key fingerprint is:
SHA256:abcd1234... ana@exemplo.com
```
- **Use uma *passphrase***: se alguém copiar o arquivo da chave privada, ainda precisará dela.
- `-C` é só um comentário (identificação).
- Em sistemas antigos sem Ed25519: `ssh-keygen -t rsa -b 4096 -C "ana@exemplo.com"`.

## 3. Carregar a chave no agente SSH
O agente guarda a chave desbloqueada, para você não digitar a senha a cada operação.

**Linux / Git Bash**
```bash
$ eval "$(ssh-agent -s)"
Agent pid 24510
$ ssh-add ~/.ssh/id_ed25519
Identity added: /home/ana/.ssh/id_ed25519 (ana@exemplo.com)
```

**macOS** (guardando a passphrase no Keychain)
```bash
$ ssh-add --apple-use-keychain ~/.ssh/id_ed25519
```
Em `~/.ssh/config`:
```text
Host github.com
  AddKeysToAgent yes
  UseKeychain yes
  IdentityFile ~/.ssh/id_ed25519
```

**Windows (PowerShell como administrador)**
```powershell
Get-Service ssh-agent | Set-Service -StartupType Manual
Start-Service ssh-agent
ssh-add $env:USERPROFILE\.ssh\id_ed25519
```

## 4. Cadastrar a chave pública no GitHub
```bash
$ cat ~/.ssh/id_ed25519.pub
ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAI... ana@exemplo.com
```
(No macOS: `pbcopy < ~/.ssh/id_ed25519.pub`; no Windows PowerShell: `Get-Content ~\.ssh\id_ed25519.pub | Set-Clipboard`.)

No GitHub: **Settings → SSH and GPG keys → New SSH key**
- **Title:** nome do computador (ex.: "Notebook pessoal").
- **Key type:** *Authentication Key*.
- Cole a chave **pública** e salve.

> [!warning] Cole a `.pub`, nunca a privada
> O arquivo **sem** `.pub` é a chave privada. Se vazar, remova a chave pública do GitHub e gere outra.

## 5. Testar
```bash
$ ssh -T git@github.com
Hi anasouza! You've successfully authenticated, but GitHub does not provide shell access.
```
Na primeira conexão, o SSH pergunta se confia no servidor (*"authenticity of host 'github.com' can't be established"*). **Compare a impressão digital (fingerprint)** com a lista oficial na documentação do GitHub antes de digitar `yes`.

## 6. Usar nos repositórios
```bash
$ git remote set-url origin git@github.com:anasouza/meu-projeto.git
$ git clone git@github.com:anasouza/meu-projeto.git
```

## Várias contas (pessoal e trabalho)
Crie uma chave por conta e configure `~/.ssh/config`:
```text
Host github.com
  HostName github.com
  User git
  IdentityFile ~/.ssh/id_ed25519
  IdentitiesOnly yes

Host github-trabalho
  HostName github.com
  User git
  IdentityFile ~/.ssh/id_ed25519_trabalho
  IdentitiesOnly yes
```
```bash
$ git clone git@github-trabalho:empresa/projeto.git
```

## Erros comuns
> [!warning] `Permission denied (publickey).`
> A chave não está cadastrada, não foi carregada no agente (`ssh-add -l` lista as carregadas) ou você usa a conta errada. Teste com `ssh -vT git@github.com` para ver o diagnóstico.

> [!warning] `WARNING: UNPROTECTED PRIVATE KEY FILE!`
> Permissões abertas demais. Corrija: `chmod 600 ~/.ssh/id_ed25519`.

> [!warning] `Host key verification failed.`
> O fingerprint do servidor mudou ou não foi aceito. Confira com a fonte oficial; não ignore o aviso.

> [!warning] Porta 22 bloqueada
> Use SSH pela porta 443: em `~/.ssh/config`, `Host github.com` com `HostName ssh.github.com` e `Port 443`.

## Chaves de hardware
É possível gerar chaves vinculadas a uma chave de segurança FIDO2:
```bash
$ ssh-keygen -t ed25519-sk -C "ana@exemplo.com"
```
Exige uma chave física compatível e suporte do OpenSSH.

> [!tip] Rotação
> Remova chaves antigas ou de computadores descartados em **Settings → SSH and GPG keys**.

Próximo: [[Commits assinados com GPG]]

---
⬅️ Voltar ao MOC: [[MOC 13 - Segurança]]
