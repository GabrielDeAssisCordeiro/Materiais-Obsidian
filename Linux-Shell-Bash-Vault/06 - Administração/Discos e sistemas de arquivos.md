---
titulo: "Discos e sistemas de arquivos"
aliases: []
tags:
  - "linuxshellbash"
  - "administracao"
  - "discos"
tipo: "conceito"
nivel: "intermediario"
relacionados:
  - "[[Hierarquia de diretórios FHS]]"
  - "[[Tudo é arquivo]]"
  - "[[MOC 06 - Administração]]"
  - "[[Permissões de arquivos - Linux Shell Bash]]"
  - "[[Compressão e backup]]"
  - "[[Sistemas de Arquivos - Conceitos]]"
  - "[[df e du]]"
  - "[[mount]]"
---

# Discos e sistemas de arquivos

## Objetivo
Inspecionar discos e partições, medir uso de espaço, montar e desmontar sistemas de arquivos e entender o `/etc/fstab`.

## Conceito
- **Dispositivo de bloco:** disco ou partição (`/dev/sda`, `/dev/sda1`, `/dev/nvme0n1p1`, `/dev/vda1`).
- **Sistema de arquivos:** estrutura gravada na partição (ext4, xfs, btrfs, vfat/exfat, ntfs…).
- **Montagem:** anexa um sistema de arquivos a um **ponto de montagem** na árvore única de diretórios ([[Hierarquia de diretórios FHS]]).
- **UUID/LABEL:** identificadores estáveis; os nomes `/dev/sdX` podem mudar entre inicializações.

| Ferramenta | Uso |
|---|---|
| `lsblk` | Árvore de dispositivos de bloco e pontos de montagem |
| `blkid` | UUID, LABEL e tipo do sistema de arquivos |
| `findmnt` | Árvore de montagens atual |
| `df` | Espaço **livre/usado por sistema de arquivos** |
| `du` | Espaço **usado por arquivos/diretórios** |
| `mount` / `umount` | Monta / desmonta |
| `fdisk`, `parted`, `gdisk` | Particionamento (**destrutivo**) |
| `mkfs.*` | Cria sistema de arquivos (**destrutivo**) |
| `fsck` | Verifica/repara (com o sistema de arquivos **desmontado**) |

## Sintaxe / Exemplos comentados

### Inspeção (seguro)
```bash
lsblk                                  # dispositivos e montagens
lsblk -f                               # com tipo de FS, LABEL e UUID
lsblk -o NAME,SIZE,TYPE,FSTYPE,MOUNTPOINT
sudo blkid                             # UUIDs (exige privilégios para ler todos)
findmnt                                # árvore de montagens
findmnt /                              # detalhes da raiz
cat /proc/mounts | head                # lista do kernel

df -h                                  # espaço por FS, em unidades legíveis
df -hT                                 # inclui o tipo
df -h /var /home                       # só desses
df -i                                  # uso de inodes (o disco pode "encher" por falta de inodes)
```

### Uso por diretório
```bash
du -sh /var/log                        # total de um diretório
du -h --max-depth=1 /var | sort -h     # um nível, ordenado (GNU)
du -sh ~/* 2>/dev/null | sort -h | tail -n 5
du -ah /tmp 2>/dev/null | sort -rh | head -n 10   # 10 maiores itens (-a inclui arquivos)
du -sh --exclude='*.log' /var/log      # com exclusão
ls -lhS /var/log | head                # maiores arquivos de um diretório
```
`df` e `du` podem divergir: arquivos apagados que ainda estão **abertos** por processos continuam ocupando espaço (`lsof +L1` mostra isso).

### Montagem
```bash
# Montar uma imagem de disco de laboratório (seguro, sem tocar nos discos reais)
mkdir -p /tmp/lab-linux/disco && cd /tmp/lab-linux/disco || exit 1
dd if=/dev/zero of=imagem.img bs=1M count=32 status=none   # arquivo de 32 MiB
mkfs.ext4 -q imagem.img                                    # formata o ARQUIVO (não um disco real)
mkdir -p ponto
sudo mount -o loop imagem.img ponto                        # monta via dispositivo loop
df -h ponto
sudo touch ponto/teste.txt
sudo umount ponto                                          # desmonta
```
> [!warning] Cuidado com `dd`, `mkfs` e particionadores
> Estes comandos **destroem dados** se apontarem para um disco real (`/dev/sda`…). No laboratório acima o alvo é um **arquivo** (`imagem.img`). Antes de qualquer operação em dispositivos reais, confirme o nome com `lsblk` e tenha backup.

