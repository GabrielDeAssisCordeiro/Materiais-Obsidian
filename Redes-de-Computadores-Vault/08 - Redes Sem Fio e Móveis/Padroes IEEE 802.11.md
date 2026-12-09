---
titulo: "Padrões IEEE 802.11 (Wi-Fi)"
aliases:
  - "Wi-Fi"
  - "IEEE 802.11"
  - "802.11a/b/g/n/ac/ax"
  - "Wi-Fi 6"
  - "Wi-Fi 7"
tags:
  - "redesdecomputadores"
  - "wireless"
tipo: "protocolo"
nivel: "iniciante"
criado: "2026-11-19"
relacionados:
  - "[[Bandas e canais Wi-Fi]]"
  - "[[SSID BSS e ESS]]"
  - "[[CSMA-CA]]"
  - "[[_MOC - Redes Sem Fio e Moveis]]"
---

# Padrões IEEE 802.11 (Wi-Fi)

## Resumo
O **IEEE 802.11** é a família de padrões das redes locais sem fio (WLAN), comercializada pela Wi-Fi Alliance como **Wi-Fi**. Cada emenda (a, b, g, n, ac, ax, be) aumentou velocidade e eficiência, com técnicas como **OFDM**, **MIMO**, **canais mais largos** e modulações mais densas. Os padrões cobrem a camada **física** e a subcamada **MAC**; acima delas, o Wi-Fi usa os mesmos protocolos IP de uma rede cabeada.

## Conceitos-chave
- **Nomenclatura comercial:** Wi-Fi 4 (802.11n), Wi-Fi 5 (ac), **Wi-Fi 6** (ax), Wi-Fi 6E (ax com 6 GHz) e **Wi-Fi 7** (be).
- **OFDM:** divide o canal em várias subportadoras, resistindo a multipercurso. **OFDMA** (Wi-Fi 6) divide o canal entre vários clientes ao mesmo tempo.
- **MIMO / MU-MIMO:** múltiplas antenas e fluxos espaciais; no MU-MIMO, o AP atende vários clientes simultaneamente.
- **QAM:** modulação por amplitude e fase (64, 256, 1024 e 4096-QAM).
- **Largura de canal:** 20, 40, 80, 160 e 320 MHz.
- **Taxa PHY vs. throughput real:** a taxa anunciada é teórica; o throughput útil costuma ser de 50% a 60% dela, por causa do overhead e do meio compartilhado (half-duplex).

## Como funciona
| Padrão | Nome | Ano | Banda | Taxa máxima teórica | Técnicas |
|---|---|---|---|---|---|
| 802.11 | — | 1997 | 2,4 GHz | 2 Mbps | DSSS/FHSS |
| 802.11b | — | 1999 | 2,4 GHz | 11 Mbps | DSSS |
| 802.11a | — | 1999 | 5 GHz | 54 Mbps | OFDM |
| 802.11g | — | 2003 | 2,4 GHz | 54 Mbps | OFDM |
| 802.11n | Wi-Fi 4 | 2009 | 2,4 e 5 GHz | 600 Mbps | MIMO, 40 MHz |
| 802.11ac | Wi-Fi 5 | 2013 | 5 GHz | ~6,9 Gbps | MU-MIMO, 160 MHz, 256-QAM |
| 802.11ax | Wi-Fi 6/6E | 2019 | 2,4, 5 e 6 GHz | 9,6 Gbps | OFDMA, 1024-QAM, BSS Coloring, TWT |
| 802.11be | Wi-Fi 7 | 2024 | 2,4, 5 e 6 GHz | ~46 Gbps | 320 MHz, 4096-QAM, MLO |

```mermaid
timeline
    title Evolução do Wi-Fi
    1997 : 802.11 original
    1999 : 802.11b e 802.11a
    2003 : 802.11g
    2009 : 802.11n (Wi-Fi 4)
    2013 : 802.11ac (Wi-Fi 5)
    2019 : 802.11ax (Wi-Fi 6)
    2024 : 802.11be (Wi-Fi 7)
```
Os dispositivos são **retrocompatíveis**, mas a presença de um cliente antigo (por exemplo, 802.11b) pode obrigar o AP a usar mecanismos de proteção que reduzem a capacidade para todos.

## Exemplo prático
> [!example] Taxa teórica do Wi-Fi 5
> 802.11ac, 8 fluxos espaciais, canal de 160 MHz, 256-QAM: cerca de 866,7 Mbps por fluxo × 8 = **6.933 Mbps** (~6,9 Gbps). Um smartphone com 2 fluxos em 80 MHz atinge 433 Mbps × 2 = **866 Mbps** de PHY, e o throughput real de TCP tende a ficar perto de **450 a 550 Mbps**.
>
> No Linux: `iw dev wlan0 link` mostra o *bitrate*; `iwconfig` e `nmcli dev wifi` listam redes e sinal. No Windows: `netsh wlan show interfaces`.

## Boas práticas
- Prefira Wi-Fi 6 ou superior em implantações novas; mantenha pontos de acesso com firmware atual.
- Use canais de 20/40 MHz em 2,4 GHz e 80 MHz (ou menos, em ambientes densos) em 5 GHz.
- Desative taxas legadas (1, 2, 5,5 e 11 Mbps) para melhorar o desempenho agregado.

## Erros comuns
> [!warning] Cuidado
> - Comparar "AX3000" ou "AC1200" (soma de bandas) com a velocidade real de um cliente.
> - Esperar velocidade de cabo: o Wi-Fi é meio compartilhado e half-duplex.
> - Usar canais largos demais em ambiente denso, aumentando a interferência.

## Referências para aprofundar
- IEEE 802.11-2020 e emendas (ax, be); Wi-Fi Alliance.
- Gast, *802.11 Wireless Networks: The Definitive Guide*.

## Veja também
[[Bandas e canais Wi-Fi]] · [[SSID BSS e ESS]] · [[CSMA-CA]] · [[Seguranca Wi-Fi]] · [[_MOC - Redes Sem Fio e Moveis]]

