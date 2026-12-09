---
titulo: "Switches e tabela MAC"
aliases:
  - "Switch"
  - "Tabela MAC"
  - "CAM table"
  - "Bridge"
tags:
  - "redesdecomputadores"
  - "switching"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-19"
relacionados:
  - "[[Enderecamento MAC]]"
  - "[[VLANs e 802.1Q]]"
  - "[[STP e RSTP]]"
  - "[[_MOC - Camada Fisica e Enlace]]"
---

# Switches e tabela MAC

## Resumo
O **switch** é o dispositivo central de uma LAN. Ele opera na camada 2: recebe quadros, **aprende** de qual porta vem cada endereço MAC e encaminha cada quadro apenas para a porta do destino, evitando o desperdício dos hubs. A estrutura que guarda essa associação é a **tabela MAC** (ou *CAM table*).

## Conceitos-chave
- **Aprendizado (learning):** o switch registra o MAC de **origem** do quadro e a porta de entrada.
- **Encaminhamento (forwarding):** se o MAC de destino está na tabela, envia só pela porta associada.
- **Inundação (flooding):** se o destino é desconhecido, broadcast ou multicast, envia por todas as portas (exceto a de entrada) **dentro da mesma VLAN**.
- **Filtragem (filtering):** descarta quadros cujo destino está na mesma porta de origem.
- **Envelhecimento (aging):** entradas expiram (padrão Cisco: 300 s) se não forem renovadas.
- **Modos de comutação:** *store-and-forward* (recebe o quadro todo e verifica o FCS), *cut-through* (começa a enviar após ler o destino, menor latência), *fragment-free*.
- **Domínios:** cada porta é um **domínio de colisão**; todas as portas da mesma VLAN formam **um domínio de broadcast**.

## Como funciona
```mermaid
sequenceDiagram
    participant A as PC A (MAC A, porta 1)
    participant SW as Switch
    participant B as PC B (MAC B, porta 2)
    participant C as PC C (porta 3)
    A->>SW: Quadro A→B
    Note over SW: Aprende: MAC A na porta 1. Destino B desconhecido
    SW->>B: Flood
    SW->>C: Flood
    B->>SW: Quadro B→A
    Note over SW: Aprende: MAC B na porta 2. Destino A conhecido
    SW->>A: Encaminha só pela porta 1
```

| Dispositivo | Camada | Decide por | Domínios de colisão | Domínios de broadcast |
|---|---|---|---|---|
| Hub | 1 | Nada (repete) | 1 | 1 |
| Switch | 2 | MAC | Um por porta | 1 por VLAN |
| Router | 3 | IP | Um por interface | Um por interface |

## Exemplo prático
```cisco
Switch# show mac address-table dynamic
          Mac Address Table
-------------------------------------------
Vlan    Mac Address       Type        Ports
----    -----------       --------    -----
  10    0050.7966.6801    DYNAMIC     Gi0/1
  10    0050.7966.6802    DYNAMIC     Gi0/2
  20    0050.7966.6803    DYNAMIC     Gi0/3
Total Mac Addresses for this criterion: 3
```
Cada MAC aparece associado à **VLAN** e à porta de aprendizado. Para limpar a tabela: `clear mac address-table dynamic`.

## Boas práticas
- Segmente a rede em VLANs para reduzir broadcast.
- Prefira switches gerenciáveis, com STP, port security e monitoramento SNMP.
- Dimensione a tabela MAC (o limite de endereços do equipamento) para o número de dispositivos esperado.

## Erros comuns
> [!warning] Cuidado
> - Quando a tabela MAC enche (*MAC flooding*), o switch pode passar a inundar tudo, comportando-se como hub; mitigue com **port security**.
> - Esquecer que um switch comum **não** roteia: hosts em VLANs diferentes só se comunicam por um router ou switch L3.
> - Conectar dois switches sem STP em anel gera loop de camada 2.

## Referências para aprofundar
- IEEE 802.1D (bridging) e 802.1Q.
- Odom, *CCNA 200-301 Official Cert Guide*, capítulos de switching.

## Veja também
[[Enderecamento MAC]] · [[VLANs e 802.1Q]] · [[STP e RSTP]] · [[CSMA-CD]] · [[_MOC - Camada Fisica e Enlace]]

