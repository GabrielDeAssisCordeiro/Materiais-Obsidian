---
titulo: "RAID"
aliases:
  - "Redundant Array of Independent Disks"
  - "RAID 0"
  - "RAID 1"
  - "RAID 5"
  - "RAID 6"
  - "RAID 10"
  - "Paridade"
  - "Striping"
tags:
  - "arquiteturadecomputadores"
  - "armazenamento"
  - "calculo"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[HDD]]"
  - "[[Confiabilidade e disponibilidade]]"
  - "[[Visão geral de armazenamento]]"
---

# RAID

## Definição
**RAID** (*Redundant Array of Independent Disks*) combina vários discos em uma unidade lógica para ganhar **desempenho**, **redundância** ou ambos. Técnicas: **striping** (dividir dados em faixas entre discos), **espelhamento** (cópias) e **paridade** (XOR).

## Como funciona
Para $N$ discos de capacidade $C$:

| Nível | Técnica | Capacidade útil | Tolera falhas | Observação |
|---|---|---|---|---|
| **RAID 0** | Striping | $N\,C$ | 0 | Máximo desempenho, sem proteção |
| **RAID 1** | Espelhamento | $C$ (par) | 1 por par | Leitura rápida; capacidade 50% |
| **RAID 5** | Striping + paridade distribuída | $(N-1)\,C$ | 1 | Penalidade de escrita 4 E/S |
| **RAID 6** | Dupla paridade | $(N-2)\,C$ | 2 | Penalidade de escrita 6 E/S |
| **RAID 10** | Espelhos + striping | $N\,C/2$ | 1 por espelho (≥1) | Bom desempenho e proteção; 2 E/S por escrita |

**Paridade:** $P = D_1\oplus D_2\oplus\dots\oplus D_{N-1}$. Qualquer bloco perdido é refeito por XOR dos demais. **Atualização pequena** (*read-modify-write*): $P_{novo}=P_{ant}\oplus D_{ant}\oplus D_{novo}$ → ler dado e paridade antigos, gravar dado e paridade novos (**4 E/S**).

```mermaid
flowchart LR
    subgraph RAID5["RAID 5 (4 discos)"]
        A["Disco 1: D1 D4 P3"] --- B["Disco 2: D2 P2 D5"] --- C["Disco 3: P1 D3 D6"] --- D["Disco 4: ..."]
    end
```

## Exemplo resolvido
**Paridade:** $D_1=1011$, $D_2=0110$, $D_3=1100$ → $P=1011\oplus0110\oplus1100=0001$. Se $D_2$ falhar: $D_2 = D_1\oplus D_3\oplus P = 1011\oplus1100\oplus0001 = 0110$ ✓.

**Capacidade com 6 discos de 4 TB:** RAID 0 $=24$ TB; RAID 5 $=20$ TB; RAID 6 $=16$ TB; RAID 10 $=12$ TB.

**Reconstrução (RAID 5, 6×4 TB):** ler os $5$ discos restantes ($20$ TB) e gravar o novo: $4\ \text{TB}/150\ \text{MB/s} = 26\,667$ s $\approx 7{,}4$ h (mais, sob carga). Com taxa de erro não corrigível (URE) de $10^{-14}$/bit: bits lidos $=20\times10^{12}\times8=1{,}6\times10^{14}$ → erros esperados $=1{,}6$; $P(\text{sem URE})=e^{-1{,}6}\approx 20\%$ — por isso **RAID 6** (ou discos corporativos com $10^{-15}$, $P\approx85\%$) é preferido em discos grandes. (Estimativa conservadora com taxas de especificação.)

**Escrita aleatória:** $1\,000$ escritas pequenas/s → RAID 5: $4\,000$ E/S/s nos discos; RAID 10: $2\,000$.

## Erros comuns
> [!warning] Cuidado
> - Achar que **RAID não substitui backup** (protege contra falha de disco, não contra exclusão, corrupção ou ransomware).
> - Confundir RAID 10 (1+0) com RAID 0+1.
> - Esquecer o desempenho degradado durante a reconstrução.
> - Calcular a capacidade do RAID 5 como $N\,C$.

## Dicas de prova
> [!question] Como cai
> Capacidade útil, tolerância a falhas e penalidade de escrita por nível; recuperar um bloco com XOR.

## Resumo
RAID 0 = velocidade, 1 = espelho, 5 = 1 paridade, 6 = 2 paridades, 10 = espelho + striping; paridade via XOR; RAID ≠ backup.

↩ [[MOC 14 - Armazenamento]] · Próximo: [[Organização lógica e sistemas de arquivos]]
