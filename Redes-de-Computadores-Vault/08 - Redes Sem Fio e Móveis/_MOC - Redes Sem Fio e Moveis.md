---
titulo: "MOC - Redes Sem Fio e Móveis"
aliases:
  - "Redes Sem Fio e Móveis"
tags:
  - "redesdecomputadores"
  - "wireless"
tipo: "moc"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[Padroes IEEE 802.11]]"
  - "[[Bandas e canais Wi-Fi]]"
  - "[[SSID BSS e ESS]]"
  - "[[CSMA-CA]]"
  - "[[Home]]"
---

# MOC - Redes Sem Fio e Móveis

## Resumo
Mapa das redes sem fio e móveis: Wi-Fi (padrões, canais, acesso ao meio, segurança e projeto), Bluetooth, redes celulares e as tecnologias para IoT.

## Conceitos-chave
Canal, BSS/ESS, SSID, CSMA/CA, WPA3, dBm, célula e MQTT.

## Como funciona
Ordem de estudo:

1. [[Padroes IEEE 802.11]]: Evolução 802.11 a/b/g/n/ac/ax/be
2. [[Bandas e canais Wi-Fi]]: 2,4, 5 e 6 GHz, canais, dBm e path loss
3. [[SSID BSS e ESS]]: BSS, ESS, beacons e associação
4. [[CSMA-CA]]: Acesso ao meio, backoff e nó oculto
5. [[Seguranca Wi-Fi]]: WEP, WPA, WPA2, WPA3 e 802.1X
6. [[Roaming e planejamento de cobertura]]: Roaming 802.11k/v/r e site survey
7. [[Bluetooth]]: Classic, BLE, piconets e pareamento
8. [[Redes celulares 4G e 5G]]: Arquitetura celular, 4G LTE e 5G NR
9. [[IoT LoRa Zigbee e MQTT]]: LoRaWAN, Zigbee e MQTT

```mermaid
flowchart LR
  A[802.11] --> B[Canais] --> C[BSS e ESS] --> D[CSMA/CA] --> E[Segurança] --> F[Roaming] --> G[Bluetooth] --> H[4G e 5G] --> I[IoT]
```

## Exemplo prático
> [!example] Meta
> Projetar a cobertura Wi-Fi de um andar de escritório com 3 SSIDs, escolher canais, calcular o número de APs por capacidade e definir a segurança de cada rede.

## Boas práticas
- Pratique cálculos de dBm e FSPL e use um analisador de Wi-Fi no seu ambiente.
- Marque a semana 6 no [[Roteiro de estudos]].

## Erros comuns
> [!warning] Atenção
> Esquecer que o meio sem fio é compartilhado e half-duplex leva a expectativas irreais de desempenho.

## Referências para aprofundar
- Kurose & Ross, cap. 7. IEEE 802.11-2020. CWNA Study Guide.

## Veja também
[[Home]] · [[_MOC - Camada de Aplicacao e Servicos]] · [[_MOC - Seguranca de Redes]]

