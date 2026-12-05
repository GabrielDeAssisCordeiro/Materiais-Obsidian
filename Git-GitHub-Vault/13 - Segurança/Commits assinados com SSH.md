---
titulo: "Commits assinados com SSH"
aliases:
  - "Assinar commits com SSH"
  - "gpg.format ssh"
tags:
  - "gitgithub"
  - "seguranca"
  - "commit"
tipo: "guia"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Chaves SSH]]"
  - "[[Commits assinados com GPG]]"
  - "[[Proteção de branch e rulesets]]"
---
# Commits assinados com SSH

> [!info] Alternativa ao GPG
> Desde o **Git 2.34**, é possível assinar commits e tags com **chaves SSH**. É mais simples: você já usa SSH para autenticar. O GitHub também mostra o selo **Verified** para esses commits.

## Pré-requisitos
- Git **2.34 ou superior** (`git --version`).
- Uma [[Chaves SSH|chave SSH]] (de preferência Ed25519).

## 1. Cadastrar a chave como *Signing Key*
No GitHub: **Settings → SSH and GPG keys → New SSH key** → **Key type: Signing Key** → cole o conteúdo de `~/.ssh/id_ed25519.pub`.

> [!warning] Autenticação e assinatura são cadastros separados
> Mesmo que seja a mesma chave, é preciso cadastrá-la **duas vezes**: uma como *Authentication Key* e outra como *Signing Key*.

## 2. Configurar o Git
```bash
$ git config --global gpg.format ssh
$ git config --global user.signingkey ~/.ssh/id_ed25519.pub
$ git config --global commit.gpgsign true
$ git config --global tag.gpgsign true
```

## 3. Assinar
```bash
$ git commit -m "Atualiza README"
[main 4c5d6e7] Atualiza README
 1 file changed, 2 insertions(+)
```
Com `commit.gpgsign true`, todo commit é assinado. Para assinar manualmente: `git commit -S -m "..."`.

No GitHub, o commit passa a exibir **Verified** (o e-mail do commit deve ser um dos e-mails verificados da conta).

## 4. Verificar localmente
Para o Git verificar assinaturas na sua máquina, crie um arquivo de **assinantes permitidos**:

```bash
$ echo "ana@exemplo.com $(cat ~/.ssh/id_ed25519.pub)" >> ~/.config/git/allowed_signers
$ git config --global gpg.ssh.allowedSignersFile ~/.config/git/allowed_signers
$ git log --show-signature -1
commit 4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d (HEAD -> main)
Good "git" signature for ana@exemplo.com with ED25519 key SHA256:abcd1234...
Author: Ana Souza <ana@exemplo.com>
```
Sem o arquivo, o Git mostra `No signature` ou "no principal matched" — isso é só a verificação local; no GitHub o selo funciona normalmente.

## GPG vs SSH para assinar
| | **GPG** | **SSH** |
|---|---|---|
| Configuração | Mais trabalhosa | Simples |
| Gestão de chaves | Validade, revogação, web of trust | Sem revogação nativa; remova a chave do GitHub |
| Requisitos | `gnupg` | Git ≥ 2.34 + OpenSSH |
| Selo no GitHub | ✅ | ✅ |
| Uso recomendado | Ambientes que já usam GPG | Maioria dos desenvolvedores |

## Exigir assinaturas
- **Vigilant mode** (*Settings → SSH and GPG keys*): marca como **Unverified** os commits **seus** que não estejam assinados, expondo quem usa seu nome sem assinar.
- **Branch protection / Rulesets**: *Require signed commits* ([[Proteção de branch e rulesets]]).

## Erros comuns
> [!warning] `error: Load key ... invalid format` / `fatal: failed to write commit object`
> Confira se `user.signingkey` aponta para a chave **pública** (`.pub`) correta e se o agente SSH tem a chave carregada (`ssh-add -l`).

> [!warning] Commit aparece como "Unverified"
> A chave não foi cadastrada como **Signing Key**, ou o e-mail do commit não é verificado/igual ao da conta.

> [!tip] Assinar no GitHub web
> Commits feitos pela interface web (merge de PR, edição de arquivos) são assinados pela própria plataforma e aparecem como verificados.

Próximo: [[Tokens de acesso e credenciais]]

---
⬅️ Voltar ao MOC: [[MOC 13 - Segurança]]
