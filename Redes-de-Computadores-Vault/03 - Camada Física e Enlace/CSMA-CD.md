---
titulo: "CSMA/CD"
aliases:
  - "CSMA/CD"
  - "Detecção de colisão"
  - "Backoff exponencial"
  - "Domínio de colisão"
tags:
  - "redesdecomputadores"
  - "enlace"
tipo: "protocolo"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[Padroes Ethernet]]"
  - "[[Quadro Ethernet]]"
  - "[[Switches e tabela MAC]]"
  - "[[_MOC - Camada Fisica e Enlace]]"
---

# CSMA/CD

## Resumo
**CSMA/CD** (*Carrier Sense Multiple Access with Collision Detection*) é o método de acesso ao meio da Ethernet **half-duplex**. Cada estação escuta o meio antes de transmitir, detecta colisões durante a transmissão e, se ocorrerem, espera um tempo aleatório antes de tentar de novo. Em redes modernas com switches e full-duplex, ele **não é mais usado**, mas é cobrado em provas e explica várias regras da Ethernet.

## Conceitos-chave
- **Carrier sense:** escutar o meio. **Multiple access:** várias estações compartilham o meio. **Collision detection:** perceber colisão enquanto transmite.
- **Colisão:** duas estações transmitem simultaneamente; os sinais se misturam.
- **Sinal de jam:** 32 bits enviados após detectar colisão para garantir que todos percebam.
- **Slot time:** 512 bit times (64 bytes). A 10 Mbps = 51,2 µs.
- **Backoff exponencial binário (BEB):** após a n-ésima colisão, escolhe-se K aleatório entre 0 e 2^min(n,10) − 1 e espera-se K × slot time. Após 16 tentativas, o quadro é descartado.
- **Domínio de colisão:** conjunto de estações que podem colidir (hub: todas; switch: uma por porta).

## Como funciona
```mermaid
flowchart TD
  A[Quer transmitir] --> B{Meio livre?}
  B -- Não --> B
  B -- Sim --> C[Transmite e escuta]
  C --> D{Colisão?}
  D -- Não --> E[Fim com sucesso]
  D -- Sim --> F[Envia jam]
  F --> G[Backoff aleatório]
  G --> H{Tentativas maiores que 16?}
  H -- Não --> B
  H -- Sim --> I[Descarta o quadro]
```

O **tamanho mínimo de 64 bytes** do quadro garante que a estação ainda esteja transmitindo quando o sinal de colisão voltar da outra extremidade (ida e volta no pior caso). Por isso o diâmetro máximo de uma rede half-duplex a 10 Mbps é limitado; a 100 Mbps, o limite cai (cerca de 200 m), e em 1 Gbps half-duplex exigiria *carrier extension*, razão pela qual a prática passou a ser só full-duplex.

| Característica | Half-duplex (hub) | Full-duplex (switch) |
|---|---|---|
| Colisões | Sim | Não |
| CSMA/CD | Ativo | Desativado |
| Capacidade | Compartilhada | Dedicada por porta, nos dois sentidos |
| Meio | Um par para TX e RX | Pares separados |

## Exemplo prático
> [!example] Backoff
> Após a **3ª colisão**, K é sorteado entre 0 e 2³ − 1 = 7. Em 10 Mbps, o tempo de espera varia de 0 a 7 × 51,2 µs = **358,4 µs**. Após a 10ª colisão, o limite de K é 1.023 (2¹⁰ − 1) e fica fixo até a 16ª tentativa.
>
> **Slot time:** 512 bits / 10.000.000 bps = 51,2 µs. A 100 Mbps: 5,12 µs.

## Boas práticas
- Elimine hubs: use switches com full-duplex.
- Confirme duplex negociado (`show interfaces status`); evite *duplex mismatch*.
- Se vir *late collisions* em um enlace "full-duplex", suspeite de configuração incompatível ou cabo acima do limite.

## Erros comuns
> [!warning] Cuidado
> - Achar que Wi-Fi usa CSMA/CD: usa **CSMA/CA**, pois não é possível escutar durante a transmissão.
> - Confundir domínio de colisão com domínio de broadcast: switches separam colisão por porta, mas **não** separam broadcast (VLANs e routers separam).

> [!question] Para refletir
> Por que um quadro de 40 bytes de dados deve receber padding antes de ser enviado em Ethernet half-duplex?

## Referências para aprofundar
- IEEE 802.3, cláusula 4 (método de acesso CSMA/CD).
- Kurose & Ross, seção 6.3 (acesso múltiplo).

## Veja também
[[Padroes Ethernet]] · [[Quadro Ethernet]] · [[Switches e tabela MAC]] · [[_MOC - Camada Fisica e Enlace]]

