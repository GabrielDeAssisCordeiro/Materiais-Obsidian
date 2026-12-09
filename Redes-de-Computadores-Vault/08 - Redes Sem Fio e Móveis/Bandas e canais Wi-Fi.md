---
titulo: "Bandas e canais Wi-Fi"
aliases:
  - "Canais Wi-Fi"
  - "2,4 GHz"
  - "5 GHz"
  - "6 GHz"
  - "DFS"
  - "Path loss"
tags:
  - "redesdecomputadores"
  - "wireless"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[Padroes IEEE 802.11]]"
  - "[[Roaming e planejamento de cobertura]]"
  - "[[Meios de transmissao]]"
  - "[[_MOC - Redes Sem Fio e Moveis]]"
---

# Bandas e canais Wi-Fi

## Resumo
O Wi-Fi opera em faixas de espectro **não licenciado**: 2,4 GHz, 5 GHz e, mais recentemente, 6 GHz. Cada faixa é dividida em **canais**; escolher bem os canais evita **interferência co-canal** e **de canal adjacente**, os principais motivos de lentidão em Wi-Fi.

## Conceitos-chave
- **2,4 GHz:** maior alcance e penetração, poucos canais, muita interferência (Bluetooth, micro-ondas, vizinhos). No Brasil, canais 1 a 13; canais **sem sobreposição** de 20 MHz: **1, 6 e 11**.
- **5 GHz:** muitos canais (20/40/80/160 MHz), menor alcance, menos interferência. Parte dos canais (≈ 52 a 144) exige **DFS** (Dynamic Frequency Selection): o AP deve sair do canal ao detectar radar.
- **6 GHz (Wi-Fi 6E/7):** canais amplos e limpos, apenas para dispositivos recentes; no Brasil, parte da faixa (5.925 a 6.425 MHz) foi liberada pela Anatel em 2022 (confirme a regulamentação vigente).
- **Interferência co-canal:** APs no mesmo canal **compartilham** o tempo de ar (airtime), sem necessariamente colidir.
- **Interferência de canal adjacente:** canais parcialmente sobrepostos corrompem quadros; é pior que a co-canal.
- **Atenuação e path loss:** frequências mais altas perdem mais energia no espaço livre e em obstáculos.
- **RSSI e SNR:** nível de sinal (dBm) e relação sinal-ruído (dB).

## Como funciona
Os canais de 2,4 GHz distam 5 MHz entre si, mas cada transmissão ocupa 20 MHz; por isso só 1, 6 e 11 não se sobrepõem.

```mermaid
graph LR
  C1["Canal 1 (2412 MHz)"] --- C6["Canal 6 (2437 MHz)"] --- C11["Canal 11 (2462 MHz)"]
```

| Faixa | Canais 20 MHz utilizáveis | Alcance relativo | Interferência | Observação |
|---|---|---|---|---|
| 2,4 GHz | 3 sem sobreposição (1, 6, 11) | Maior | Alta | Ideal para IoT e longo alcance |
| 5 GHz | ~ 20+ | Médio | Média a baixa | DFS em parte dos canais |
| 6 GHz | 59 canais de 20 MHz (faixa total EUA) | Menor | Baixa | Exige Wi-Fi 6E ou superior |

Os níveis de sinal são medidos em **dBm** (decibéis em relação a 1 mW): 0 dBm = 1 mW; 20 dBm = 100 mW; cada **+3 dB dobra** a potência e cada **+10 dB** multiplica por 10. Referências de qualidade: **−67 dBm** (voz e vídeo), **−70 dBm** (dados confiáveis), **−80 dBm** (limite utilizável).

Perda no espaço livre: `FSPL(dB) = 20·log₁₀(d em km) + 20·log₁₀(f em MHz) + 32,44`.

## Exemplo prático
> [!example] Por que 5 GHz alcança menos
> Distância de 100 m (0,1 km).
> - 2,4 GHz: FSPL = 20·log₁₀(0,1) + 20·log₁₀(2.400) + 32,44 = −20 + 67,6 + 32,44 ≈ **80,0 dB**.
> - 5 GHz: FSPL = −20 + 73,98 + 32,44 ≈ **86,4 dB**.
> A diferença é de ≈ **6,4 dB** (cerca de 4 vezes menos potência recebida).
>
> **Orçamento de enlace:** AP com 20 dBm (100 mW), ganho de antenas somando 0 dB e FSPL de 80 dB: sinal recebido = 20 − 80 = **−60 dBm** em espaço livre; paredes de concreto (≈ 10 a 15 dB cada) o levariam a −75 dBm ou menos.

```bash
sudo iw dev wlan0 scan | grep -E "SSID|freq|signal"
nmcli -f SSID,CHAN,SIGNAL dev wifi
```

## Boas práticas
- Em 2,4 GHz, use apenas **1, 6 e 11**; em 5 GHz, planeje reuso de canais com APs vizinhos em canais diferentes.
- Prefira 20 MHz em 2,4 GHz e 20/40 MHz em ambientes densos de 5 GHz.
- Faça *site survey* e use analisadores de espectro (Wi-Fi Analyzer, Ekahau, NetSpot).
- Direcione dispositivos compatíveis para 5/6 GHz (*band steering*).

## Erros comuns
> [!warning] Cuidado
> - Usar canal 3 ou 8 "por estar livre": ele se sobrepõe a dois canais.
> - Ligar APs adjacentes com potência máxima: aumenta a interferência co-canal.
> - Ignorar fontes não Wi-Fi (micro-ondas, câmeras sem fio, Bluetooth).
> - Esquecer que DFS pode mudar o canal sem aviso.

## Referências para aprofundar
- IEEE 802.11-2020, Anexo sobre canais; regulamentação da Anatel.
- CWNA Official Study Guide.

## Veja também
[[Padroes IEEE 802.11]] · [[Roaming e planejamento de cobertura]] · [[Meios de transmissao]] · [[Bluetooth]] · [[_MOC - Redes Sem Fio e Moveis]]

