---
titulo: "USB"
aliases:
  - "Universal Serial Bus"
  - "USB-C"
  - "USB 3"
  - "USB4"
  - "Enumeração USB"
  - "Host e dispositivo"
tags:
  - "arquiteturadecomputadores"
  - "entrada-saida"
  - "calculo"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[PCIe]]"
  - "[[Barramentos]]"
  - "[[Interrupções de entrada e saída]]"
---

# USB

## Definição
**USB** (*Universal Serial Bus*) é a interface serial para periféricos externos (teclado, mouse, discos, câmeras, carregadores). Topologia em **árvore**, com um **host** (que inicia todas as transferências) e até **127** dispositivos por controlador, via *hubs*.

## Como funciona
| Padrão (nome atual) | Taxa de sinalização | Observação |
|---|---|---|
| USB 2.0 (High Speed) | 480 Mb/s | até ~60 MB/s teóricos |
| USB 3.2 Gen 1 (3.0) | 5 Gb/s | codificação 8b/10b → 4 Gb/s úteis (500 MB/s) |
| USB 3.2 Gen 2 | 10 Gb/s | 128b/132b |
| USB 3.2 Gen 2×2 | 20 Gb/s | 2 faixas |
| USB4 | 40 Gb/s | baseado em Thunderbolt 3, túnel de PCIe/DisplayPort |

- **Conector USB-C** ≠ protocolo: um cabo/porta USB-C pode ser USB 2.0 ou USB4; também transporta energia (**USB Power Delivery**, até centenas de watts nas especificações mais recentes).
- **Enumeração** (ao conectar): detecção → *reset* → atribuição de endereço → leitura de **descritores** (classe, fabricante, produto) → o SO carrega o **driver** adequado.
- **Tipos de transferência:** **controle** (configuração), **bulk** (grandes blocos, sem garantia de tempo — discos), **interrupt** (pequenos, periódicos — teclado/mouse via **polling** do host) e **isócrona** (tempo garantido — áudio/vídeo).
- Classes padrão (HID, armazenamento em massa, áudio) evitam drivers específicos.

```mermaid
flowchart TB
    H["Host (controlador USB)"] --- HUB["Hub"] --- D1["Teclado (HID)"]
    HUB --- D2["Pen drive (armazenamento)"]
    H --- D3["Webcam (vídeo)"]
```

## Exemplo resolvido
Copiar $4$ GB:
- USB 2.0 ($480$ Mb/s $=60$ MB/s teóricos): $4\,000/60 \approx 67$ s (na prática mais, pelo overhead).
- USB 3.2 Gen 1 ($5$ Gb/s com 8b/10b $\to 4$ Gb/s $=500$ MB/s): $4\,000/500 = 8$ s (teórico).

Mesmo um USB 3.0 pode ficar limitado pelo **dispositivo** (flash lenta): o gargalo é o mais lento da cadeia.

**Polling no USB:** um mouse "USB Low/Full Speed" é consultado pelo host a cada 1–8 ms (interrupt transfer) — o dispositivo não interrompe a CPU diretamente; o **controlador de host** faz o polling e a CPU recebe a interrupção.

## Erros comuns
> [!warning] Cuidado
> - Confundir **USB-C** (conector) com **USB4/3.2** (protocolo).
> - Esquecer a diferença entre **Mb/s** e **MB/s**.
> - Achar que "USB 3.0" e "USB 3.2 Gen 1" são coisas distintas (são a mesma velocidade, 5 Gb/s).

## Dicas de prova
> [!question] Como cai
> Descrever a enumeração e os tipos de transferência; calcular tempo de cópia.

## Resumo
USB: árvore com host mestre; USB 2.0 (480 Mb/s) → 3.2 (5–20 Gb/s) → USB4 (40 Gb/s); USB-C é só o conector; enumeração e classes simplificam o uso.

↩ [[MOC 13 - Entrada e Saída]] · Próximo: [[Controladores de dispositivo e drivers]]
