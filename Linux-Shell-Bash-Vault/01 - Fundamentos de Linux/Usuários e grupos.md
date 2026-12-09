---
titulo: "Usuários e grupos"
aliases: []
tags:
  - "linuxshellbash"
  - "fundamentos"
  - "permissoes"
tipo: "conceito"
nivel: "iniciante"
relacionados:
  - "[[Permissões de arquivos - Linux Shell Bash]]"
  - "[[sudo e privilégios]]"
  - "[[MOC 01 - Fundamentos de Linux]]"
  - "[[Processos e ps]]"
---

# Usuários e grupos

## Objetivo
Entender como o Linux identifica usuários e grupos e consultar essas informações pelo terminal.

## Conceito
Cada usuário tem um **UID** e pertence a um grupo primário (**GID**) e, opcionalmente, a grupos secundários. O kernel trabalha com números; os nomes são apenas rótulos mapeados em arquivos.

| Arquivo | Conteúdo |
|---|---|
| `/etc/passwd` | Contas: `nome:x:UID:GID:comentário:home:shell` |
| `/etc/shadow` | Hashes de senha (legível só por root) |
| `/etc/group` | Grupos: `nome:x:GID:membros` |

- **root** tem UID 0 e ignora a maioria das verificações de permissão.
- Contas de sistema costumam ter UID baixo (geralmente < 1000); usuários comuns começam em 1000 na maioria das distribuições (em algumas, 500).
- Grupos servem para compartilhar acesso a arquivos e recursos.

## Sintaxe / Exemplos comentados

```bash
whoami                # nome do usuário efetivo
id                    # UID, GID e todos os grupos
id -u                 # apenas o UID
groups                # grupos do usuário atual
getent passwd "$USER" # registro da conta (funciona também com LDAP etc.)
getent group sudo     # membros de um grupo (o nome varia: sudo, wheel)

# Campos de /etc/passwd: usuário e shell
cut -d: -f1,7 /etc/passwd | head -n 5
```

### Administração (requer privilégios)

> [!warning] Operações administrativas
> Os comandos abaixo alteram contas do sistema. Teste em uma máquina virtual ou contêiner, não no seu computador principal.

```bash
sudo useradd -m -s /bin/bash aluno     # cria usuário com home e shell
sudo passwd aluno                      # define a senha
sudo groupadd estudo                   # cria grupo
sudo usermod -aG estudo aluno          # adiciona ao grupo SEM remover os atuais
sudo userdel -r aluno                  # remove usuário e seu home
```

> [!tip] Diferenças entre distros
> Debian/Ubuntu também oferecem `adduser`/`deluser` (interativos, mais amigáveis). `useradd` é o comando de baixo nível presente em todas.

## Armadilhas comuns
- **`usermod -G` sem `-a`** substitui todos os grupos secundários; use `-aG`.
- **Mudanças de grupo só valem em novas sessões:** faça logout/login ou use `newgrp`.
- **Editar `/etc/passwd` à mão** sem cuidado pode travar o acesso; use `vipw` ou os comandos próprios.
- **`id` ≠ `whoami` em alguns casos:** com `sudo`, o usuário efetivo muda; veja [[sudo e privilégios]].

## Exercícios

1. Mostre seu UID, GID e a lista de grupos.
2. Liste as 5 primeiras contas de `/etc/passwd` mostrando somente nome e shell.
3. Qual opção evita perder os grupos atuais ao adicionar um usuário a um novo grupo?

> [!tip]- Gabarito
> 1. `id` (ou `id -u`, `id -g`, `id -Gn`).
> 2. `cut -d: -f1,7 /etc/passwd | head -n 5`
> 3. `usermod -aG grupo usuário` (o `-a` de *append*).

## Veja também
- [[Permissões de arquivos - Linux Shell Bash]]
- [[sudo e privilégios]]
- [[Processos e ps]]
- [[MOC 01 - Fundamentos de Linux]]
