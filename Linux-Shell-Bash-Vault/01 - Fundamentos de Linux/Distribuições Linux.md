---
titulo: "Distribuições Linux"
aliases: []
tags:
  - "linuxshellbash"
  - "fundamentos"
tipo: "conceito"
nivel: "iniciante"
relacionados:
  - "[[Kernel vs distribuição]]"
  - "[[Hierarquia de diretórios FHS]]"
  - "[[MOC 01 - Fundamentos de Linux]]"
  - "[[MOC 06 - Administração]]"
  - "[[Linux]]"
---

# Distribuições Linux

## Objetivo
Conhecer as principais famílias de distribuições, seus gerenciadores de pacotes e como escolher uma para estudar.

## Conceito
Cada distribuição empacota o kernel e o software de um jeito próprio. Para o estudo de shell, o que mais importa é a **família** (que define o gerenciador de pacotes) e o **shell padrão de `/bin/sh`**.

| Família | Exemplos | Pacotes | Gerenciador | `/bin/sh` (típico) |
|---|---|---|---|---|
| Debian | Debian, Ubuntu, Linux Mint | `.deb` | `apt` | Dash |
| Red Hat | Fedora, RHEL, Rocky, AlmaLinux | `.rpm` | `dnf` | Bash (modo POSIX) |
| Arch | Arch Linux, Manjaro | `.pkg.tar.*` | `pacman` | Bash (modo POSIX) |
| SUSE | openSUSE, SLES | `.rpm` | `zypper` | Bash (modo POSIX) |
| Alpine | Alpine Linux | `.apk` | `apk` | BusyBox `ash` |

> [!tip] Qual escolher?
> Para aprender: **Ubuntu/Debian** (muita documentação), **Fedora** (software recente) ou **Arch** (aprofunda o conhecimento do sistema). Em qualquer caso, use máquina virtual, contêiner ou WSL.

### Ciclos de lançamento
- **Fixo/LTS:** versões estáveis com suporte longo (Debian estável, Ubuntu LTS, RHEL).
- **Rolling release:** atualizações contínuas (Arch, openSUSE Tumbleweed).

## Sintaxe / Exemplos comentados

```bash
# Descobre a distribuição e a família (campo ID_LIKE)
cat /etc/os-release

# Carrega as variáveis do arquivo e usa-as no shell atual
. /etc/os-release
echo "Sistema: $NAME $VERSION_ID"
echo "Família:  ${ID_LIKE:-$ID}"

# Descobre quem é o /bin/sh neste sistema
ls -l /bin/sh
```

> [!example] Saída típica de `ls -l /bin/sh`
> No Debian/Ubuntu: `/bin/sh -> dash`. Em Fedora/Arch: `/bin/sh -> bash`.

```bash
# Detecta o gerenciador de pacotes disponível
for pm in apt dnf pacman zypper apk; do
  if command -v "$pm" >/dev/null 2>&1; then
    echo "Gerenciador encontrado: $pm"
  fi
done
```

## Armadilhas comuns
- **Assumir que todo comando existe em todas as distros:** `apt` não existe no Fedora, `dnf` não existe no Debian.
- **Escrever scripts com `#!/bin/sh` usando recursos do Bash:** em sistemas com Dash, `[[ ]]` e arrays falham. Veja [[MOC 04 - Bash Fundamentos]].
- **Alpine usa musl e BusyBox:** algumas opções de utilitários GNU não existem.
- **`ID_LIKE` pode estar ausente:** em distros-base (Debian, Arch) use `ID`.

## Exercícios

1. Descubra qual é a sua distribuição e a versão.
2. Verifique para onde aponta `/bin/sh` no seu sistema.
3. Qual família usa `dnf` e qual usa `pacman`?

> [!tip]- Gabarito
> 1. `. /etc/os-release; echo "$NAME $VERSION_ID"`
> 2. `ls -l /bin/sh` (ou `readlink -f /bin/sh`).
> 3. `dnf`: família Red Hat (Fedora, RHEL…); `pacman`: família Arch.

## Veja também
- [[Kernel vs distribuição]]
- [[Hierarquia de diretórios FHS]]
- [[MOC 06 - Administração]]
- [[MOC 01 - Fundamentos de Linux]]
- [[Linux]]
