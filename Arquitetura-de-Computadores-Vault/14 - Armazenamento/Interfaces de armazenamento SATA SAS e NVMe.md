---
titulo: "Interfaces de armazenamento: SATA, SAS e NVMe"
aliases:
  - "SATA"
  - "SAS"
  - "NVMe"
  - "AHCI"
  - "M.2"
  - "U.2"
  - "NVMe-oF"
  - "Interfaces de disco"
tags:
  - "arquiteturadecomputadores"
  - "armazenamento"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[PCIe]]"
  - "[[SSD]]"
  - "[[DMA]]"
---

# Interfaces de armazenamento: SATA, SAS e NVMe

## Definição
Protocolos e enlaces físicos que ligam o dispositivo de armazenamento ao computador:
- **SATA** (*Serial ATA*): interface de consumo para HDD/SSD (protocolo **AHCI**).
- **SAS** (*Serial Attached SCSI*): interface corporativa, *full-duplex*, com *multipath* e dois portos.
- **NVMe** (*NVM Express*): protocolo desenhado para flash, sobre **PCIe**.

## Como funciona
| Interface | Enlace | Taxa bruta | Vazão útil | Filas |
|---|---|---|---|---|
| SATA III | 1 faixa | 6 Gb/s (8b/10b) | ≈ 600 MB/s | 1 fila × 32 comandos |
| SAS-3 | 1 faixa | 12 Gb/s (8b/10b) | ≈ 1,2 GB/s | muitos comandos |
| NVMe PCIe Gen 3 x4 | 4 faixas | 8 GT/s cada | ≈ 3,9 GB/s | até 65 535 filas × 65 535 comandos |
| NVMe PCIe Gen 4 x4 | 4 faixas | 16 GT/s cada | ≈ 7,9 GB/s | idem |

$$BW_{SATA} = 6\times10^{9}\times\frac{8}{10}\times\frac18 = 600\ \text{MB/s}$$

**Por que NVMe é mais rápido:** liga-se diretamente ao PCIe da CPU (sem controlador SATA intermediário), tem **filas por núcleo** (sem *lock* global), comandos mais simples e menor latência de software.

Formatos: **M.2** (SATA ou NVMe), **U.2/U.3** e **E1.S/E3.S** (servidores), **PCIe add-in**. **NVMe-oF** estende o protocolo pela rede (Ethernet/RDMA, Fibre Channel).

```mermaid
flowchart LR
    CPU["CPU / PCIe root"] -- "PCIe x4" --> NVME["SSD NVMe"]
    CPU --- PCH["Chipset"] -- SATA --> SSDS["SSD/HDD SATA"]
    CPU --- HBA["Controlador SAS (HBA/RAID)"] -- SAS --> DISCOS["Discos SAS"]
```

## Exemplo resolvido
SSD SATA saturado: $\approx550$ MB/s. SSD NVMe Gen 4 x4: $\approx7\,000$ MB/s sustentados:

$$\frac{7\,000}{550} \approx 12{,}7\times$$

Em leitura aleatória de $4$ KiB com filas profundas: SATA ≈ $10^{5}$ IOPS; NVMe ≈ $10^{6}$ IOPS (ordem de grandeza) — com $\text{vazão}=\text{IOPS}\times4\,096$: $10^{6}\times4\,096\approx4{,}1$ GB/s.

**Latência de software:** com AHCI, cada comando passa por camadas de emulação de disco; NVMe reduz a dezenas de µs de overhead de pilha.

## Erros comuns
> [!warning] Cuidado
> - Confundir M.2 (formato físico) com NVMe (protocolo): há M.2 SATA.
> - Esquecer o overhead 8b/10b ao converter Gb/s em MB/s.
> - Achar que SATA III = 6 GB/s (é 6 **Gb**/s → 600 **MB**/s).

## Dicas de prova
> [!question] Como cai
> Converter taxa bruta em vazão útil; justificar a vantagem do NVMe sobre SATA.

## Resumo
SATA ≈ 600 MB/s, SAS ≈ 1,2 GB/s por faixa, NVMe Gen 4 x4 ≈ 7,9 GB/s com milhares de filas; M.2 é formato, NVMe é protocolo.

↩ [[MOC 14 - Armazenamento]] · Próximo: [[RAID]]
