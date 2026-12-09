---
titulo: "Kernel vs distribuição"
aliases: []
tags:
  - "linuxshellbash"
  - "fundamentos"
tipo: "conceito"
nivel: "iniciante"
relacionados:
  - "[[Distribuições Linux]]"
  - "[[História e filosofia Unix]]"
  - "[[MOC 01 - Fundamentos de Linux]]"
  - "[[Hierarquia de diretórios FHS]]"
---

# Kernel vs distribuição

## Objetivo
Distinguir o kernel Linux de uma distribuição e saber consultar essas informações no sistema.

## Conceito
- **Kernel:** núcleo do sistema. Gerencia CPU, memória, processos, dispositivos e sistemas de arquivos, e expõe serviços aos programas por meio de **chamadas de sistema** (*system calls*).
- **Userland (espaço de usuário):** programas que rodam sobre o kernel: shell, utilitários GNU, bibliotecas (como a glibc), servidores gráficos etc.
- **Distribuição:** kernel + userland + gerenciador de pacotes + configurações padrão + repositórios.

```text
 Aplicações (navegador, editor, seus scripts)
 ─────────────────────────────────────────────
 Shell · utilitários (ls, grep, ...) · bibliotecas
 ─────────────────────────────────────────────  ← chamadas de sistema
 Kernel Linux (processos, memória, drivers, FS)
 ─────────────────────────────────────────────
 Hardware
```

> [!tip] Espaço do kernel × espaço de usuário
> Programas comuns não acessam o hardware diretamente: pedem ao kernel via chamadas de sistema (`open`, `read`, `write`, `fork`, `execve`…). Isso garante isolamento e segurança.

## Sintaxe / Exemplos comentados

```bash
# Versão do kernel em execução
uname -r

# Todas as informações disponíveis (kernel, hostname, arquitetura)
uname -a

# Arquitetura do processador
uname -m

# Identificação da distribuição (arquivo padronizado nas distros modernas)
cat /etc/os-release

# Módulos do kernel carregados (drivers carregáveis)
lsmod | head

# Mensagens do kernel (pode exigir sudo em algumas distros)
dmesg 2>/dev/null | tail -n 5
```

> [!example] Mesmo kernel, distribuições diferentes
> Ubuntu, Fedora e Arch podem executar versões parecidas do kernel; o que muda é o userland, o gerenciador de pacotes (`apt`, `dnf`, `pacman`) e as políticas padrão. Veja [[Distribuições Linux]].

## Armadilhas comuns
- **Atualizar a distribuição não significa trocar o kernel em uso:** o novo kernel só entra em ação após reiniciar.
- **`uname -r` não mostra a distribuição:** use `/etc/os-release`.
- **Em contêineres**, `uname -r` mostra o kernel do **host**, pois contêineres compartilham o kernel.
- **`dmesg` pode ser restrito** a root em sistemas com `kernel.dmesg_restrict` ativado.

## Exercícios

1. Descubra a versão do seu kernel e a arquitetura da máquina.
2. Mostre apenas o nome "bonito" da distribuição usando `/etc/os-release`.
3. Explique por que dois sistemas com o mesmo kernel podem se comportar de forma diferente.

> [!tip]- Gabarito
> 1. `uname -r` e `uname -m`.
> 2. `grep '^PRETTY_NAME=' /etc/os-release` (ou `. /etc/os-release; echo "$PRETTY_NAME"`).
> 3. Porque o userland, os pacotes, o init e as configurações padrão são definidos pela distribuição.

## Veja também
- [[Distribuições Linux]]
- [[História e filosofia Unix]]
- [[Hierarquia de diretórios FHS]]
- [[MOC 01 - Fundamentos de Linux]]
