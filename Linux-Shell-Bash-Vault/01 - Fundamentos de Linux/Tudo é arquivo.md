---
titulo: "Tudo é arquivo"
aliases: []
tags:
  - "linuxshellbash"
  - "fundamentos"
  - "arquivos"
tipo: "conceito"
nivel: "iniciante"
relacionados:
  - "[[Hierarquia de diretórios FHS]]"
  - "[[Permissões de arquivos - Linux Shell Bash]]"
  - "[[MOC 01 - Fundamentos de Linux]]"
  - "[[Processos e ps]]"
  - "[[MOC 02 - Terminal e Shell]]"
---

# Tudo é arquivo

## Objetivo
Compreender a abstração "tudo é arquivo", reconhecer os tipos de arquivo e distinguir links físicos de simbólicos.

## Conceito
No Unix, muitos recursos (documentos, diretórios, dispositivos, pipes, sockets, informações do kernel) são acessados pela mesma interface: abrir, ler, escrever e fechar. Por isso ferramentas genéricas como `cat` e redirecionamentos funcionam em coisas muito diferentes.

### Tipos de arquivo
O primeiro caractere de `ls -l` indica o tipo:

| Símbolo | Tipo | Exemplo |
|---|---|---|
| `-` | Arquivo regular | `/etc/hostname` |
| `d` | Diretório | `/home` |
| `l` | Link simbólico | `/bin` (em usrmerge) |
| `c` | Dispositivo de caracteres | `/dev/null`, `/dev/tty` |
| `b` | Dispositivo de blocos | `/dev/sda` |
| `p` | Pipe nomeado (FIFO) | criado por `mkfifo` |
| `s` | Socket | sockets em `/run` |

### Inodes e links
Um **inode** guarda os metadados de um arquivo (dono, permissões, tamanhos, blocos). O **nome** fica na entrada do diretório, que aponta para o inode.

- **Link físico (hard link):** outro nome para o **mesmo inode**. Só no mesmo sistema de arquivos e não para diretórios.
- **Link simbólico (symlink):** arquivo que contém um **caminho**. Pode apontar para outro sistema de arquivos ou diretório e pode ficar "quebrado".

### Arquivos especiais úteis
- `/dev/null`: descarta tudo o que é escrito; leitura devolve fim de arquivo.
- `/dev/zero`: fornece bytes zero infinitamente.
- `/dev/urandom`: bytes pseudoaleatórios.
- `/proc` e `/sys`: informações do kernel lidas como arquivos.

## Sintaxe / Exemplos comentados

```bash
mkdir -p /tmp/lab-linux/tipos && cd /tmp/lab-linux/tipos || exit 1

echo "olá" > original.txt          # arquivo regular
ln original.txt fisico.txt         # link físico (mesmo inode)
ln -s original.txt simbolico.txt   # link simbólico
mkfifo canal                       # pipe nomeado

# -i mostra o número do inode; observe que original e fisico são iguais
ls -li

# stat mostra metadados completos, incluindo o número de links
stat original.txt

# file identifica o tipo pelo conteúdo/metadados
file original.txt simbolico.txt canal /dev/null

# Descartar saída de erro com /dev/null
ls /caminho/inexistente 2>/dev/null

# Lendo o kernel como arquivo
cat /proc/loadavg
```

> [!example] Hard link vs symlink
> Apague `original.txt` e depois execute `cat fisico.txt` (continua funcionando, o inode ainda tem um nome) e `cat simbolico.txt` (falha: o caminho aponta para algo que não existe mais).

```bash
rm original.txt
cat fisico.txt        # ok
cat simbolico.txt     # erro: arquivo ou diretório inexistente
```

## Armadilhas comuns
- **Links simbólicos relativos** são resolvidos a partir do diretório do link, não do diretório atual.
- **`rm` em um symlink remove o link, não o alvo**; mas `rm -r link/` com barra final pode ter comportamento inesperado: evite barras ao remover links.
- **Hard links em outras partições** não são possíveis; o erro é "Invalid cross-device link".
- **Apagar um arquivo que um processo mantém aberto** não libera o espaço até o processo fechá-lo.

## Exercícios

1. Crie um arquivo, um hard link e um symlink para ele; compare os inodes.
2. O que acontece com cada link se o arquivo original for apagado?
3. Qual é o tipo de `/dev/null` e para que serve?

> [!tip]- Gabarito
> 1. Use `ln` e `ln -s`, depois `ls -li`: o hard link tem o mesmo inode; o symlink tem outro.
> 2. O hard link continua válido; o symlink fica quebrado.
> 3. Dispositivo de caracteres (`c`); descarta o que for escrito nele.

## Veja também
- [[Hierarquia de diretórios FHS]]
- [[Permissões de arquivos - Linux Shell Bash]]
- [[Processos e ps]]
- [[MOC 02 - Terminal e Shell]]
- [[MOC 01 - Fundamentos de Linux]]
