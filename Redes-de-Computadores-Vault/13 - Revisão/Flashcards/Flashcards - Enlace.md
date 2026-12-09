---
titulo: "Flashcards: Camada Física e Enlace"
aliases:
  - "Flashcards: Camada Física e Enlace"
tags:
  - "redesdecomputadores"
  - "flashcards"
  - "revisao"
tipo: "revisao"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[Enderecamento MAC]]"
  - "[[Quadro Ethernet]]"
  - "[[Switches e tabela MAC]]"
  - "[[VLANs e 802.1Q]]"
  - "[[_MOC - Revisao]]"
---

# Flashcards: Camada Física e Enlace

## Resumo
27 flashcards em formato de linha única (pergunta, dois-pontos duplos e resposta), compatíveis com o plugin **Spaced Repetition**. Responda mentalmente antes de revelar a resposta e marque o grau de dificuldade para agendar a próxima revisão.

## Conceitos-chave
- Cada cartão ocupa uma linha, com a pergunta e a resposta separadas por dois-pontos duplos.
- Tag do baralho: `#flashcards` (já incluída nesta nota).
- Revise em intervalos crescentes (1, 3, 7 e 14 dias).

## Como funciona
Qual o tamanho e a estrutura de um endereço MAC?::48 bits: 24 bits de OUI (fabricante) e 24 bits da placa.
Qual bit do primeiro byte do MAC indica multicast ou broadcast?::O bit menos significativo (I/G): 1 = grupo.
Qual o MAC de broadcast?::ff:ff:ff:ff:ff:ff.
Qual o MAC de multicast do grupo IPv4 224.0.0.5?::01:00:5e:00:00:05.
Quais os tamanhos mínimo e máximo do quadro Ethernet?::64 bytes e 1.518 bytes (1.522 com tag 802.1Q).
Qual o MTU da Ethernet?::1.500 bytes de payload.
Quais os EtherTypes de IPv4, ARP, IPv6 e 802.1Q?::0x0800, 0x0806, 0x86DD e 0x8100.
O que é o FCS?::CRC-32 de 4 bytes no fim do quadro, usado para detectar erros.
O CRC corrige erros?::Não, apenas detecta; o quadro com erro é descartado.
Qual o bit de paridade par para 1011001?::0, pois há quatro bits 1 (quantidade par).
Qual o resto do CRC para dados 1101 com gerador 1011?::001 (quadro transmitido 1101001).
O que o CSMA/CD faz após uma colisão?::Envia sinal de jam, espera um backoff exponencial binário aleatório e tenta de novo (até 16 vezes).
Qual o slot time da Ethernet a 10 Mbps?::512 bit times = 51,2 µs.
Como o switch aprende os endereços MAC?::Registra o MAC de origem de cada quadro junto com a porta de entrada.
Quando o switch inunda (flooding) um quadro?::Quando o destino é desconhecido, ou é broadcast ou multicast, dentro da mesma VLAN.
Quantos domínios de colisão e de broadcast um switch cria?::Um domínio de colisão por porta e um domínio de broadcast por VLAN.
Qual o tamanho e os campos da tag 802.1Q?::4 bytes: TPID 0x8100 (16 bits), PCP (3), DEI (1) e VID (12).
Quais VLAN IDs são utilizáveis?::De 1 a 4094.
O que é a VLAN nativa em um trunk?::A VLAN cujo tráfego circula sem tag.
Qual protocolo evita loops de camada 2?::STP (802.1D) e sua versão rápida RSTP (802.1w).
Como o STP elege o root bridge?::Pelo menor Bridge ID (prioridade, depois MAC).
Qual a diferença de convergência entre STP e RSTP?::STP leva de 30 a 50 s; o RSTP converge em poucos segundos.
O que o LACP faz e qual a limitação de um fluxo único?::Agrega links em um canal lógico (802.1AX); um fluxo único usa apenas um membro.
Para que serve o ARP?::Resolve um IPv4 em MAC, com request em broadcast e reply em unicast (EtherType 0x0806).
Qual o alcance máximo de um segmento UTP em Ethernet?::100 metros.
Quais pinos o 100BASE-TX usa para transmitir e receber?::Pinos 1-2 para transmitir e 3-6 para receber.
Qual a fórmula de Shannon para a capacidade de um canal?::C = B × log2(1 + SNR), com SNR linear.

## Exemplo prático
> [!example] Como estudar
> Cubra a resposta, responda em voz alta, confira e, nos cálculos (subnetting, atrasos), **refaça a conta no papel**. Cartões errados voltam mais cedo.

## Boas práticas
- Crie flashcards próprios para os pontos em que você erra nas questões.
- Mantenha cada cartão atômico: uma ideia por pergunta.
- Revise diariamente poucos cartões, em vez de maratonas.

## Erros comuns
> [!warning] Atenção
> Decorar a resposta sem entender o motivo falha em provas. Se não souber explicar, volte à nota de origem.

## Referências para aprofundar
- Notas de origem linkadas abaixo e as referências de cada uma.
- Documentação do plugin Spaced Repetition.

## Veja também
[[Enderecamento MAC]] · [[Quadro Ethernet]] · [[Switches e tabela MAC]] · [[VLANs e 802.1Q]] · [[_MOC - Revisao]]

#flashcards #redes/revisao/enlace
