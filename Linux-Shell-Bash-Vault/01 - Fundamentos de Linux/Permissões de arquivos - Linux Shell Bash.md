---
titulo: "Permissões de arquivos - Linux Shell Bash"
aliases: []
tags:
  - "linuxshellbash"
  - "fundamentos"
  - "permissoes"
tipo: "conceito"
nivel: "iniciante"
relacionados:
  - "[[Usuários e grupos]]"
  - "[[sudo e privilégios]]"
  - "[[Tudo é arquivo]]"
  - "[[MOC 01 - Fundamentos de Linux]]"
  - "[[Permissões de Arquivos]]"
  - "[[chmod e chown]]"
---

# Permissões de arquivos - Linux Shell Bash

## Objetivo
Ler e alterar permissões com `chmod`, `chown`, `chgrp` e `umask`, em notação simbólica e octal.

## Conceito
Cada arquivo tem três classes de acesso: **u** (dono), **g** (grupo) e **o** (outros). Para cada uma, três bits: **r** (leitura), **w** (escrita) e **x** (execução).

```text
-rwxr-xr--  1 ana  dev  1200 nov 18 10:00 script.sh
 │└┬┘└┬┘└┬┘
 │ │  │  └─ outros: r--  (4)
 │ │  └──── grupo:  r-x  (5)
 │ └─────── dono:   rwx  (7)
 └───────── tipo: arquivo regular
```

### Significado em arquivos × diretórios
| Bit | Arquivo | Diretório |
|---|---|---|
| `r` | ler o conteúdo | listar nomes (`ls`) |
| `w` | modificar o conteúdo | criar, renomear e apagar entradas |
| `x` | executar | atravessar/entrar (`cd`, acessar itens) |

### Notação octal
`r=4`, `w=2`, `x=1`. Somando: `rwx=7`, `rw-=6`, `r-x=5`, `r--=4`. Exemplo: `644` = `rw-r--r--`; `755` = `rwxr-xr-x`.

### Bits especiais
- **setuid (4xxx):** executa com os privilégios do dono do arquivo (ex.: `passwd`).
- **setgid (2xxx):** executa com o grupo do arquivo; em diretórios, novos arquivos herdam o grupo.
- **sticky (1xxx):** em diretórios, só o dono do arquivo (ou o do diretório) pode removê-lo (ex.: `/tmp`).

### umask
Máscara que **remove** permissões de arquivos novos. Base: `666` para arquivos e `777` para diretórios.
Com `umask 022`: arquivos `644`, diretórios `755`. Com `umask 077`: arquivos `600`, diretórios `700`.

## Sintaxe / Exemplos comentados

```bash
mkdir -p /tmp/lab-linux/perm && cd /tmp/lab-linux/perm || exit 1
touch nota.txt script.sh
ls -l

chmod 644 nota.txt          # octal: rw-r--r--
chmod u+x script.sh         # simbólico: adiciona execução ao dono
chmod go-w nota.txt         # remove escrita de grupo e outros
chmod a+r nota.txt          # a = todos
chmod u=rwx,g=rx,o= script.sh   # define cada classe explicitamente
chmod 1777 /tmp/lab-linux/perm  # sticky bit em um diretório de laboratório

# Alterar dono e grupo normalmente exige privilégios
sudo chown root:root nota.txt   # dono:grupo
chgrp "$(id -gn)" nota.txt      # troca o grupo para um que você pertença

# Aplicar recursivamente (CUIDADO com o caminho!)
chmod -R u+rwX,go-w /tmp/lab-linux/perm   # X: x só em diretórios e arquivos já executáveis

# umask em ação (apenas na sessão atual)
umask             # mostra a máscara atual, ex.: 0022
umask 077
touch privado.txt && mkdir privado.d
ls -ld privado.txt privado.d   # -rw------- e drwx------
umask 022         # restaura
```

> [!warning] Recursividade
> `chmod -R` e `chown -R` aplicados a `/`, `~` ou `/etc` por engano podem danificar o sistema. Confira o caminho com `pwd` e `ls` antes.

> [!example] Tornar um script executável
> ```bash
> printf '#!/bin/bash\necho "Olá!"\n' > ola.sh
> chmod +x ola.sh
> ./ola.sh
> ```

## Armadilhas comuns
- **`chmod 777` como "solução":** abre o arquivo a todos; descubra a causa real (dono, grupo, `x` do diretório).
- **Sem `x` no diretório**, não adianta ter `r` no arquivo dentro dele.
- **Scripts não executam** sem `x` ou fora do `PATH`: use `./script.sh` ou `bash script.sh`.
- **setuid em scripts** é ignorado pelo kernel Linux por segurança.
- **`chmod -R 644 pasta`** remove o `x` dos diretórios e impede o acesso a eles; prefira `X`.

## Exercícios

1. Qual é a notação octal de `rwxr-x---`?
2. Com `umask 027`, quais permissões terão um arquivo e um diretório novos?
3. Dê ao grupo permissão de leitura em `nota.txt` sem alterar as demais classes.
4. Por que `/tmp` costuma ter permissão `1777`?

> [!tip]- Gabarito
> 1. `750`.
> 2. Arquivo: `640` (666 − 027); diretório: `750` (777 − 027).
> 3. `chmod g+r nota.txt`.
> 4. Todos podem criar arquivos nele, mas o sticky bit impede que apaguem os arquivos dos outros.

## Veja também
- [[Usuários e grupos]]
- [[sudo e privilégios]]
- [[Tudo é arquivo]]
- [[MOC 01 - Fundamentos de Linux]]
- [[Permissões de Arquivos]]
- [[chmod e chown]]
