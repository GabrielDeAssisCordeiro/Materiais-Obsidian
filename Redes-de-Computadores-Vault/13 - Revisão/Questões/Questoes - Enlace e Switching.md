---
titulo: "Questões: Camada Física, Enlace e Switching"
aliases:
  - "Questões: Camada Física, Enlace e Switching"
tags:
  - "redesdecomputadores"
  - "questoes"
  - "revisao"
tipo: "revisao"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[Enderecamento MAC]]"
  - "[[Quadro Ethernet]]"
  - "[[Deteccao e correcao de erros]]"
  - "[[Sinais e codificacao]]"
  - "[[_MOC - Revisao]]"
---

# Questões: Camada Física, Enlace e Switching

## Resumo
12 questões de múltipla escolha (numeradas de 12 a 23) com **gabarito comentado** em blocos recolhidos. Tente resolver antes de abrir o gabarito e refaça à mão os cálculos numéricos.

## Conceitos-chave
- Cada questão tem quatro alternativas (A a D) e uma única correta.
- Clique em *Gabarito comentado* para ver a resposta e a explicação.
- Meta: acertar ao menos **80%** antes de avançar de bloco.

## Como funciona
**Questão 12.** Qual bit do primeiro byte de um endereço MAC indica tráfego de grupo (multicast/broadcast)?

- A) Os 24 bits do OUI.
- B) O bit mais significativo.
- C) O segundo bit mais significativo (U/L).
- D) O bit menos significativo (I/G).

> [!question]- Gabarito comentado
> **Resposta: D.** O bit I/G (o menos significativo do primeiro byte) igual a 1 indica grupo; o bit U/L indica endereço universal ou administrado localmente.

**Questão 13.** Qual o tamanho **mínimo** de um quadro Ethernet (do MAC de destino ao FCS)?

- A) 512 bytes
- B) 1.518 bytes
- C) 46 bytes
- D) 64 bytes

> [!question]- Gabarito comentado
> **Resposta: D.** 64 bytes (46 de payload mínimo + 14 + 4). O mínimo garante a detecção de colisões em CSMA/CD.

**Questão 14.** Usando paridade **par**, qual bit deve ser acrescentado aos dados 1101101?

- A) 0
- B) Depende do FCS.
- C) Nenhum: a paridade já está correta.
- D) 1

> [!question]- Gabarito comentado
> **Resposta: D.** Os dados têm cinco bits 1 (ímpar). Para a quantidade total de 1s ser par, o bit de paridade é 1.

**Questão 15.** Calcule o CRC (resto) dos dados 1101 com o gerador 1011.

- A) 010
- B) 001
- C) 110
- D) 101

> [!question]- Gabarito comentado
> **Resposta: B.** 1101000 ÷ 1011 (módulo 2) resulta em resto 001; o quadro transmitido é 1101001.

**Questão 16.** Qual o slot time de uma Ethernet half-duplex a 100 Mbps (512 bit times)?

- A) 51,2 µs
- B) 512 µs
- C) 0,512 µs
- D) 5,12 µs

> [!question]- Gabarito comentado
> **Resposta: D.** 512 bits / 100.000.000 bps = 5,12 µs (a 10 Mbps seria 51,2 µs).

**Questão 17.** Um switch de 24 portas, com todas as portas em 3 VLANs, tem quantos domínios de colisão e de broadcast?

- A) 1 de colisão e 3 de broadcast
- B) 24 de colisão e 3 de broadcast
- C) 3 de colisão e 24 de broadcast
- D) 24 de colisão e 1 de broadcast

> [!question]- Gabarito comentado
> **Resposta: B.** Cada porta é um domínio de colisão (full-duplex); cada VLAN é um domínio de broadcast.

**Questão 18.** A tag 802.1Q acrescenta quantos bytes ao quadro, e qual o tamanho máximo do quadro marcado?

- A) 8 bytes; 1.526 bytes
- B) 4 bytes; 1.522 bytes
- C) 2 bytes; 1.520 bytes
- D) 4 bytes; 1.518 bytes

> [!question]- Gabarito comentado
> **Resposta: B.** A tag tem 4 bytes (TPID, PCP, DEI e VID), elevando o máximo de 1.518 para 1.522 bytes.

**Questão 19.** Três switches com prioridade 32768 e MACs 0000.0000.0001, 0000.0000.0002 e 0000.0000.0003. Qual será o root bridge?

- A) O de MAC 0000.0000.0001 (menor Bridge ID)
- B) O de MAC 0000.0000.0003
- C) O que for ligado primeiro
- D) Aquele com mais portas

> [!question]- Gabarito comentado
> **Resposta: A.** Empate na prioridade: vence o menor MAC (menor Bridge ID).

**Questão 20.** Um canal LACP agrega 4 links de 1 Gbps. Uma única transferência TCP entre dois hosts atinge no máximo:

- A) 2 Gbps
- B) 1 Gbps
- C) Depende do tamanho do arquivo.
- D) 4 Gbps

> [!question]- Gabarito comentado
> **Resposta: B.** O balanceamento é por fluxo (hash); um único fluxo usa apenas um membro. Vários fluxos diferentes usam os demais.

**Questão 21.** Qual o endereço MAC de destino de um ARP Request?

- A) ff:ff:ff:ff:ff:ff (broadcast)
- B) O MAC do host procurado
- C) O MAC do gateway
- D) 00:00:00:00:00:00

> [!question]- Gabarito comentado
> **Resposta: A.** O request é broadcast, pois o MAC do destino é justamente o que se procura. O reply é unicast.

**Questão 22.** Pelo limite de Nyquist, um canal sem ruído de 4.000 Hz com 8 níveis de sinal suporta quanto?

- A) 16.000 bps
- B) 12.000 bps
- C) 24.000 bps
- D) 32.000 bps

> [!question]- Gabarito comentado
> **Resposta: C.** C = 2 · B · log₂M = 2 × 4.000 × 3 = 24.000 bps.

**Questão 23.** Pela fórmula de Shannon, qual a capacidade aproximada de um canal de 1 MHz com SNR de 30 dB?

- A) ≈ 100 Mbps
- B) ≈ 1 Mbps
- C) ≈ 9,97 Mbps
- D) ≈ 30 Mbps

> [!question]- Gabarito comentado
> **Resposta: C.** SNR = 10^(30/10) = 1.000; C = 10⁶ × log₂(1.001) ≈ 9,97 × 10⁶ bps.


## Exemplo prático
> [!example] Folha de respostas
> 12-D · 13-D · 14-D · 15-B · 16-D · 17-B · 18-B · 19-A · 20-B · 21-A · 22-C · 23-C

## Boas práticas
- Anote as questões erradas e crie flashcards para elas.
- Em cálculos, escreva todos os passos, inclusive a conferência.
- Refaça as erradas depois de 48 horas.

## Erros comuns
> [!warning] Atenção
> Decorar a letra do gabarito não ajuda: entenda por que as alternativas incorretas estão erradas.

## Referências para aprofundar
- Notas de origem listadas em *Veja também* e suas referências.

## Veja também
[[Enderecamento MAC]] · [[Quadro Ethernet]] · [[Deteccao e correcao de erros]] · [[Sinais e codificacao]] · [[_MOC - Revisao]]

