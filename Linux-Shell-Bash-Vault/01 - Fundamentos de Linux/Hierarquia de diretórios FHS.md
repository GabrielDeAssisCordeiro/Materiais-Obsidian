---
titulo: "Hierarquia de diretórios FHS"
aliases: []
tags:
  - "linuxshellbash"
  - "fundamentos"
  - "arquivos"
tipo: "conceito"
nivel: "iniciante"
relacionados:
  - "[[Tudo é arquivo]]"
  - "[[Distribuições Linux]]"
  - "[[MOC 01 - Fundamentos de Linux]]"
  - "[[Permissões de arquivos - Linux Shell Bash]]"
---

# Hierarquia de diretórios FHS

## Objetivo
Saber onde ficam as coisas em um sistema Linux e interpretar caminhos absolutos e relativos.

## Conceito
O **FHS** (*Filesystem Hierarchy Standard*) padroniza a organização de diretórios. Existe uma **única árvore** com raiz em `/`; discos e partições são **montados** em pontos dessa árvore (não há letras de unidade como `C:`).

| Diretório | Conteúdo |
|---|---|
| `/` | Raiz de toda a árvore |
| `/bin`, `/sbin` | Binários essenciais (usuário e administração) |
| `/usr` | Programas, bibliotecas e documentação (`/usr/bin`, `/usr/lib`, `/usr/share`) |
| `/etc` | Configuração do sistema (texto) |
| `/home` | Diretórios pessoais dos usuários |
| `/root` | Diretório pessoal do superusuário |
| `/var` | Dados variáveis: logs (`/var/log`), filas, caches |
| `/tmp` | Arquivos temporários (podem ser apagados na reinicialização) |
| `/dev` | Arquivos de dispositivos |
| `/proc` | Sistema de arquivos virtual com informações de processos e kernel |
| `/sys` | Informações do kernel sobre dispositivos e drivers |
| `/run` | Dados de execução (PIDs, sockets) desde o último boot |
| `/boot` | Kernel, initramfs e bootloader |
| `/lib`, `/lib64` | Bibliotecas essenciais |
| `/opt` | Software de terceiros "autocontido" |
| `/mnt`, `/media` | Pontos de montagem temporários e de mídias removíveis |
| `/srv` | Dados servidos pelo sistema (web, FTP) |

> [!tip] Merged /usr
> Em distribuições modernas, `/bin`, `/sbin` e `/lib` são **links simbólicos** para `/usr/bin`, `/usr/sbin` e `/usr/lib` (o chamado *usrmerge*). Confira com `ls -ld /bin`.

### Caminhos
- **Absoluto:** começa em `/` (`/etc/passwd`).
- **Relativo:** parte do diretório atual (`../docs/nota.txt`).
- Atalhos: `.` (atual), `..` (pai), `~` (home do usuário), `-` (diretório anterior em `cd -`).

## Sintaxe / Exemplos comentados

```bash
# Lista o primeiro nível da árvore
ls /

# Verifica se /bin é link simbólico (usrmerge)
ls -ld /bin

# Onde estão os logs e a configuração
ls /var/log | head
ls /etc | head

# Informação de CPU lida diretamente do kernel via /proc
head -n 5 /proc/cpuinfo

# Navegação com caminhos relativos em um laboratório
mkdir -p /tmp/lab-linux/a/b/c
cd /tmp/lab-linux/a/b/c
pwd           # /tmp/lab-linux/a/b/c
cd ../..      # sobe dois níveis
pwd           # /tmp/lab-linux/a
cd -          # volta ao diretório anterior
cd            # sem argumentos: vai para o home
```

## Armadilhas comuns
- **Guardar dados importantes em `/tmp`:** pode ser limpo automaticamente.
- **Editar arquivos em `/usr` à mão:** gerenciadores de pacotes podem sobrescrevê-los; configurações locais vão em `/etc`.
- **Confundir `/root` com `/`:** `/root` é o home do root; `/` é a raiz.
- **`cd` com variável vazia:** `cd "$DIR"` com `DIR` vazio leva ao home; valide a variável antes.

## Exercícios

1. Onde ficam, tipicamente, os logs do sistema?
2. Qual é a diferença entre `/bin` e `/usr/bin` em um sistema com usrmerge?
3. Partindo de `/tmp/lab-linux/a/b/c`, escreva um caminho relativo para `/tmp/lab-linux/a`.

> [!tip]- Gabarito
> 1. Em `/var/log` (além do `journald`, consultado com `journalctl`).
> 2. Nenhuma prática: `/bin` é um link simbólico para `/usr/bin`.
> 3. `../..`

## Veja também
- [[Tudo é arquivo]]
- [[Distribuições Linux]]
- [[Permissões de arquivos - Linux Shell Bash]]
- [[MOC 01 - Fundamentos de Linux]]
