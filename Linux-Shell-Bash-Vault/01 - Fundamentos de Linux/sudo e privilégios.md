---
titulo: "sudo e privilégios"
aliases: []
tags:
  - "linuxshellbash"
  - "fundamentos"
  - "permissoes"
tipo: "conceito"
nivel: "iniciante"
relacionados:
  - "[[Usuários e grupos]]"
  - "[[Permissões de arquivos - Linux Shell Bash]]"
  - "[[MOC 01 - Fundamentos de Linux]]"
  - "[[Processos e ps]]"
---

# sudo e privilégios

## Objetivo
Usar `sudo` e `su` com segurança, entendendo quando e por que elevar privilégios.

## Conceito
O princípio do **menor privilégio** recomenda trabalhar como usuário comum e elevar o acesso apenas para comandos que realmente precisam. O `sudo` executa **um comando** como outro usuário (por padrão, root), de acordo com as regras em `/etc/sudoers`.

- **Debian/Ubuntu:** membros do grupo `sudo` têm acesso administrativo.
- **Fedora/RHEL/Arch:** o grupo costuma ser `wheel`.
- **`su`:** troca de usuário usando a **senha do usuário de destino**; `sudo` usa a **senha do próprio usuário** (conforme a política).

## Sintaxe / Exemplos comentados

```bash
sudo apt update              # executa um comando como root (Debian/Ubuntu)
sudo -l                      # lista o que você pode executar com sudo
sudo -u www-data whoami      # executa como outro usuário
sudo -i                      # shell de login como root (ambiente do root)
sudo -s                      # shell como root mantendo mais do ambiente atual
sudo -k                      # esquece a autenticação em cache
su - aluno                   # shell de login como "aluno" (pede a senha dele)
id                           # confere o usuário efetivo
```

> [!warning] Edição de `/etc/sudoers`
> Nunca edite `/etc/sudoers` com um editor comum. Use `sudo visudo`, que valida a sintaxe antes de salvar; um erro pode bloquear todo acesso administrativo. Para regras adicionais, prefira arquivos em `/etc/sudoers.d/` (também via `visudo -f`).

### Redirecionamento com sudo
O redirecionamento é feito pelo **shell atual**, não pelo comando elevado:

```bash
# ERRADO: o "> /etc/exemplo.conf" é aberto pelo seu usuário, sem privilégios
sudo echo "chave=valor" > /etc/exemplo.conf

# CERTO: tee roda com privilégios e escreve o arquivo
echo "chave=valor" | sudo tee /etc/exemplo.conf >/dev/null

# Alternativa: um shell elevado interpreta o redirecionamento
sudo sh -c 'echo "chave=valor" > /etc/exemplo.conf'
```

## Armadilhas comuns
- **`sudo` com redirecionamento (`>`)** falha por permissão: use `tee` (e `tee -a` para anexar).
- **Rodar tudo como root:** erros viram desastres; use `sudo` só onde necessário.
- **`sudo !!`** repete o comando anterior com privilégios, mas confira o que será executado.
- **Ambiente diferente:** `sudo` limpa variáveis e redefine o `PATH` (`secure_path`); scripts podem se comportar de modo distinto.
- **Scripts com `sudo` dentro:** prefira rodar o script inteiro com privilégios ou documentar que ele pede elevação.

## Exercícios

1. Como saber quais comandos você pode executar com `sudo`?
2. Por que `sudo echo texto > /etc/arquivo` pode falhar?
3. Como editar `/etc/sudoers` com segurança?

> [!tip]- Gabarito
> 1. `sudo -l`.
> 2. Porque o redirecionamento é executado pelo seu shell sem privilégios, antes do `sudo` agir.
> 3. Com `sudo visudo`, que verifica a sintaxe antes de gravar.

## Veja também
- [[Usuários e grupos]]
- [[Permissões de arquivos - Linux Shell Bash]]
- [[Processos e ps]]
- [[MOC 01 - Fundamentos de Linux]]
