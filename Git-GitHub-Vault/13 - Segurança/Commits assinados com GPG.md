---
titulo: "Commits assinados com GPG"
aliases:
  - "GPG"
  - "Commits verificados"
  - "Signed commits"
tags:
  - "gitgithub"
  - "seguranca"
  - "commit"
tipo: "guia"
nivel: "avancado"
criado: "2026-11-18"
relacionados:
  - "[[Commits assinados com SSH]]"
  - "[[Configurar identidade]]"
  - "[[git commit]]"
  - "[[git tag]]"
---
# Commits assinados com GPG

> [!info] Por quê?
> Qualquer pessoa pode escrever **o seu nome e e-mail** em um commit ([[Configurar identidade]]). Uma **assinatura digital** prova que o commit foi feito por quem possui a chave. No GitHub, commits assinados e verificados exibem o selo **Verified**.

```mermaid
flowchart LR
    C[Commit] -- assinado com chave privada --> S[Commit assinado]
    S -- push --> GH[GitHub]
    GH -- verifica com chave pública --> V["✅ Verified"]
```

## 1. Instalar o GPG
| Sistema | Comando |
|---|---|
| Debian/Ubuntu | `sudo apt install gnupg` |
| macOS | `brew install gnupg` |
| Windows | Gpg4win ([gpg4win.org](https://www.gpg4win.org)); o Git for Windows também traz um `gpg` |

```bash
$ gpg --version
gpg (GnuPG) 2.4.4
```

## 2. Gerar a chave
```bash
$ gpg --full-generate-key
```
Escolhas recomendadas:
- **Tipo:** *ECC (sign and encrypt)* com Curve 25519 (ou RSA de 4096 bits, se preferir).
- **Validade:** 1 a 2 anos (pode ser renovada).
- **Nome e e-mail:** devem **coincidir** com um e-mail **verificado** da sua conta GitHub (ou o `noreply` do GitHub).
- **Passphrase:** forte.

## 3. Descobrir o ID da chave
```bash
$ gpg --list-secret-keys --keyid-format=long
/home/ana/.gnupg/pubring.kbx
----------------------------
sec   ed25519/3AA5C34371567BD2 2026-11-18 [SC] [expires: 2028-11-18]
      4E8F1B2C3D4A5B6C7D8E9F0A1B2C3D4E5F6A7B8C
uid                 [ultimate] Ana Souza <ana@exemplo.com>
ssb   cv25519/9F8E7D6C5B4A3210 2026-11-18 [E] [expires: 2028-11-18]
```
O ID longo da chave é o que vem depois da barra em `sec`: `3AA5C34371567BD2`.

## 4. Cadastrar a chave pública no GitHub
```bash
$ gpg --armor --export 3AA5C34371567BD2
-----BEGIN PGP PUBLIC KEY BLOCK-----
...
-----END PGP PUBLIC KEY BLOCK-----
```
Copie todo o bloco → **Settings → SSH and GPG keys → New GPG key**.

## 5. Configurar o Git
```bash
$ git config --global user.signingkey 3AA5C34371567BD2
$ git config --global commit.gpgsign true      # assina todos os commits
$ git config --global tag.gpgsign true         # assina tags
$ git config --global user.email "ana@exemplo.com"   # o mesmo da chave
```
Linux/macOS, para o pinentry funcionar no terminal (coloque no `~/.bashrc` ou `~/.zshrc`):
```bash
export GPG_TTY=$(tty)
```

## 6. Assinar e verificar
```bash
$ git commit -S -m "Adiciona validação de e-mail"     # -S assina manualmente
$ git log --show-signature -1
commit 7d1e4b2c9a3f8e5d6b1c0a9f8e7d6c5b4a392817 (HEAD -> main)
gpg: Signature made Wed Nov 18 10:42:15 2026 -03
gpg:                using EDDSA key 4E8F1B2C3D4A5B6C7D8E9F0A1B2C3D4E5F6A7B8C
gpg: Good signature from "Ana Souza <ana@exemplo.com>" [ultimate]
Author: Ana Souza <ana@exemplo.com>
Date:   Wed Nov 18 10:42:15 2026 -0300

    Adiciona validação de e-mail
```
No GitHub, o commit aparece com **Verified**.

**Tags**
```bash
$ git tag -s v1.0.0 -m "Versão 1.0.0"
$ git tag -v v1.0.0
```

## Erros comuns
> [!warning] `error: gpg failed to sign the data` / `fatal: failed to write commit object`
> Causas comuns: (1) falta `export GPG_TTY=$(tty)`; (2) o agente não conseguiu pedir a passphrase; (3) `user.signingkey` incorreto; (4) o `gpg` usado pelo Git é outro (`git config --global gpg.program "gpg"`).

> [!warning] "Unverified" no GitHub
> O e-mail do commit não está verificado na conta, não coincide com o da chave, a chave pública não foi cadastrada ou expirou.

> [!warning] `gpg: signing failed: No secret key`
> O ID em `user.signingkey` não corresponde a uma chave privada existente. Rode `gpg --list-secret-keys --keyid-format=long`.

## Boas práticas
- Faça **backup** da chave privada: `gpg --export-secret-keys --armor <ID> > chave-privada.asc` e guarde **criptografado** e offline.
- Gere um **certificado de revogação** (`gpg --gen-revoke <ID>`) e guarde-o separado.
- Defina validade e renove.
- Em organizações, exija commits assinados em branches protegidas ([[Proteção de branch e rulesets]]).

> [!tip] Mais simples
> Se o GPG parece complicado, a assinatura com **SSH** reaproveita a chave que você já tem: [[Commits assinados com SSH]].

Próximo: [[Commits assinados com SSH]]

---
⬅️ Voltar ao MOC: [[MOC 13 - Segurança]]
