---
titulo: "Cheat Sheet - Permissões"
aliases:
  - "Cheat Sheet Permissões"
tags:
  - "linuxshellbash"
  - "cheat-sheet"
  - "permissoes"
tipo: "cheatsheet"
nivel: "iniciante"
relacionados:
  - "[[Permissões de arquivos - Linux Shell Bash]]"
  - "[[MOC 09 - Cheat Sheets]]"
  - "[[Usuários e grupos]]"
  - "[[sudo e privilégios]]"
  - "[[Segurança em scripts]]"
---

# Cheat Sheet - Permissões

## Objetivo
Consulta rápida de leitura e alteração de permissões, donos, `umask`, bits especiais e valores recomendados.

## Conceito
Cada arquivo tem permissões para **u** (dono), **g** (grupo) e **o** (outros): `r` (4), `w` (2), `x` (1). Detalhes em [[Permissões de arquivos - Linux Shell Bash]], [[Usuários e grupos]] e [[sudo e privilégios]].

## Sintaxe / Exemplos comentados

### Leitura de `ls -l`
```text
-rwxr-xr--  1 ana dev 1200 nov 18 10:00 script.sh
│└┬┘└┬┘└┬┘
│ │  │  └ outros: r--  = 4
│ │  └─── grupo:  r-x  = 5
│ └────── dono:   rwx  = 7   → 754
└──────── tipo: - arquivo, d diretório, l link, c/b dispositivo, p pipe, s socket
```

### Tabela octal
| Octal | Símbolos | Significado |
|---|---|---|
| `0` | `---` | Nada |
| `1` | `--x` | Executar |
| `2` | `-w-` | Escrever |
| `3` | `-wx` | Escrever e executar |
| `4` | `r--` | Ler |
| `5` | `r-x` | Ler e executar |
| `6` | `rw-` | Ler e escrever |
| `7` | `rwx` | Tudo |

### O que `r`, `w`, `x` significam
| Bit | Em arquivos | Em diretórios |
|---|---|---|
| `r` | Ler o conteúdo | Listar os nomes |
| `w` | Alterar o conteúdo | Criar, renomear e apagar itens |
| `x` | Executar | Entrar e acessar itens pelo nome |

### chmod
```bash
chmod 644 arq             chmod 755 script.sh        chmod 600 chave
chmod u+x arq             chmod g-w arq              chmod a+r arq
chmod u=rwx,g=rx,o= arq   chmod go-rwx arq           chmod +x script.sh
chmod -R u+rwX,go-w dir   # X: x só em diretórios (e em arquivos já executáveis)
chmod --reference=ref arq # copia as permissões de outro arquivo (GNU)
```

### chown e chgrp
```bash
sudo chown ana arq            sudo chown ana:dev arq       sudo chown :dev arq
sudo chown -R ana:dev dir     chgrp dev arq                # grupo: precisa pertencer a ele
sudo chown -h ana link        # altera o link e não o alvo
```

### umask
| `umask` | Arquivos | Diretórios |
|---|---|---|
| `022` | `644` | `755` |
| `027` | `640` | `750` |
| `077` | `600` | `700` |
| `002` | `664` | `775` |

Base: `666` para arquivos e `777` para diretórios, **menos** a máscara. Veja o valor atual com `umask` e a forma simbólica com `umask -S`.

### Bits especiais
| Bit | Octal | Efeito | Exemplo |
|---|---|---|---|
| setuid | `4000` (`u+s`) | Executa com os privilégios do **dono** | `/usr/bin/passwd` |
| setgid | `2000` (`g+s`) | Executa com o **grupo**; em diretórios, novos itens herdam o grupo | Diretórios de projeto |
| sticky | `1000` (`+t`) | Só o dono pode remover seus itens | `/tmp` (`1777`) |

Aparecem como `s`/`S` (no lugar de `x`) e `t`/`T` no `ls -l`; maiúscula indica que o bit `x` correspondente **não** está ativo.

### Valores recomendados
| Item | Modo |
|---|---|
| Arquivos comuns | `644` |
| Diretórios e scripts executáveis | `755` |
| Arquivos privados | `600` |
| Diretórios privados (`~/.ssh`) | `700` |
| Chave privada SSH | `600` |
| Diretório compartilhado por grupo | `2775` |
| Diretório de uso público com *sticky* | `1777` |

### Consultas úteis
```bash
stat -c '%a %U:%G %n' arq          # modo octal, dono:grupo e nome (GNU)
ls -ld dir                          # permissões do próprio diretório
namei -l /caminho/completo/arq      # permissões de cada componente do caminho
find . -perm 777 -type f            # arquivos com permissão exata
find . -perm -u+x -type f           # arquivos executáveis pelo dono
find / -xdev -perm -4000 -type f 2>/dev/null   # arquivos setuid (auditoria)
id                                   # seus UID, GID e grupos
```

### ACLs (permissões extras por usuário)
```bash
getfacl arq
setfacl -m u:maria:rw arq           # dá rw à usuária maria
setfacl -x u:maria arq              # remove a entrada
```
Exige suporte do sistema de arquivos e do pacote `acl`. Um `+` no final do `ls -l` indica ACL presente.

> [!warning] Cuidado com `-R`
> `chmod -R` e `chown -R` em `/`, `~`, `/etc` ou `/usr` podem danificar o sistema. Confirme o caminho com `pwd` e teste no laboratório (`/tmp/lab-linux`).

## Armadilhas comuns
- `chmod 777` como "solução": descubra a causa (dono, grupo, `x` do diretório).
- `chmod -R 644 dir` remove o `x` dos diretórios; use `X`.
- Sem `x` em um diretório do caminho, o acesso falha mesmo com `r` no arquivo.
- `setuid` em scripts é ignorado pelo kernel Linux.
- Mudança de grupo só vale em novas sessões (`newgrp` ou logout/login).
- Sistemas NTFS/exFAT não guardam permissões Unix.

## Exercícios

1. Converta `rw-r-----` para octal e escreva o `chmod` correspondente.
2. Qual é o resultado de `umask 077` para arquivos e diretórios novos?
3. Como tornar um diretório compartilhado de modo que arquivos novos herdem o grupo?

> [!tip]- Gabarito
> 1. `640`; `chmod 640 arquivo`.
> 2. Arquivos `600` e diretórios `700`.
> 3. `chgrp grupo dir && chmod 2775 dir` (setgid no diretório).

## Veja também
- [[Permissões de arquivos - Linux Shell Bash]]
- [[Usuários e grupos]]
- [[sudo e privilégios]]
- [[Segurança em scripts]]
- [[MOC 09 - Cheat Sheets]]
