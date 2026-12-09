---
titulo: "Roaming e planejamento de cobertura"
aliases:
  - "Roaming"
  - "Site survey"
  - "802.11r"
  - "802.11k"
  - "802.11v"
  - "Cobertura Wi-Fi"
tags:
  - "redesdecomputadores"
  - "wireless"
tipo: "conceito"
nivel: "avancado"
criado: "2026-11-19"
relacionados:
  - "[[Bandas e canais Wi-Fi]]"
  - "[[SSID BSS e ESS]]"
  - "[[Seguranca Wi-Fi]]"
  - "[[_MOC - Redes Sem Fio e Moveis]]"
---

# Roaming e planejamento de cobertura

## Resumo
O **roaming** é a troca transparente de um cliente de um AP para outro dentro do mesmo ESS, sem perder a sessão. O **planejamento de cobertura** define quantos APs são necessários, onde instalá-los, quais canais e potências usar, de modo a garantir **sinal**, **capacidade** e **roaming** adequados. Um bom projeto parte de requisitos (aplicações, densidade de usuários) e termina em medições (*site survey*).

## Conceitos-chave
- **Roaming:** o cliente **decide** quando trocar (por RSSI, taxa, retries). O AP pode sugerir.
- **802.11k:** *neighbor reports*: o AP informa quais APs vizinhos existem. **802.11v:** o AP sugere a mudança (*BSS transition management*). **802.11r:** *Fast BSS Transition*, reduz a troca de chaves a < 50 ms (importante para voz).
- **Sticky client:** cliente que insiste em um AP distante e com sinal ruim.
- **Sobreposição de células:** de 15% a 20% entre APs vizinhos para permitir o roaming; excessiva sobreposição gera interferência co-canal.
- **Critérios de projeto:** sinal ≥ **−67 dBm** (voz/vídeo) ou **−70 dBm** (dados), **SNR ≥ 25 dB**, taxa mínima e poucos *retries*.
- **Capacidade:** definida pelo número de clientes e pelo tráfego por usuário (tempo de ar), não só pela cobertura.
- **Site survey:** *preditivo* (simulação sobre planta), *passivo* (mede o sinal) e *ativo* (mede throughput associado).

## Como funciona
```mermaid
sequenceDiagram
    participant C as Cliente
    participant A1 as AP1 (sinal -75 dBm)
    participant A2 as AP2 (sinal -60 dBm)
    C->>A1: Dados (RSSI caindo)
    A1-->>C: 802.11k: lista de vizinhos
    A1-->>C: 802.11v: sugere AP2
    C->>A2: Reassociation (802.11r: chaves em cache)
    A2-->>C: OK (troca em poucas dezenas de ms)
```

Etapas do projeto: (1) requisitos (aplicações, densidade, dispositivos); (2) planta e materiais (concreto, vidro e metal atenuam muito); (3) simulação preditiva; (4) instalação piloto; (5) *survey* de validação; (6) ajustes de canais e potência; (7) monitoramento contínuo.

| Elemento | Recomendação |
|---|---|
| Canais 2,4 GHz | 1, 6 e 11; considere desativar rádios 2,4 GHz em parte dos APs |
| Canais 5/6 GHz | 20 a 80 MHz conforme a densidade |
| Potência | Balanceada com a do cliente (clientes costumam transmitir menos que o AP) |
| Altura | 2,5 a 4 m no teto; no teto para escritórios, em paredes/corredores conforme o modelo |
| Taxas mínimas | Desabilitar as mais baixas (≥ 12 Mbps no 5 GHz) |

## Exemplo prático
> [!example] Dimensionando por capacidade
> Auditório com **200 usuários** e meta de **40 clientes por AP**: 200 / 40 = **5 APs**. Se cada usuário precisa de 5 Mbps simultâneos de throughput real, a demanda é 1.000 Mbps. Um AP Wi-Fi 6 entrega em campo ≈ 400 a 600 Mbps agregados; portanto, 2 a 3 APs seriam necessários para a banda, mas 5 para a densidade de associações. **Vale o maior valor: 5 APs**, em canais diferentes de 5 GHz (20/40 MHz).
>
> **Margem de sinal:** AP com 17 dBm de potência e perdas somando 70 dB no ponto-alvo → −53 dBm no cliente, acima do mínimo de −67 dBm com margem de 14 dB (adequado).

## Boas práticas
- Faça o *site survey* com os **mesmos dispositivos** e aplicações que os usuários usarão.
- Use RRM/auto-canal moderado e revise periodicamente.
- Habilite 802.11k/v/r quando todos os clientes suportarem; teste a compatibilidade.
- Documente o mapa de cobertura, a potência e os canais de cada AP.

## Erros comuns
> [!warning] Cuidado
> - Aumentar a potência dos APs para "melhorar o sinal": o cliente ouve o AP, mas o AP não ouve o cliente (assimetria).
> - Instalar APs apenas nos corredores, ignorando as paredes de concreto.
> - Projetar só para cobertura, esquecendo a capacidade (airtime).
> - Misturar SSIDs/segurança diferentes entre os APs do mesmo ESS.

## Referências para aprofundar
- IEEE 802.11k, 802.11r e 802.11v; guias de projeto de Cisco, Aruba e Ekahau.
- CWDP/CWNA study guides.

## Veja também
[[Bandas e canais Wi-Fi]] · [[SSID BSS e ESS]] · [[Seguranca Wi-Fi]] · [[Desempenho de redes]] · [[_MOC - Redes Sem Fio e Moveis]]

