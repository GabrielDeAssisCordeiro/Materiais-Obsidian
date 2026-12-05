---
titulo: "Níveis de configuração"
aliases:
  - "system global local"
  - "Escopos de configuração"
tags:
  - "gitgithub"
  - "configuracao"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[git config]]"
  - "[[O arquivo .gitconfig]]"
  - "[[Configurar identidade]]"
---
# Níveis de configuração

O Git lê configurações de **vários arquivos**. Quando a mesma chave aparece em mais de um, vence o nível **mais específico**.

```mermaid
flowchart TB
    S["system<br/>(todos os usuários)"] --> G["global<br/>(seu usuário)"]
    G --> L["local<br/>(este repositório)"]
    L --> W["worktree<br/>(esta worktree)"]
    W --> V{{"Valor efetivo<br/>vence o mais específico"}}
```

| Nível | Onde fica | Quando usar |
|---|---|---|
| **system** | `/etc/gitconfig` (Linux/macOS). No Windows, dentro da pasta de instalação do Git, em `etc\gitconfig` | Padrões para a máquina inteira (raro) |
| **global** | `~/.gitconfig` ou `~/.config/git/config` | Suas preferências pessoais em todos os projetos |
| **local** | `.git/config` dentro do repositório | Exceções de um projeto (ex.: e-mail do trabalho) |
| **worktree** | `.git/config.worktree` | Valores só para uma [worktree](https://git-scm.com/docs/git-worktree) específica (exige `extensions.worktreeConfig`) |

## Precedência
```text
worktree  >  local  >  global  >  system
```

> [!example] Mesma chave em dois níveis
> ```bash
> $ git config --global user.email "ana@pessoal.com"
> $ git config user.email "ana@empresa.com.br"     # local
> $ git config user.email
> ana@empresa.com.br
> $ git config --show-scope --get user.email
> local	ana@empresa.com.br
> ```

## Configuração condicional (`includeIf`)
Para usar identidades diferentes por pasta sem lembrar de configurar cada repositório:

```ini
# ~/.gitconfig
[user]
	name = Ana Souza
	email = ana@pessoal.com

[includeIf "gitdir:~/trabalho/"]
	path = ~/.gitconfig-trabalho
```

```ini
# ~/.gitconfig-trabalho
[user]
	email = ana@empresa.com.br
```
Qualquer repositório dentro de `~/trabalho/` passa a usar o e-mail corporativo automaticamente.

> [!tip] Onde está meu arquivo global?
> `git config --global --list --show-origin` mostra o caminho exato.

> [!warning] Não coloque segredos
> Arquivos de configuração são texto puro. Nunca grave senhas ou tokens neles; use um *credential helper* (veja [[MOC 13 - Segurança]]).

Próximo: [[Configurar identidade]]

---
⬅️ Voltar ao MOC: [[MOC 02 - Configuração]]
