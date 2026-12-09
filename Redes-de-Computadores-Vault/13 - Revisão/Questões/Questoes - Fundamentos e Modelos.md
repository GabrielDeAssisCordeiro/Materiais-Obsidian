---
titulo: "Questões: Fundamentos e Modelos de Referência"
aliases:
  - "Questões: Fundamentos e Modelos de Referência"
tags:
  - "redesdecomputadores"
  - "questoes"
  - "revisao"
tipo: "revisao"
nivel: "iniciante"
criado: "2026-11-19"
relacionados:
  - "[[Desempenho de redes]]"
  - "[[Modelo OSI]]"
  - "[[PDUs por camada]]"
  - "[[Topologias de rede]]"
  - "[[_MOC - Revisao]]"
---

# Questões: Fundamentos e Modelos de Referência

## Resumo
11 questões de múltipla escolha (numeradas de 1 a 11) com **gabarito comentado** em blocos recolhidos. Tente resolver antes de abrir o gabarito e refaça à mão os cálculos numéricos.

## Conceitos-chave
- Cada questão tem quatro alternativas (A a D) e uma única correta.
- Clique em *Gabarito comentado* para ver a resposta e a explicação.
- Meta: acertar ao menos **80%** antes de avançar de bloco.

## Como funciona
**Questão 1.** Sobre largura de banda e throughput, é correto afirmar que:

- A) são sinônimos exatos em qualquer cenário.
- B) largura de banda mede o atraso e throughput mede a perda.
- C) o throughput efetivo é sempre menor ou igual à largura de banda do enlace.
- D) o throughput pode exceder a largura de banda se houver compressão ilimitada.

> [!question]- Gabarito comentado
> **Resposta: C.** A largura de banda é a capacidade máxima; o throughput é o que de fato se obtém (sempre ≤ capacidade), afetado por overhead, perdas e protocolos.

**Questão 2.** Qual o atraso de **transmissão** de um pacote de 1.500 bytes em um enlace de 10 Mbps?

- A) 12 ms
- B) 1,2 ms
- C) 120 µs
- D) 0,12 ms

> [!question]- Gabarito comentado
> **Resposta: B.** L = 1.500 × 8 = 12.000 bits; 12.000 / 10.000.000 = 0,0012 s = 1,2 ms. Em 100 Mbps seria 0,12 ms (120 µs).

**Questão 3.** Um enlace de fibra de 3.000 km, com sinal a 2 × 10⁸ m/s, tem atraso de **propagação** de:

- A) 1,5 ms
- B) 30 µs
- C) 150 ms
- D) 15 ms

> [!question]- Gabarito comentado
> **Resposta: D.** d / v = 3.000.000 m / 2 × 10⁸ m/s = 0,015 s = 15 ms (cerca de 5 µs por km).

**Questão 4.** Qual o BDP de um enlace de 1 Gbps com RTT de 10 ms?

- A) 10.000.000 bytes
- B) 125.000 bytes
- C) 12.500 bytes
- D) 1.250.000 bytes (1,25 MB)

> [!question]- Gabarito comentado
> **Resposta: D.** BDP = 10⁹ × 0,01 = 10⁷ bits = 1.250.000 bytes. É a janela mínima para encher o enlace.

**Questão 5.** Quantos enlaces são necessários para uma malha completa (full mesh) com 8 roteadores?

- A) 16
- B) 32
- C) 28
- D) 56

> [!question]- Gabarito comentado
> **Resposta: C.** n(n−1)/2 = 8 × 7 / 2 = 28 (56 é o dobro, contando os dois sentidos).

**Questão 6.** Um enlace de 1 Mbps atende usuários que, quando ativos, usam 100 kbps. Com **comutação de circuitos**, quantos usuários cabem?

- A) 35
- B) 100
- C) 10
- D) 1.000

> [!question]- Gabarito comentado
> **Resposta: C.** 1.000 kbps / 100 kbps = 10 usuários simultâneos reservados. Com comutação de pacotes (multiplexação estatística), muito mais usuários compartilham o enlace, pois raramente transmitem ao mesmo tempo.

**Questão 7.** Em qual camada do modelo OSI atuam o roteamento e o endereçamento IP?

- A) Enlace (camada 2)
- B) Rede (camada 3)
- C) Transporte (camada 4)
- D) Sessão (camada 5)

> [!question]- Gabarito comentado
> **Resposta: B.** A camada de rede cuida do endereçamento lógico e do roteamento. O enlace usa MAC; o transporte usa portas.

**Questão 8.** Qual é o PDU da camada de enlace de dados?

- A) Bits
- B) Segmento
- C) Pacote
- D) Quadro (frame)

> [!question]- Gabarito comentado
> **Resposta: D.** Quadro (enlace); pacote (rede); segmento ou datagrama (transporte); bits (física).

**Questão 9.** Ao atravessar um router, o que **muda** no quadro/pacote encaminhado (sem NAT)?

- A) Nada: o quadro é entregue intacto.
- B) Os endereços IP de origem e destino.
- C) Os endereços MAC (e o TTL); os IPs permanecem.
- D) As portas TCP de origem e destino.

> [!question]- Gabarito comentado
> **Resposta: C.** O router desencapsula o quadro, decrementa o TTL do IP e cria um novo quadro com MACs do próximo enlace. Os IPs só mudam com NAT.

**Questão 10.** Qual o tamanho do quadro Ethernet (sem preâmbulo) ao transportar 1.000 bytes de dados TCP sobre IPv4?

- A) 1.518 bytes
- B) 1.058 bytes
- C) 1.040 bytes
- D) 1.054 bytes

> [!question]- Gabarito comentado
> **Resposta: B.** 1.000 + 20 (TCP) + 20 (IPv4) + 14 (cabeçalho Ethernet) + 4 (FCS) = 1.058 bytes.

**Questão 11.** Uma conexão de 100 Mbps pode transferir, no máximo teórico, quantos MB/s?

- A) 800 MB/s
- B) 100 MB/s
- C) 1,25 MB/s
- D) 12,5 MB/s

> [!question]- Gabarito comentado
> **Resposta: D.** 100 Mbps ÷ 8 = 12,5 MB/s (megabytes por segundo). Cuidado com a confusão entre Mbps (bits) e MB/s (bytes).


## Exemplo prático
> [!example] Folha de respostas
> 1-C · 2-B · 3-D · 4-D · 5-C · 6-C · 7-B · 8-D · 9-C · 10-B · 11-D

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
[[Desempenho de redes]] · [[Modelo OSI]] · [[PDUs por camada]] · [[Topologias de rede]] · [[_MOC - Revisao]]

