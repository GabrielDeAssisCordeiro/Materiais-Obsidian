---
titulo: "SSID, BSS e ESS"
aliases:
  - "SSID"
  - "BSS"
  - "ESS"
  - "BSSID"
  - "Ponto de acesso"
  - "Controlador de WLAN"
tags:
  - "redesdecomputadores"
  - "wireless"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[Padroes IEEE 802.11]]"
  - "[[Roaming e planejamento de cobertura]]"
  - "[[Seguranca Wi-Fi]]"
  - "[[_MOC - Redes Sem Fio e Moveis]]"
---

# SSID, BSS e ESS

## Resumo
A arquitetura básica de uma WLAN gira em torno do **ponto de acesso** (AP), que conecta estações sem fio à rede cabeada (o *distribution system*). Um AP e seus clientes formam um **BSS**; vários BSSs interligados com o mesmo nome formam um **ESS**, o que permite cobrir prédios inteiros e fazer **roaming**.

## Conceitos-chave
- **Estação (STA):** qualquer dispositivo Wi-Fi.
- **BSS (Basic Service Set):** um AP e as estações associadas a ele. Identificado pelo **BSSID** (o MAC do rádio do AP).
- **SSID:** nome (até 32 bytes) da rede, mostrado ao usuário. Um mesmo AP pode transmitir vários SSIDs, cada um com um BSSID próprio.
- **ESS (Extended Service Set):** conjunto de BSSs com o mesmo SSID, interligados por uma rede cabeada (DS). Para o usuário, é uma única rede.
- **IBSS (ad hoc):** estações conversam diretamente, sem AP.
- **Beacon:** quadro de gerenciamento enviado periodicamente (a cada ~102,4 ms) com SSID, capacidades e segurança.
- **Modelos de gestão:** AP autônomo; **AP leve + controlador (WLC)** com túnel **CAPWAP** (UDP 5246/5247); gestão por nuvem; **mesh** (APs que se interligam por rádio).

## Como funciona
O cliente encontra redes por **varredura passiva** (escuta beacons) ou **ativa** (envia *probe requests*), e então percorre três etapas: **autenticação** (open system), **associação** e, se houver segurança, o **handshake de 4 vias** (ver [[Seguranca Wi-Fi]]).

```mermaid
sequenceDiagram
    participant S as Estação
    participant A as Ponto de acesso
    S->>A: Probe Request (SSID?)
    A-->>S: Probe Response
    S->>A: Authentication (open system)
    A-->>S: Authentication OK
    S->>A: Association Request
    A-->>S: Association Response (AID)
    Note over S,A: Handshake de 4 vias (WPA2/WPA3), depois dados
```

```mermaid
graph TD
  SW[Switch / DS] --- AP1["AP1 BSS 1 (SSID Corp)"]
  SW --- AP2["AP2 BSS 2 (SSID Corp)"]
  SW --- WLC[Controlador WLAN]
  S1[Notebook] -.associado.- AP1
  S1 -. roaming .-> AP2
```

| Tipo de quadro 802.11 | Exemplos | Função |
|---|---|---|
| Gerenciamento | Beacon, Probe, Auth, Association | Descobrir e entrar na rede |
| Controle | RTS, CTS, ACK | Coordenar o acesso e confirmar |
| Dados | Data, QoS Data | Transportar os pacotes |

O quadro 802.11 tem até **quatro campos de endereço MAC** (origem, destino, receptor, transmissor), pois o AP intermedia a comunicação; ao encaminhar para a LAN, ele converte o quadro 802.11 em quadro Ethernet (ver [[Quadro Ethernet]]).

## Exemplo prático
> [!example] Várias redes no mesmo AP
> Um AP transmite três SSIDs: `Corp` (VLAN 10, WPA3-Enterprise), `Convidados` (VLAN 50, isolamento de clientes) e `IoT` (VLAN 60, WPA2-PSK). Cada SSID tem um BSSID diferente e é mapeado a uma VLAN pelo trunk do AP. Evite exceder **4 a 5 SSIDs por AP**: cada beacon consome tempo de ar.

```bash
iw dev wlan0 link              # BSSID e SSID atuais
nmcli -f BSSID,SSID,SIGNAL dev wifi
```

## Boas práticas
- Limite o número de SSIDs e separe usuários, convidados e IoT em VLANs distintas.
- Padronize o SSID e a segurança nos APs do mesmo ESS para permitir roaming.
- Use WLC ou gestão em nuvem para configuração e monitoramento centralizados.
- Nomeie os APs por localização e mantenha um mapa de cobertura.

## Erros comuns
> [!warning] Cuidado
> - "Esconder" o SSID como medida de segurança: ele continua visível em *probe requests* e não protege a rede.
> - SSIDs iguais com segurança diferente entre APs: o cliente falha no roaming.
> - Confundir SSID (nome) com BSSID (MAC do rádio).

## Referências para aprofundar
- IEEE 802.11-2020 (arquitetura), RFC 5415 (CAPWAP).
- Cisco: *Wireless LAN Controller Configuration Guide*.

## Veja também
[[Padroes IEEE 802.11]] · [[Roaming e planejamento de cobertura]] · [[Seguranca Wi-Fi]] · [[Quadro Ethernet]] · [[_MOC - Redes Sem Fio e Moveis]]

