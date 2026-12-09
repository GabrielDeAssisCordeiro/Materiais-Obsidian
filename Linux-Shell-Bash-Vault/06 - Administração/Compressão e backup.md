---
titulo: "Compressão e backup"
aliases: []
tags:
  - "linuxshellbash"
  - "administracao"
  - "backup"
tipo: "conceito"
nivel: "intermediario"
relacionados:
  - "[[SSH scp e rsync]]"
  - "[[Cron e systemd timers]]"
  - "[[MOC 06 - Administração]]"
  - "[[Discos e sistemas de arquivos]]"
  - "[[Padrões de scripts robustos]]"
  - "[[MOC 08 - Projetos]]"
---

# Compressão e backup

## Objetivo
Criar, listar e extrair arquivos com `tar`; comprimir com `gzip`, `bzip2`, `xz`, `zstd` e `zip`; e montar uma rotina de backup confiável e verificável.

## Conceito
- **`tar`** (*tape archive*) **agrupa** arquivos e diretórios em um único arquivo (preservando permissões, donos, datas e links), **sem comprimir** por si só.
- **Compressores** reduzem um único fluxo/arquivo: `gzip` (`.gz`, rápido, onipresente), `bzip2` (`.bz2`), `xz` (`.xz`, maior taxa, mais lento), `zstd` (`.zst`, rápido e bom equilíbrio; pacote `zstd`).
- Combinados: `.tar.gz` (ou `.tgz`), `.tar.xz`, `.tar.zst`.
- **`zip`/`unzip`:** formato comum no Windows; comprime arquivos individualmente.

| Compressor | Velocidade | Taxa | Extensão |
|---|---|---|---|
| `gzip` | Rápido | Média | `.gz` |
| `bzip2` | Lento | Boa | `.bz2` |
| `xz` | Muito lento (compressão) | Excelente | `.xz` |
| `zstd` | Muito rápido | Boa a excelente | `.zst` |

### Opções principais do tar
| Opção | Função |
|---|---|
| `-c` | Cria arquivo |
| `-x` | Extrai |
| `-t` | Lista o conteúdo |
| `-f arq` | Nome do arquivo (**obrigatória**, geralmente a última das opções agrupadas) |
| `-v` | Verboso |
| `-z` / `-j` / `-J` | gzip / bzip2 / xz |
| `--zstd` | zstd |
| `-C dir` | Muda para `dir` antes de agir |
| `--exclude=padrão` | Exclui |
| `-p` | Preserva permissões (padrão ao extrair como root) |
| `--strip-components=N` | Remove N níveis de caminho ao extrair |
| `-a` | Escolhe o compressor pela extensão (GNU) |

## Sintaxe / Exemplos comentados

```bash
mkdir -p /tmp/lab-linux/backup/origem/{docs,src}
cd /tmp/lab-linux/backup || exit 1
echo "relatório" > origem/docs/relatorio.txt
echo "echo oi"   > origem/src/oi.sh
echo "lixo"      > origem/src/cache.tmp

# Criar
tar -cvf origem.tar origem/                  # só empacota
tar -czvf origem.tar.gz origem/              # empacota e comprime com gzip
tar -caf origem.tar.xz origem/               # -a: xz pela extensão
tar -czf origem2.tar.gz --exclude='*.tmp' origem/   # com exclusão
tar -czf docs.tar.gz -C origem docs          # -C: caminhos relativos dentro do tar (sem "origem/")

# Listar (sempre confira antes de extrair!)
tar -tzf origem.tar.gz
tar -tvf origem.tar                          # com permissões e tamanhos

# Extrair
mkdir -p restaurado
tar -xzf origem.tar.gz -C restaurado         # extrai em outro diretório
tar -xzf origem.tar.gz -C restaurado origem/docs/relatorio.txt   # só um arquivo
tar -xzf origem.tar.gz --strip-components=1 -C restaurado        # remove o 1º nível ("origem/")
```

> [!tip] Memorize: **c**riar, **x**trair, **t**estar/listar
> A letra `f` vem por último porque é seguida do nome do arquivo: `tar -czf nome.tar.gz pasta` (o nome logo após `f`).

### Compressores diretos
```bash
echo "texto repetido texto repetido texto repetido" > dados.txt
gzip dados.txt                       # cria dados.txt.gz e REMOVE o original
gzip -k dados.txt                    # -k mantém o original (se o original ainda existir)
gunzip dados.txt.gz                  # ou: gzip -d
gzip -9 arquivo                      # máxima compressão (-1 mais rápido)
gzip -c arquivo > arquivo.gz         # saída em stdout, original intacto
zcat arquivo.gz | head               # lê sem descomprimir em disco (zless, zgrep também)
xz -T0 arquivo                       # xz com todos os núcleos
zstd -T0 arquivo                     # zstd
zip -r projeto.zip origem/           # zip recursivo
unzip -l projeto.zip                 # lista
unzip projeto.zip -d saida/          # extrai em outro diretório
```

### Verificação de integridade
```bash
gzip -t origem.tar.gz && echo "gzip íntegro"
tar -tzf origem.tar.gz >/dev/null && echo "tar legível"
sha256sum origem.tar.gz > origem.tar.gz.sha256    # gera o hash
sha256sum -c origem.tar.gz.sha256                 # verifica (OK / FAILED)
```

