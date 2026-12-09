---
titulo: "Bluetooth"
aliases:
  - "Bluetooth"
  - "BLE"
  - "Bluetooth Low Energy"
  - "Piconet"
  - "IEEE 802.15.1"
tags:
  - "redesdecomputadores"
  - "wireless"
tipo: "protocolo"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[Bandas e canais Wi-Fi]]"
  - "[[IoT LoRa Zigbee e MQTT]]"
  - "[[Seguranca Wi-Fi]]"
  - "[[_MOC - Redes Sem Fio e Moveis]]"
---

# Bluetooth

## Resumo
O **Bluetooth** é uma tecnologia de rede pessoal (**PAN**) de curto alcance e baixo consumo, operando na banda de **2,4 GHz**. Há duas variantes: **Bluetooth Classic (BR/EDR)**, para fluxo contínuo (áudio, periféricos), e **Bluetooth Low Energy (BLE)**, para dispositivos de baixo consumo (sensores, relógios, *beacons*). Os dois não são compatíveis diretamente, mas os chips modernos suportam ambos (modo dual).

## Conceitos-chave
- **Salto de frequência (FHSS):** muda de canal ~1.600 vezes por segundo (Classic, 79 canais de 1 MHz), evitando interferência. O **AFH** evita os canais ocupados por Wi-Fi.
- **BLE:** 40 canais de 2 MHz; 3 são de **anúncio** (37, 38 e 39). Dispositivos *advertise* e *scan*; depois conectam.
- **Piconet:** 1 mestre e até 7 escravos ativos (Classic). Várias piconets formam uma **scatternet**.
- **Perfis:** A2DP (áudio estéreo), HFP (mãos livres), HID (teclado e mouse), SPP (serial).
- **GATT (BLE):** modelo de serviços e características para trocar dados.
- **Classes de potência:** Classe 1 (~100 m), 2 (~10 m) e 3 (~1 m).
- **Versões:** 4.0 introduziu o BLE; **5.0** (2016) trouxe 2 Mbps e longo alcance (Coded PHY); versões 5.x acrescentam *direction finding* e *LE Audio*.
- **Mesh Bluetooth:** rede de muitos nós para iluminação e automação.

## Como funciona
```mermaid
graph TD
  M[Mestre: celular] --- S1[Fone]
  M --- S2[Relógio]
  M --- S3[Teclado]
  S2 -.BLE.- SENS[Sensor de batimentos]
```

| Característica | Classic (BR/EDR) | BLE |
|---|---|---|
| Taxa de dados | Até 3 Mbps | 125 kbps a 2 Mbps |
| Consumo | Médio | Muito baixo (meses/anos com bateria de moeda) |
| Uso típico | Áudio, periféricos | Sensores, beacons, saúde |
| Conexão | Contínua | Intermitente e curta |

O **pareamento** troca chaves para criptografar a ligação. Métodos de **Secure Simple Pairing** (comparação numérica, *passkey*, *just works*) oferecem diferentes níveis de proteção: *just works* **não** protege contra interceptação ativa.

## Exemplo prático
```bash
bluetoothctl                  # Linux
[bluetooth]# power on
[bluetooth]# scan on
[bluetooth]# pair AA:BB:CC:DD:EE:FF
[bluetooth]# connect AA:BB:CC:DD:EE:FF
hcitool lescan                # (legado) varredura BLE
```
> [!example] Coexistência com Wi-Fi
> Ao tocar música por Bluetooth enquanto o Wi-Fi 2,4 GHz está saturado, o áudio pode picotar. O **AFH** mapeia e evita os canais ocupados; mudar o Wi-Fi para 5 GHz libera o espectro.

## Boas práticas
- Mantenha o dispositivo **não detectável** quando não estiver pareando.
- Atualize o firmware e o sistema; remova pareamentos antigos.
- Em ambientes corporativos, defina políticas (MDM) para Bluetooth de dispositivos críticos.
- Use BLE com criptografia de camada de aplicação para dados sensíveis (ex.: saúde).

## Erros comuns
> [!warning] Cuidado
> - Aceitar pareamento não solicitado ou usar PIN padrão (0000).
> - Esperar alcance de 100 m de um dispositivo Classe 2.
> - Considerar o *just works* seguro.
> - Confundir Bluetooth Classic com BLE ao projetar produtos.

## Referências para aprofundar
- Bluetooth SIG, *Core Specification*; IEEE 802.15.1 (versões iniciais).
- Townsend et al., *Getting Started with Bluetooth Low Energy*.

## Veja também
[[Bandas e canais Wi-Fi]] · [[IoT LoRa Zigbee e MQTT]] · [[Seguranca Wi-Fi]] · [[_MOC - Redes Sem Fio e Moveis]]

