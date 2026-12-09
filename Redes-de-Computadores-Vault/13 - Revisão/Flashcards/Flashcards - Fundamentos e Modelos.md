---
titulo: "Flashcards: Fundamentos e Modelos de Referência"
aliases:
  - "Flashcards: Fundamentos e Modelos de Referência"
tags:
  - "redesdecomputadores"
  - "flashcards"
  - "revisao"
tipo: "revisao"
nivel: "iniciante"
criado: "2026-11-19"
relacionados:
  - "[[O que e uma rede]]"
  - "[[Desempenho de redes]]"
  - "[[Modelo OSI]]"
  - "[[Encapsulamento - visao geral]]"
  - "[[_MOC - Revisao]]"
---

# Flashcards: Fundamentos e Modelos de Referência

## Resumo
22 flashcards em formato de linha única (pergunta, dois-pontos duplos e resposta), compatíveis com o plugin **Spaced Repetition**. Responda mentalmente antes de revelar a resposta e marque o grau de dificuldade para agendar a próxima revisão.

## Conceitos-chave
- Cada cartão ocupa uma linha, com a pergunta e a resposta separadas por dois-pontos duplos.
- Tag do baralho: `#flashcards` (já incluída nesta nota).
- Revise em intervalos crescentes (1, 3, 7 e 14 dias).

## Como funciona
Qual a diferença entre largura de banda e throughput?::Largura de banda é a capacidade máxima do enlace; throughput é a taxa efetivamente alcançada, sempre menor ou igual à largura de banda.
Quais são os quatro componentes do atraso em um salto?::Processamento, fila, transmissão (L/R) e propagação (distância/velocidade).
Como se calcula o atraso de transmissão?::L/R: tamanho do pacote em bits dividido pela taxa do enlace em bps.
Qual o atraso de transmissão de 1.500 bytes em um enlace de 100 Mbps?::12.000 bits / 100.000.000 bps = 120 µs.
Qual a latência de propagação aproximada por km em fibra ou cobre?::Cerca de 5 µs por km (sinal a ~2 × 10^8 m/s).
O que é o BDP (Bandwidth-Delay Product)?::Banda × RTT: a quantidade de dados "em voo" necessária para encher o enlace.
Qual o BDP de um enlace de 100 Mbps com RTT de 20 ms?::100.000.000 × 0,02 = 2.000.000 bits = 250.000 bytes.
O que é jitter?::A variação da latência entre pacotes consecutivos; prejudica voz e vídeo.
Quantos enlaces tem uma malha completa de n nós?::n(n−1)/2.
Quantos enlaces tem uma malha completa de 6 nós?::6 × 5 / 2 = 15 enlaces.
Qual técnica reserva recursos de ponta a ponta: comutação de circuitos ou de pacotes?::Circuitos; a comutação de pacotes compartilha o enlace por multiplexação estatística.
O que é store-and-forward?::O router recebe o pacote inteiro antes de retransmiti-lo ao próximo enlace.
Quem publica as RFCs e quais protocolos define?::A IETF, que define protocolos da Internet (IP, TCP, DNS, HTTP, BGP, OSPF).
Qual padrão IEEE define a Ethernet e qual define o Wi-Fi?::802.3 define a Ethernet e 802.11 define o Wi-Fi.
Quantas camadas tem o modelo OSI e quais são?::Sete: Física, Enlace, Rede, Transporte, Sessão, Apresentação e Aplicação.
Quantas camadas tem o modelo TCP/IP?::Quatro: Aplicação, Transporte, Internet e Acesso à rede (cinco na versão didática).
Qual o PDU do transporte, da rede e do enlace?::Segmento (TCP) ou datagrama (UDP), pacote e quadro, respectivamente.
Em qual camada OSI atuam endereços MAC e switches?::Camada 2 (enlace).
Em qual camada OSI atuam endereços IP e routers?::Camada 3 (rede).
O que muda a cada salto: IP ou MAC?::O MAC (e o TTL) muda a cada salto; os IPs permanecem, exceto com NAT.
Qual o tamanho do quadro Ethernet com 500 bytes de dados HTTP sobre TCP/IPv4?::500 + 20 (TCP) + 20 (IP) + 14 (Ethernet) + 4 (FCS) = 558 bytes.
Por que o TCP/IP prevaleceu sobre o OSI?::Seus protocolos já funcionavam, eram abertos e tinham base instalada; os protocolos OSI chegaram tarde e eram complexos.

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
[[O que e uma rede]] · [[Desempenho de redes]] · [[Modelo OSI]] · [[Encapsulamento - visao geral]] · [[_MOC - Revisao]]

#flashcards #redes/revisao/fundamentos
