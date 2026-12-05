---
titulo: "Configurar identidade"
aliases:
  - "user.name e user.email"
  - "Nome e e-mail"
tags:
  - "gitgithub"
  - "configuracao"
tipo: "guia"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[git config]]"
  - "[[Níveis de configuração]]"
  - "[[MOC 08 - GitHub Fundamentos]]"
---
# Configurar identidade

Todo commit leva **nome** e **e-mail** do autor. Sem eles, o Git recusa o commit.

## Passo a passo
```bash
$ git config --global user.name "Ana Souza"
$ git config --global user.email "ana@exemplo.com"
$ git config --global --list
user.name=Ana Souza
user.email=ana@exemplo.com
```

## O que acontece sem identidade
```bash
$ git commit -m "Primeiro commit"
Author identity unknown

*** Please tell me who you are.

Run

  git config --global user.email "you@example.com"
  git config --global user.name "Your Name"

to set your account's default identity.
Omit --global to set the identity only in this repository.

fatal: unable to auto-detect email address (got 'ana@pc.(none)')
```
**Solução:** rode os dois comandos sugeridos com os seus dados.

## E-mail e GitHub
O GitHub associa commits à sua conta **pelo e-mail** do commit. Duas opções:

1. Usar um e-mail **verificado** na sua conta GitHub.
2. Usar o e-mail privado `noreply` do GitHub, no formato `ID+USUARIO@users.noreply.github.com` (você o encontra em *Settings → Emails*), se ativar a opção de manter seu e-mail privado.

```bash
$ git config --global user.email "12345678+anasouza@users.noreply.github.com"
```

> [!warning] Identidade não é autenticação
> `user.name` e `user.email` são **apenas texto**; qualquer pessoa pode escrever o seu e-mail em um commit. Para provar autoria use commits assinados — veja [[MOC 13 - Segurança]].

## Corrigindo a identidade
**Já fez commits com e-mail errado?**
- Último commit ainda não enviado: `git commit --amend --reset-author --no-edit`
- Vários commits: reescrever com rebase (veja [[MOC 05 - Rebase e Histórico]]).

> [!tip] Identidades diferentes (pessoal e trabalho)
> Use o nível local por projeto ou `includeIf` por pasta. Veja [[Níveis de configuração]].

> [!tip] Confira antes do primeiro commit
> `git config user.name && git config user.email` mostra a identidade que será usada no repositório atual.

Próximo: [[Configurar o editor padrão]]

---
⬅️ Voltar ao MOC: [[MOC 02 - Configuração]]
