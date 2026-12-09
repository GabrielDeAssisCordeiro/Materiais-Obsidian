---
titulo: "IoT: LoRa, Zigbee e MQTT"
aliases:
  - "IoT"
  - "LoRa"
  - "LoRaWAN"
  - "Zigbee"
  - "MQTT"
  - "Internet das Coisas"
tags:
  - "redesdecomputadores"
  - "wireless"
tipo: "protocolo"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[Bluetooth]]"
  - "[[Redes celulares 4G e 5G]]"
  - "[[TCP cabecalho]]"
  - "[[_MOC - Redes Sem Fio e Moveis]]"
---

# IoT: LoRa, Zigbee e MQTT

## Resumo
A **Internet das Coisas (IoT)** conecta sensores e atuadores de baixo custo e baixo consumo. Como Wi-Fi e celular consomem muita energia, surgiram tecnologias específicas: **LoRa/LoRaWAN** (longo alcance), **Zigbee** (malha de curto alcance), além de BLE e NB-IoT. Na camada de aplicação, o **MQTT** é o protocolo de mensagens mais usado.

## Conceitos-chave
- **LoRa:** camada física de espalhamento espectral (*chirp spread spectrum*) em bandas sub-GHz (no Brasil, 915 MHz). Alcance de **km** (2 a 15 km), taxas de 0,3 a 50 kbps e bateria de anos.
- **LoRaWAN:** camada MAC e rede sobre o LoRa, em topologia **estrela de estrelas**: dispositivos → **gateways** → **servidor de rede**. Classes A (menor consumo), B e C. Criptografia AES-128.
- **Zigbee:** baseado no **IEEE 802.15.4** (2,4 GHz, 250 kbps), **malha** (*mesh*) com roteamento, alcance de 10 a 100 m. Usa AES-128. Evoluções: **Thread** e **Matter**.
- **NB-IoT e LTE-M:** IoT sobre redes celulares licenciadas.
- **MQTT:** protocolo **publish/subscribe**, leve, sobre TCP (porta **1883**; **8883** com TLS). Um **broker** recebe e distribui as mensagens por **tópicos**.
- **Tópicos:** hierárquicos (`casa/sala/temperatura`), com curingas `+` (um nível) e `#` (vários níveis).
- **QoS do MQTT:** 0 (no máximo uma vez), 1 (pelo menos uma vez) e 2 (exatamente uma vez).
- **Retained** (última mensagem guardada) e **LWT** (*Last Will*, mensagem publicada se o cliente cair).

## Como funciona
```mermaid
graph LR
  S1[Sensor LoRa] -.rádio.-> GW[Gateway LoRaWAN]
  S2[Sensor LoRa] -.rádio.-> GW
  GW --> NS[Servidor de rede]
  NS --> APP[Aplicação]
  subgraph MQTT
    P[Publicador: sensor] -->|publica casa/sala/temp| B[Broker]
    B -->|entrega| SUB[Assinante: painel]
  end
```

| Tecnologia | Alcance | Taxa | Consumo | Topologia | Uso típico |
|---|---|---|---|---|---|
| LoRaWAN | 2 a 15 km | 0,3 a 50 kbps | Muito baixo | Estrela de estrelas | Agricultura, medição, cidades |
| Zigbee | 10 a 100 m | 250 kbps | Baixo | Malha | Automação residencial |
| BLE | 10 a 100 m | até 2 Mbps | Muito baixo | Estrela/Malha | Wearables, beacons |
| NB-IoT | Celular | ≈ 60 kbps | Baixo | Estrela (operadora) | Medidores, rastreamento |
| Wi-Fi | 30 a 100 m | Mbps a Gbps | Alto | Estrela | Câmeras, dispositivos com energia |

O MQTT é eficiente: o cabeçalho fixo mínimo tem **2 bytes**, apropriado para links lentos e dispositivos com pouca memória.

## Exemplo prático
```bash
# Mosquitto (broker local)
mosquitto -v
mosquitto_sub -h localhost -t "casa/+/temperatura" -v      # assina com curinga
mosquitto_pub -h localhost -t "casa/sala/temperatura" -m "23.5" -q 1 -r
```
```python
import paho.mqtt.client as mqtt
c = mqtt.Client()
c.connect("localhost", 1883)
c.publish("casa/sala/temperatura", "23.5", qos=1, retain=True)
```
> [!example] Cálculo de duração de bateria
> Sensor com bateria de 2.400 mAh, consumo médio de 0,05 mA (dormindo quase todo o tempo, com transmissões curtas): 2.400 / 0,05 = 48.000 h ≈ **5,5 anos** (valor ideal, sem autodescarga nem picos de transmissão). Na prática, considere 30% a 50% menos.

## Boas práticas
- Use **TLS** e autenticação no MQTT (usuário/senha ou certificados) e ACLs por tópico.
- Segmente os dispositivos IoT em VLAN própria, com acesso de saída mínimo.
- Mantenha firmware atualizável (OTA) e troque credenciais padrão.
- Escolha a tecnologia pelo requisito de **alcance, taxa e energia**.

## Erros comuns
> [!warning] Cuidado
> - Broker MQTT aberto à Internet sem autenticação (vazamento e controle de dispositivos).
> - Usar Wi-Fi para sensor alimentado a bateria que precisa durar anos.
> - Ignorar limites de **duty cycle** e potência regulatórios nos enlaces LoRa.
> - Chaves AES idênticas em toda a frota de dispositivos.

## Referências para aprofundar
- OASIS, *MQTT v5.0*; LoRa Alliance, *LoRaWAN Specification*; IEEE 802.15.4; Connectivity Standards Alliance (Zigbee/Matter).
- Eclipse Mosquitto (documentação).

## Veja também
[[Bluetooth]] · [[Redes celulares 4G e 5G]] · [[TCP cabecalho]] · [[Seguranca Wi-Fi]] · [[_MOC - Redes Sem Fio e Moveis]]