```bash
sudo mount /dev/sdb1 /mnt              # montar uma partição (exemplo genérico; confira o dispositivo!)
sudo mount -o ro /dev/sdb1 /mnt        # somente leitura
sudo umount /mnt                       # desmontar (pelo ponto ou pelo dispositivo)
sudo umount -l /mnt                    # "lazy": último recurso
fuser -vm /mnt                         # quem está usando o ponto de montagem
lsof +D /mnt 2>/dev/null | head        # arquivos abertos (pode ser lento)
```
Erro "target is busy" significa que há um processo (ou seu shell) dentro do ponto de montagem: saia com `cd` e feche os arquivos.

### /etc/fstab
Define montagens automáticas, uma por linha, com seis campos:
```text
# <dispositivo>                           <ponto>  <tipo>  <opções>          <dump> <fsck>
UUID=0a1b2c3d-1111-2222-3333-444455556666  /        ext4    defaults,noatime  0      1
UUID=AAAA-BBBB                             /boot/efi vfat   umask=0077        0      2
UUID=ffff0000-...                          /dados   xfs     defaults,nofail   0      2
tmpfs                                      /tmp     tmpfs   defaults,size=2G  0      0
```
```bash
sudo cp /etc/fstab /etc/fstab.bak       # backup antes de editar
sudo findmnt --verify                   # verifica o fstab (util-linux recente)
sudo mount -a                           # testa montar tudo do fstab (detecta erros antes do reboot)
```
Use **UUID** em vez de `/dev/sdX`; `nofail` evita travar o boot se um disco opcional estiver ausente.

### Opções de montagem úteis
| Opção | Efeito |
|---|---|
| `ro` / `rw` | Somente leitura / leitura e escrita |
| `noexec` | Impede executar binários |
| `nosuid` | Ignora setuid/setgid |
| `nodev` | Ignora arquivos de dispositivo |
| `noatime` | Não atualiza tempo de acesso (menos escrita) |
| `nofail` | Não falha o boot se estiver ausente |
| `users`, `user` | Permite que usuários comuns montem |

### Criação de sistemas de arquivos (referência — destrutivo)
```bash
# NÃO execute em discos com dados. Exemplos de sintaxe:
# sudo mkfs.ext4 -L dados /dev/sdX1
# sudo mkfs.xfs  -L dados /dev/sdX1
# sudo mkswap /dev/sdX2 && sudo swapon /dev/sdX2
```

### Swap e memória
```bash
swapon --show                           # áreas de swap
free -h                                 # memória e swap
```

> [!example] Descobrir "quem encheu o disco"
> ```bash
> df -h /                                              # confirma qual FS está cheio
> sudo du -xh / --max-depth=2 2>/dev/null | sort -rh | head -n 15
> ```
> O `-x` não atravessa outros sistemas de arquivos, evitando contar `/proc`, `/mnt` etc.

## Armadilhas comuns
- **Confundir `df` com `du`:** medem coisas diferentes (FS × arquivos).
- **Disco "cheio" com espaço sobrando:** inodes esgotados (`df -i`) ou arquivos apagados ainda abertos.
- **`/dev/sdX` mudando de nome:** use UUID/LABEL no `fstab`.
- **Erro no `fstab`:** pode impedir o boot; teste com `mount -a` e use `nofail` em discos opcionais.
- **Desmontar com processos dentro:** "target is busy".
- **Remover pendrive sem `umount`** causa perda de dados (cache de escrita); use `sync` e `umount`.
- **Executar `mkfs`/`dd` no dispositivo errado.**
- **`du -sh *`** não conta arquivos ocultos; use `du -sh .[!.]* *`.
- **NTFS/exFAT** não guardam permissões Unix; o `chmod` não tem efeito sem opções de montagem.

## Exercícios

1. Qual comando mostra o tipo de sistema de arquivos e o UUID de cada partição?
2. Liste os 5 maiores itens (um nível) em `/var`.
3. Por que o `df` pode indicar disco cheio mesmo quando a soma do `du` é menor?
4. Como testar mudanças no `/etc/fstab` sem reiniciar?

> [!tip]- Gabarito
> 1. `lsblk -f` (ou `blkid`).
> 2. `du -h --max-depth=1 /var 2>/dev/null | sort -rh | head -n 6` (a 1ª linha é o total).
> 3. Arquivos apagados que ainda estão abertos por processos continuam ocupando espaço.
> 4. `sudo mount -a` (e `sudo findmnt --verify`).

## Veja também
- [[Hierarquia de diretórios FHS]]
- [[Tudo é arquivo]]
- [[Permissões de arquivos - Linux Shell Bash]]
- [[Compressão e backup]]
- [[MOC 06 - Administração]]
- [[Sistemas de Arquivos - Conceitos]]
- [[df e du]]
- [[mount]]
