---
titulo: "Organização lógica e sistemas de arquivos"
aliases:
  - "LBA"
  - "Partição"
  - "MBR"
  - "GPT"
  - "Inode"
  - "FAT"
  - "Alinhamento 4K"
tags:
  - "arquiteturadecomputadores"
  - "armazenamento"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[HDD]]"
  - "[[SSD]]"
  - "[[Conceito de memória virtual]]"
  - "[[Sistemas de Arquivos - Conceitos]]"
---

# Organização lógica e sistemas de arquivos

## Definição
O hardware oferece um vetor de **blocos lógicos** numerados por **LBA** (*Logical Block Address*); o **sistema de arquivos** organiza esses blocos em arquivos e diretórios.

## Como funciona
- **Setor**: 512 B (legado) ou **4 KiB** (*Advanced Format*). O SSD usa páginas físicas maiores (4–16 KiB): **alinhar** partições (início em múltiplos de 1 MiB) evita *read-modify-write*.
- **Particionamento:** **MBR** (LBA de 32 bits → máx. $2^{32}\times512\ \text{B} = 2$ TiB) × **GPT** (LBA de 64 bits, praticamente sem limite).
- **Estruturas** (estilo Unix/ext): **superbloco** (parâmetros), **bitmaps** de alocação, **tabela de inodes**, **blocos de dados**.
- **Inode**: metadados (dono, permissões, tamanho, tempos) + ponteiros: 12 **diretos**, 1 **indireto simples**, 1 **duplo**, 1 **triplo**.
- **FAT**: tabela encadeada de clusters (simples; usada em mídias removíveis).
- **Journaling** (ext4, NTFS, XFS) e **copy-on-write** (Btrfs, ZFS, APFS) preservam a consistência após falhas.
- **Cache de páginas** do SO mantém blocos em RAM (reduz E/S).

```mermaid
flowchart TB
    INODE["Inode"] --> D["12 ponteiros diretos"]
    INODE --> I1["Indireto simples → 1024 ponteiros"]
    INODE --> I2["Indireto duplo → 1024² ponteiros"]
    INODE --> I3["Indireto triplo → 1024³ ponteiros"]
```

## Exemplo resolvido
**Tamanho máximo de arquivo** (bloco de $4$ KiB, ponteiro de $4$ B → $1\,024$ ponteiros por bloco):
- Diretos: $12\times4\ \text{KiB}=48$ KiB.
- Indireto simples: $1\,024\times4\ \text{KiB}=4$ MiB.
- Duplo: $1\,024^2\times4\ \text{KiB}=4$ GiB.
- Triplo: $1\,024^3\times4\ \text{KiB}=4$ TiB.

Total $\approx 4{,}004$ TiB.

**Fragmentação interna:** arquivo de $10$ KiB em blocos de $4$ KiB → $3$ blocos $=12$ KiB (desperdício de $2$ KiB). Um milhão de arquivos de $1$ byte ocupa $10^6\times4\,096\approx4{,}1$ GB.

**Abrir `/home/a.txt`** (sem cache): inode da raiz → bloco do diretório raiz → inode de `home` → bloco do diretório → inode de `a.txt` → dados: ≈ 6 leituras; o **cache** de inodes/diretórios as evita.

## Erros comuns
> [!warning] Cuidado
> - Particionar discos de > 2 TiB com MBR.
> - Partições desalinhadas em SSD (escritas dobradas).
> - Confundir **setor** (hardware) com **bloco/cluster** (sistema de arquivos).
> - Achar que "excluir" apaga os dados fisicamente (libera ponteiros; no SSD o TRIM sinaliza).

## Dicas de prova
> [!question] Como cai
> Calcular o tamanho máximo de arquivo com ponteiros diretos/indiretos; comparar MBR × GPT.

## Resumo
LBA → blocos → inodes/diretórios; ponteiros multinível definem o tamanho máximo; journaling/COW garantem consistência; alinhar partições.

## Veja também

- [[Sistemas de Arquivos - Conceitos]]

↩ [[MOC 14 - Armazenamento]] · Próximo: [[Confiabilidade e disponibilidade]]
