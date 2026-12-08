---
titulo: "HDD"
aliases:
  - "Disco rígido"
  - "Hard disk drive"
  - "Seek"
  - "Latência rotacional"
  - "Setor"
  - "Cilindro"
tags:
  - "arquiteturadecomputadores"
  - "armazenamento"
  - "calculo"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Visão geral de armazenamento]]"
  - "[[RAID]]"
  - "[[Desempenho de entrada e saída]]"
---

# HDD

## Definição
**HDD** (*Hard Disk Drive*) grava dados em **pratos magnéticos** que giram (5 400, 7 200 ou 15 000 RPM). **Cabeças** de leitura/escrita, ligadas a um **braço atuador**, acessam **trilhas** concêntricas divididas em **setores** (512 B ou 4 KiB). O conjunto de trilhas de mesmo raio em todas as superfícies é um **cilindro**.

## Como funciona
**Tempo de acesso:**

$$T_{acesso} = T_{seek} + T_{rot} + T_{transf} + T_{ctrl}$$

- **Seek**: mover a cabeça até a trilha (médio ≈ 4–10 ms).
- **Latência rotacional**: esperar o setor passar; média $=\tfrac12$ volta $=\dfrac{60}{2\cdot \text{RPM}}$ s.
- **Transferência**: $\dfrac{\text{bytes}}{\text{taxa}}$.
- **Controlador**: overhead (≈ 0,1–0,5 ms).

| RPM | Tempo de uma volta | Latência rotacional média |
|---|---|---|
| 5 400 | 11,1 ms | 5,56 ms |
| 7 200 | 8,33 ms | 4,17 ms |
| 15 000 | 4 ms | 2 ms |

**Gravação por zonas**: trilhas externas têm mais setores → taxa maior (mais rápido no começo do disco). Acesso **sequencial** evita seek e rotação; **aleatório** os paga a cada operação. O SO e o controlador usam **escalonamento de requisições** (elevador, NCQ) para reduzir movimento.

```mermaid
flowchart LR
    R["Requisição"] --> S["Seek\n(mover braço)"] --> ROT["Rotação\n(esperar o setor)"] --> T["Transferência"] --> D["Dados"]
```

## Exemplo resolvido
**Acesso aleatório de 4 KiB**, disco 7 200 RPM, seek médio $8$ ms, taxa $150$ MB/s, controlador $0{,}2$ ms:

$$T = 8 + 4{,}17 + \frac{4\,096}{150\times10^{6}}\times1000 + 0{,}2 \approx 8+4{,}17+0{,}03+0{,}2 = 12{,}4 \text{ ms}$$

- IOPS $\approx 1/12{,}4\text{ ms} \approx 81$.
- Vazão efetiva $=4\,096\ \text{B}/12{,}4\text{ ms} \approx 0{,}33$ MB/s — **$\approx 450\times$ menor** que os $150$ MB/s sequenciais.

**Capacidade (simplificada):** $4$ superfícies $\times$ $10^5$ trilhas $\times$ $500$ setores $\times$ $4\,096$ B $=8{,}19\times10^{11}$ B $\approx 819$ GB.

**Taxa sequencial:** $500$ setores $\times 4\,096$ B $=2{,}05$ MB por trilha; a $7\,200$ RPM ($120$ rev/s): $2{,}05\times120 \approx 246$ MB/s.

## Erros comuns
> [!warning] Cuidado
> - Usar a volta **inteira** como latência rotacional média (é meia volta).
> - Esquecer o seek ao calcular acessos aleatórios.
> - Supor taxa constante: varia com a zona do disco.

## Dicas de prova
> [!question] Como cai
> Calcular o tempo médio de acesso e IOPS de um HDD; comparar sequencial × aleatório.

## Resumo
$T=\text{seek}+\tfrac12\text{volta}+\text{transferência}+\text{controlador}$; ~80 IOPS aleatórios; sequencial é centenas de vezes mais eficiente.

↩ [[MOC 14 - Armazenamento]] · Próximo: [[SSD]]
