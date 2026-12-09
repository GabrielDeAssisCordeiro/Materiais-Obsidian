---
titulo: "Redes celulares: conceitos de 4G e 5G"
aliases:
  - "4G"
  - "5G"
  - "LTE"
  - "5G NR"
  - "EPC"
  - "5GC"
  - "Handover"
tags:
  - "redesdecomputadores"
  - "wireless"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[Padroes IEEE 802.11]]"
  - "[[IoT LoRa Zigbee e MQTT]]"
  - "[[NAT e PAT e enderecos privados]]"
  - "[[_MOC - Redes Sem Fio e Moveis]]"
---

# Redes celulares: conceitos de 4G e 5G

## Resumo
As **redes celulares** dividem uma região em **células**, cada uma atendida por uma estação-base, o que permite reutilizar frequências e cobrir grandes áreas com milhões de usuários móveis. A evolução das gerações foi: **2G** (voz digital, GSM), **3G** (dados, UMTS), **4G LTE** (all-IP, OFDMA) e **5G NR** (maior velocidade, baixa latência e conexão massiva de dispositivos).

## Conceitos-chave
- **UE (User Equipment):** o terminal do usuário (com SIM/eSIM).
- **Estação-base:** **eNodeB** (4G) e **gNodeB** (5G). Conectada ao núcleo por *backhaul* (fibra ou micro-ondas).
- **Núcleo 4G (EPC):** MME (mobilidade), SGW/PGW (encaminhamento e acesso à Internet), HSS (assinantes).
- **Núcleo 5G (5GC):** arquitetura baseada em serviços: AMF (acesso e mobilidade), SMF (sessões), **UPF** (plano de usuário) e outras funções virtualizadas.
- **Handover:** transferência da conexão de uma célula para outra sem interrupção.
- **Reuso de frequências e células:** macro, micro, pico e femto.
- **Network slicing (5G):** fatias lógicas da rede para diferentes serviços.
- **Modos 5G:** **NSA** (usa o núcleo 4G) e **SA** (núcleo 5G próprio).
- **Faixas de espectro:** baixa (< 1 GHz, cobertura), média (≈ 3,5 GHz, equilíbrio; no Brasil, a faixa de 3,5 GHz foi leiloada em 2021) e **mmWave** (> 24 GHz, altíssima capacidade e curto alcance).

## Como funciona
```mermaid
graph LR
  UE[Celular] -- rádio --> G[gNodeB / eNodeB]
  G -- backhaul --> A[AMF / MME]
  G --> U[UPF / SGW-PGW]
  U --> I((Internet))
  U --> O((Operadora: voz, IMS))
```

| Aspecto | 4G LTE | 5G NR |
|---|---|---|
| Acesso | OFDMA (down), SC-FDMA (up) | OFDM com numerologia flexível |
| Pico (especificação) | ~1 Gbps (LTE-A) | até 20 Gbps (down) |
| Latência típica | 30 a 50 ms | 5 a 15 ms (URLLC: ~1 ms alvo) |
| Densidade de dispositivos | ~ 10⁵/km² | até 10⁶/km² |
| Núcleo | EPC | 5GC (nativo de nuvem) |

Casos de uso do 5G: **eMBB** (banda larga móvel), **URLLC** (ultra-confiável e baixa latência: cirurgia remota, indústria) e **mMTC** (IoT massivo). Para o IP, o celular recebe um endereço de operadora (frequentemente **CGNAT** ou IPv6); veja [[NAT e PAT e enderecos privados]].

## Exemplo prático
> [!example] Capacidade teórica (Shannon)
> Canal de 20 MHz com SNR de 20 dB (razão 100): C = 20 × 10⁶ × log₂(1 + 100) = 20 × 10⁶ × 6,66 ≈ **133 Mbps** por antena/fluxo. Com MIMO 4×4 (4 fluxos), o teto sobe para ≈ 530 Mbps; canais de 100 MHz em 3,5 GHz multiplicam isso por 5. Por isso o 5G combina **mais espectro**, **mais antenas** e **células menores**.

```text
# No Android (shell): informações de rádio
dumpsys telephony.registry | grep -i "mServiceState"
# No Linux com modem: mmcli -m 0
```

## Boas práticas
- Em redes corporativas, use eSIM/APN privado e VPN para trafegar dados sensíveis.
- Planeje redundância: Wi-Fi + celular como *failover* de WAN.
- Considere o **CGNAT** ao hospedar serviços (sem IP público dedicado, o acesso externo exige túnel ou IP fixo).

## Erros comuns
> [!warning] Cuidado
> - Confundir velocidade de pico teórica com o que o usuário recebe (depende da carga da célula).
> - Achar que 5G sempre é mmWave: a maioria usa faixas baixas e médias.
> - Esquecer que dados móveis atravessam a infraestrutura da operadora (inspeção, CGNAT, latência).

## Referências para aprofundar
- 3GPP (TS 23.501, arquitetura do 5G), ITU IMT-2020.
- Kurose & Ross, cap. 7 (redes sem fio e móveis).

## Veja também
[[Padroes IEEE 802.11]] · [[IoT LoRa Zigbee e MQTT]] · [[NAT e PAT e enderecos privados]] · [[_MOC - Redes Sem Fio e Moveis]]

