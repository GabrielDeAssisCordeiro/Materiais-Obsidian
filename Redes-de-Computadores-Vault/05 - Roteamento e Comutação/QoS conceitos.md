---
titulo: "QoS: conceitos"
aliases:
  - "QoS"
  - "Qualidade de serviço"
  - "DiffServ"
  - "DSCP"
  - "LLQ"
  - "Policing"
  - "Shaping"
tags:
  - "redesdecomputadores"
  - "roteamento"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[Tabela de roteamento]]"
  - "[[Roteamento entre VLANs]]"
  - "[[HSRP e VRRP]]"
  - "[[_MOC - Roteamento e Comutacao]]"
---

# QoS: conceitos

## Resumo
**QoS** (*Quality of Service*) é o conjunto de técnicas que dá **tratamento diferenciado** ao tráfego quando os recursos são limitados. Em redes de pacotes, voz, vídeo e aplicações críticas sofrem com atraso, jitter e perda; o QoS prioriza esses fluxos sobre tráfego que tolera atraso (backup, download). Só faz diferença quando há **congestionamento**.

## Conceitos-chave
- **Modelos:** *Best effort* (sem garantias), *IntServ* (reserva de recursos por fluxo, via RSVP; não escala) e **DiffServ** (marcação por classe; o modelo dominante).
- **Classificação e marcação:** identificar o tráfego (ACL, protocolo, porta) e marcá-lo: **DSCP** (6 bits no IP, RFC 2474) e **CoS/PCP** (3 bits no 802.1Q).
- **Enfileiramento:** FIFO, WFQ, **CBWFQ** e **LLQ** (fila de prioridade estrita para voz).
- **Policing:** limita a taxa e **descarta ou remarca** o excesso. **Shaping:** limita a taxa **armazenando** o excesso em fila (suaviza o tráfego, adiciona atraso).
- **Prevenção de congestionamento:** **WRED** descarta pacotes de forma antecipada e probabilística.
- **Fronteira de confiança (trust boundary):** ponto até onde se aceitam marcações de hosts.

## Como funciona
Valores DSCP usuais:

| Classe | DSCP | Valor | Uso |
|---|---|---|---|
| EF (Expedited Forwarding) | 46 | 101110 | Voz (RTP) |
| AF41 | 34 | 100010 | Vídeo interativo |
| AF31 | 26 | 011010 | Dados críticos / sinalização |
| CS3 | 24 | 011000 | Sinalização de chamadas |
| CS1 | 8 | 001000 | Scavenger (baixa prioridade) |
| BE / Default | 0 | 000000 | Melhor esforço |

O campo ToS/DS de 8 bits traz o DSCP nos 6 bits mais altos. Para EF: 46 × 4 = 184 = `0xB8`.

```mermaid
flowchart LR
  A[Entrada] --> B[Classificação] --> C[Marcação DSCP] --> D{Excesso?}
  D -- Sim --> E[Policing ou Shaping]
  D -- Não --> F[Fila: LLQ para voz, CBWFQ para o resto]
  E --> F
  F --> G[Saída pelo enlace]
```

## Exemplo prático
> [!example] Banda da voz G.711
> Codec G.711 (64 kbps), pacotes de 20 ms → 50 pacotes por segundo. Payload = 160 bytes; + 12 (RTP) + 8 (UDP) + 20 (IP) = 200 bytes por pacote. Taxa L3 = 200 × 8 × 50 = **80 kbps** por chamada. Com Ethernet (+18 bytes): 218 × 8 × 50 = **87,2 kbps**. Dez chamadas ≈ 800 kbps na camada 3. Isso ajuda a dimensionar a fila LLQ (limitada a cerca de 33% do enlace por boa prática).

```cisco
class-map match-all VOZ
 match dscp ef
class-map match-all VIDEO
 match dscp af41
policy-map SAIDA-WAN
 class VOZ
  priority percent 20
 class VIDEO
  bandwidth percent 30
 class class-default
  fair-queue
interface gigabitEthernet 0/1
 service-policy output SAIDA-WAN
```

## Boas práticas
- Classifique e marque **o mais perto possível da origem** e confie nas marcações apenas na fronteira de confiança.
- Mantenha uma política consistente fim a fim (inclusive com a operadora).
- Priorize voz com LLQ, mas **limite** a fila prioritária para não matar as demais classes.
- Meça antes e depois (latência, jitter e perda).

## Erros comuns
> [!warning] Cuidado
> - Achar que QoS "cria banda": ele só decide quem espera ou é descartado.
> - Operadoras podem **remarcar** DSCP para 0; valide com a operadora.
> - Marcar tudo como prioridade: se tudo é prioritário, nada é.

## Referências para aprofundar
- RFC 2474, RFC 2475 (DiffServ), RFC 4594 (diretrizes de configuração).
- Szigeti et al., *End-to-End QoS Network Design*.

## Veja também
[[Tabela de roteamento]] · [[Roteamento entre VLANs]] · [[HSRP e VRRP]] · [[_MOC - Roteamento e Comutacao]]

