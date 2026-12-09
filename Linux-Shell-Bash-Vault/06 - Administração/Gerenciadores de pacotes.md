---
titulo: "Gerenciadores de pacotes"
aliases: []
tags:
  - "linuxshellbash"
  - "administracao"
tipo: "conceito"
nivel: "iniciante"
relacionados:
  - "[[Distribuições Linux]]"
  - "[[systemd e journalctl]]"
  - "[[MOC 06 - Administração]]"
  - "[[sudo e privilégios]]"
  - "[[Padrões de scripts robustos]]"
---

# Gerenciadores de pacotes

## Objetivo
Instalar, atualizar, consultar e remover software com `apt`, `dnf` e `pacman`, e escrever scripts que detectem o gerenciador disponível.

## Conceito
Um **pacote** reúne arquivos, metadados e dependências. O **gerenciador de pacotes** baixa pacotes de **repositórios** (verificando assinaturas), resolve dependências e registra o que foi instalado, permitindo atualizar e remover com limpeza. Veja as famílias em [[Distribuições Linux]].

| Tarefa | apt (Debian/Ubuntu) | dnf (Fedora/RHEL) | pacman (Arch) |
|---|---|---|---|
| Atualizar índices | `apt update` | (automático; `dnf makecache`) | `pacman -Sy` (veja o aviso abaixo) |
| Atualizar o sistema | `apt upgrade` | `dnf upgrade` | `pacman -Syu` |
| Instalar | `apt install pkg` | `dnf install pkg` | `pacman -S pkg` |
| Remover | `apt remove pkg` | `dnf remove pkg` | `pacman -R pkg` |
| Remover com configs | `apt purge pkg` | (n/a) | `pacman -Rns pkg` |
| Buscar | `apt search termo` | `dnf search termo` | `pacman -Ss termo` |
| Informações | `apt show pkg` | `dnf info pkg` | `pacman -Si pkg` |
| Listar instalados | `apt list --installed` | `dnf list installed` | `pacman -Q` |
| Dono de um arquivo | `dpkg -S /caminho` | `dnf provides /caminho` | `pacman -Qo /caminho` |
| Arquivos de um pacote | `dpkg -L pkg` | `rpm -ql pkg` | `pacman -Ql pkg` |
| Remover órfãos | `apt autoremove` | `dnf autoremove` | `pacman -Rns $(pacman -Qdtq)` |
| Limpar cache | `apt clean` | `dnf clean all` | `pacman -Sc` |

Todos exigem privilégios de administrador para alterar o sistema (`sudo`; veja [[sudo e privilégios]]).

> [!warning] Arch: não faça atualização parcial
> No Arch, `pacman -Sy pacote` (sincroniza e instala sem atualizar o sistema) é **não suportado** e pode quebrar dependências. Use `pacman -Syu` e instale em seguida (ou `pacman -Syu pacote`).

## Sintaxe / Exemplos comentados

Os comandos que alteram o sistema devem ser testados em uma máquina virtual ou contêiner.

```bash
# --- Debian/Ubuntu ---
sudo apt update                    # atualiza a lista de pacotes disponíveis
apt list --upgradable              # o que pode ser atualizado
sudo apt install htop              # instala
apt show htop                      # detalhes, dependências
sudo apt install -y --no-install-recommends tree   # sem perguntas, sem recomendados
sudo apt remove htop
sudo apt autoremove                # dependências que ninguém mais usa

# --- Fedora/RHEL ---
sudo dnf install htop
dnf info htop
sudo dnf upgrade --refresh
dnf provides '*/bin/dig'           # qual pacote fornece o dig?
dnf history                        # histórico de transações (permite desfazer)

# --- Arch ---
sudo pacman -Syu                   # atualiza tudo
sudo pacman -S htop
pacman -Qi htop                    # informações do pacote instalado
```

### Descobrir o gerenciador em um script
```bash
#!/usr/bin/env bash
detect_pm() {
  local pm
  for pm in apt-get dnf pacman zypper apk; do
    if command -v "$pm" >/dev/null 2>&1; then
      printf '%s\n' "$pm"
      return 0
    fi
  done
  return 1
}

pm=$(detect_pm) || { echo "nenhum gerenciador reconhecido" >&2; exit 1; }
echo "Gerenciador: $pm"
```

### Instalação idempotente (só se faltar)
```bash
pkg_installed() { dpkg -s "$1" >/dev/null 2>&1; }      # Debian/Ubuntu

for p in curl git; do
  if pkg_installed "$p"; then
    echo "já instalado: $p"
  else
    sudo apt-get install -y "$p"
  fi
done
```
Em scripts use `apt-get` (interface estável); o `apt` é pensado para uso interativo e avisa que sua saída não é estável.

### Repositórios e chaves
```bash
cat /etc/apt/sources.list /etc/apt/sources.list.d/* 2>/dev/null   # Debian/Ubuntu
ls /etc/yum.repos.d/                                              # Fedora/RHEL
cat /etc/pacman.conf                                              # Arch
```
Adicione repositórios de terceiros somente de fontes confiáveis e prefira chaves em `/etc/apt/keyrings` (ou `signed-by`) em vez do antigo `apt-key`, que está obsoleto.

> [!tip] Outros formatos
> **Flatpak**, **Snap** e **AppImage** distribuem aplicações independentemente da distribuição. Gerenciadores de linguagens (`pip`, `npm`, `cargo`) são separados: evite misturá-los com pacotes do sistema (use ambientes virtuais).

## Armadilhas comuns
- **Esquecer `apt update`** antes de instalar: o índice local pode apontar para versões que já saíram do repositório.
- **Instalar `.deb`/`.rpm` avulsos** sem dependências: prefira `apt install ./arquivo.deb` ou `dnf install ./arquivo.rpm`, que resolvem dependências.
- **`-y` sem conferir:** pode remover pacotes importantes junto com dependências.
- **Dois gerenciadores ao mesmo tempo:** o `apt`/`dpkg` mantém um bloqueio; aguarde o outro terminar (não apague o arquivo de lock).
- **`pip install` global** pode conflitar com pacotes da distribuição; use `venv` ou `pipx`.
- **Interromper uma atualização** no meio pode deixar o sistema inconsistente (`sudo dpkg --configure -a` ajuda no Debian).
- **Scripts com `apt` interativo** travam em perguntas; em automação use `DEBIAN_FRONTEND=noninteractive` e `-y`.

## Exercícios

1. Qual comando mostra qual pacote forneceu o arquivo `/usr/bin/dig` em cada família?
2. Por que `apt update` e `apt upgrade` são comandos diferentes?
3. Escreva um laço que instale `curl` e `git` apenas se não estiverem instalados (Debian/Ubuntu).
4. Qual é o risco de `pacman -Sy pacote` no Arch?

> [!tip]- Gabarito
> 1. Debian/Ubuntu: `dpkg -S /usr/bin/dig`; Fedora/RHEL: `dnf provides /usr/bin/dig`; Arch: `pacman -Qo /usr/bin/dig`.
> 2. `update` atualiza o **índice** de pacotes; `upgrade` instala as versões novas dos pacotes já instalados.
> 3. `for p in curl git; do dpkg -s "$p" >/dev/null 2>&1 || sudo apt-get install -y "$p"; done`
> 4. É uma atualização parcial: o pacote pode exigir bibliotecas mais novas que as instaladas, quebrando o sistema.

## Veja também
- [[Distribuições Linux]]
- [[sudo e privilégios]]
- [[systemd e journalctl]]
- [[Padrões de scripts robustos]]
- [[MOC 06 - Administração]]