### Backup pela rede (sem arquivo intermediário)
```bash
tar -czf - -C /tmp/lab-linux/backup origem | ssh ana@servidor 'cat > /backup/origem.tar.gz'
ssh ana@servidor 'tar -czf - /var/www' > www.tar.gz
```
O `-f -` usa stdout/stdin. Para sincronizações incrementais, veja `rsync` em [[SSH scp e rsync]].

### Script de backup com rotação
```bash
#!/usr/bin/env bash
set -euo pipefail

ORIGEM=${1:?uso: $0 ORIGEM DESTINO [DIAS]}
DESTINO=${2:?uso: $0 ORIGEM DESTINO [DIAS]}
DIAS=${3:-7}

[[ -d $ORIGEM ]] || { echo "origem inexistente: $ORIGEM" >&2; exit 66; }
mkdir -p -- "$DESTINO"

nome="backup-$(basename -- "$ORIGEM")-$(date +%Y%m%d-%H%M%S).tar.gz"
tmp=$(mktemp "$DESTINO/.tmp.XXXXXX")
trap 'rm -f -- "$tmp"' EXIT                       # limpa se algo falhar

tar -czf "$tmp" -C "$(dirname -- "$ORIGEM")" "$(basename -- "$ORIGEM")"
tar -tzf "$tmp" >/dev/null                        # confere se o arquivo é legível
mv -- "$tmp" "$DESTINO/$nome"                     # publicação atômica (mesmo FS)
( cd "$DESTINO" && sha256sum "$nome" > "$nome.sha256" )

# rotação: apaga backups com mais de $DIAS dias (confira com -print antes de usar -delete)
find "$DESTINO" -maxdepth 1 -name 'backup-*.tar.gz*' -mtime +"$DIAS" -print -delete
echo "backup criado: $DESTINO/$nome"
```
Agende com [[Cron e systemd timers]] e teste a **restauração** periodicamente.

### Regra 3-2-1 (conceito)
Mantenha **3** cópias dos dados, em **2** tipos de mídia diferentes, com **1** cópia fora do local. Um backup que nunca foi restaurado é apenas uma suposição.

### Outros utilitários
```bash
dd if=/dev/zero of=/tmp/lab-linux/teste.img bs=1M count=10 status=progress   # cópia bruta (dd é destrutivo com dispositivos reais!)
cpio, 7z, rar                         # outros formatos (pacotes opcionais)
borg, restic, duplicity               # backups com deduplicação, criptografia e retenção
```
Para dados importantes, ferramentas como **restic** ou **BorgBackup** oferecem deduplicação, criptografia e controle de versões.

> [!warning] Extrair arquivos desconhecidos
> Liste (`tar -tf`) antes de extrair: um tar pode conter caminhos absolutos ou com `../`. O GNU tar remove `/` inicial e avisa, mas, como root, extrair de fontes não confiáveis em `/` é perigoso. Extraia em um diretório vazio (`-C`).

## Armadilhas comuns
- **`gzip arquivo` remove o original:** use `-k` ou `-c`.
- **Esquecer `-C`** e embutir caminhos longos no tar (ou extrair no lugar errado).
- **Extrair em diretório não vazio** misturando arquivos; extraia em um diretório novo.
- **Caminhos absolutos** (`tar -czf x.tgz /etc`): o tar remove o `/` inicial, mas prefira `-C / etc`.
- **`tar -czf backup.tar.gz .`** dentro do próprio diretório inclui o arquivo de backup em si (com aviso "file changed as we read it"); grave em outro lugar.
- **Backup de bancos de dados em uso por cópia de arquivos** gera dados inconsistentes; use as ferramentas de dump do banco.
- **Nunca testar a restauração.**
- **Permissões e donos** só são totalmente preservados ao extrair como root (ou com `--same-owner`).
- **Mesmo disco = não é backup:** falha de hardware leva original e cópia.
- **`--delete` em rsync/rotação sem simular.**

## Exercícios

1. Crie um `.tar.gz` do diretório `origem` excluindo arquivos `.tmp` e liste o conteúdo.
2. Extraia apenas `origem/docs/relatorio.txt` para outro diretório.
3. Qual é a diferença entre `gzip arquivo` e `gzip -c arquivo > arquivo.gz`?
4. Como verificar a integridade de um backup depois de criado?

> [!tip]- Gabarito
> 1. `tar -czf o.tar.gz --exclude='*.tmp' origem/ && tar -tzf o.tar.gz`
> 2. `tar -xzf o.tar.gz -C destino origem/docs/relatorio.txt`
> 3. O primeiro substitui/remove o original; o segundo mantém o original e escreve o compactado no stdout.
> 4. `gzip -t`, `tar -tzf ... >/dev/null`, `sha256sum -c` e, principalmente, um teste de restauração.

## Veja também
- [[SSH scp e rsync]]
- [[Cron e systemd timers]]
- [[Discos e sistemas de arquivos]]
- [[Padrões de scripts robustos]]
- [[MOC 08 - Projetos]]
- [[MOC 06 - Administração]]
