---
titulo: "Edge computing"
aliases:
  - "Edge computing"
  - "MEC"
  - "Fog computing"
  - "Computação de borda"
tags:
  - "redesdecomputadores"
  - "nuvem"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[CDN]]"
  - "[[Redes celulares 4G e 5G]]"
  - "[[IoT LoRa Zigbee e MQTT]]"
  - "[[_MOC - Redes Modernas]]"
---

# Edge computing

## Resumo
A **computação de borda** (*edge computing*) leva o **processamento e o armazenamento** para perto de onde os dados são gerados ou consumidos (sensores, fábricas, lojas, antenas celulares), em vez de enviar tudo a datacenters distantes. Reduz **latência**, **consumo de banda** e dependência de conectividade, e ajuda a atender requisitos de **soberania de dados**. É complementar à nuvem, não um substituto.

## Conceitos-chave
- **Motivos:** latência baixa (jogos, AR/VR, controle industrial, veículos), volume de dados (vídeo, IoT), resiliência (operar offline) e privacidade/regulação (LGPD).
- **Camadas:** *dispositivo* (câmera, sensor) → *borda local* (gateway, servidor na loja/fábrica) → *borda de rede/operadora* (**MEC**, *Multi-access Edge Computing*, integrado ao 5G) → *nuvem regional/central*.
- **CDN:** forma antiga e consolidada de edge, focada em cache de conteúdo ([[CDN]]).
- **Fog computing:** termo para a camada intermediária entre dispositivo e nuvem.
- **Plataformas:** Kubernetes leve (**K3s**, **KubeEdge**), AWS Outposts/Wavelength, Azure Stack Edge, Cloudflare Workers.
- **Desafios:** gestão de **milhares de locais**, segurança física, energia, atualização remota, conectividade intermitente.

## Como funciona
```mermaid
graph LR
  S[Sensores e câmeras] --> G[Gateway/servidor de borda]
  G -->|processa localmente| R[Decisão em milissegundos]
  G -->|envia só eventos e resumos| N[Nuvem: análise, treino de IA, arquivo]
  N -->|atualiza modelos e políticas| G
```

**Latência física:** o sinal em fibra percorre ~**5 µs por km** (≈ 2 × 10⁸ m/s). Cada 100 km de distância adiciona 0,5 ms de ida (≈ **1 ms de RTT**), sem contar equipamentos e filas. Um datacenter a 2.000 km impõe ≥ **20 ms de RTT** só pela propagação; uma borda a 20 km reduz isso para ≈ **0,2 ms**.

| Aplicação | Latência desejada | Onde processar |
|---|---|---|
| Controle de robô industrial | < 10 ms | Borda local |
| Realidade aumentada / cloud gaming | 10 a 30 ms | Borda de operadora (MEC) |
| Análise de vídeo em loja | 100 ms a 1 s | Borda local |
| Relatórios e *analytics* históricos | Segundos a horas | Nuvem |

## Exemplo prático
> [!example] Economia de banda com análise na borda
> 20 câmeras de 4 Mbps cada geram 80 Mbps para a nuvem se tudo for enviado. Com **inferência local** (detecção de pessoas/eventos), apenas **1%** do volume (clipes de eventos e metadados) é enviado: **0,8 Mbps**, uma redução de 99%. Em um mês (30 dias), o tráfego cai de ≈ 25,9 TB para ≈ 259 GB (80 Mbps = 10 MB/s × 86.400 × 30 ≈ 25,9 TB).

```bash
# K3s em um servidor de borda (cluster Kubernetes leve)
curl -sfL https://get.k3s.io | sh -
sudo k3s kubectl get nodes
```

## Boas práticas
- Decida **o que fica na borda** (decisão rápida, filtragem) e **o que vai à nuvem** (treinamento, histórico).
- Projete para **desconexão**: a borda deve operar sem a nuvem e sincronizar depois.
- Automatize implantações e atualizações em escala (GitOps, OTA) e proteja o acesso físico e lógico.
- Use criptografia em trânsito/repouso, identidade forte de dispositivos e segmentação (Zero Trust).
- Monitore remotamente (telemetria) e planeje a redundância de energia e de links.

## Erros comuns
> [!warning] Cuidado
> - Tratar o edge como "mini datacenter" sem plano de gestão de frota.
> - Esquecer a segurança física dos equipamentos em locais não controlados.
> - Mover tudo para a borda por moda, sem requisito de latência ou banda.
> - Ignorar as limitações de energia, resfriamento e espaço.

## Referências para aprofundar
- ETSI MEC (GS MEC 003), LF Edge (*Linux Foundation Edge*), documentação de K3s e KubeEdge.
- Shi et al., *Edge Computing: Vision and Challenges*.

## Veja também
[[CDN]] · [[Redes celulares 4G e 5G]] · [[IoT LoRa Zigbee e MQTT]] · [[Segmentacao e Zero Trust]] · [[_MOC - Redes Modernas]]

