---
titulo: "Flashcards: Roteamento e Comutação"
aliases:
  - "Flashcards: Roteamento e Comutação"
tags:
  - "redesdecomputadores"
  - "flashcards"
  - "revisao"
tipo: "revisao"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[Tabela de roteamento]]"
  - "[[OSPF]]"
  - "[[Distancia administrativa e metricas]]"
  - "[[BGP e sistemas autonomos]]"
  - "[[_MOC - Revisao]]"
---

# Flashcards: Roteamento e Comutação

## Resumo
28 flashcards em formato de linha única (pergunta, dois-pontos duplos e resposta), compatíveis com o plugin **Spaced Repetition**. Responda mentalmente antes de revelar a resposta e marque o grau de dificuldade para agendar a próxima revisão.

## Conceitos-chave
- Cada cartão ocupa uma linha, com a pergunta e a resposta separadas por dois-pontos duplos.
- Tag do baralho: `#flashcards` (já incluída nesta nota).
- Revise em intervalos crescentes (1, 3, 7 e 14 dias).

## Como funciona
Qual a ordem de decisão do router entre rotas candidatas?::Maior prefixo (longest match), depois menor distância administrativa e, por fim, menor métrica.
Quais as distâncias administrativas de estática, eBGP, EIGRP interno, OSPF, RIP e iBGP?::1, 20, 90, 110, 120 e 200.
Qual a rota padrão IPv4?::0.0.0.0/0.
O que é uma rota estática flutuante?::Estática de backup com distância administrativa maior que a da rota principal.
Qual a causa mais comum de ping que vai e não volta?::Ausência da rota de retorno.
Qual algoritmo o OSPF usa e que tipo de protocolo ele é?::SPF (Dijkstra); protocolo de estado de enlace.
Qual algoritmo o RIP usa?::Bellman-Ford (vetor de distância).
Quais os números de protocolo IP do OSPF e do EIGRP?::89 e 88.
Quais os endereços multicast do OSPF?::224.0.0.5 (todos os routers OSPF) e 224.0.0.6 (DR e BDR).
Como se calcula o custo OSPF?::Largura de banda de referência dividida pela largura de banda da interface (referência padrão 100 Mbps).
Quais os estados de vizinhança do OSPF?::Down, Init, 2-Way, ExStart, Exchange, Loading e Full.
Quais os timers padrão Hello e Dead do OSPF em redes de broadcast?::10 s e 40 s.
Para que servem DR e BDR?::Reduzir o número de adjacências em redes de broadcast.
Qual área do OSPF conecta todas as demais?::A área 0 (backbone).
Qual a métrica do RIP e seu limite?::Contagem de saltos; máximo 15 e 16 significa inalcançável.
Qual o intervalo de atualização do RIP?::30 segundos.
Qual algoritmo o EIGRP usa e o que é um feasible successor?::DUAL; é uma rota de backup livre de loop, que atende à condição de viabilidade.
Qual o transporte e a porta do BGP?::TCP porta 179.
O que é um sistema autônomo (AS)?::Conjunto de redes sob uma única política de roteamento, identificado por um ASN.
Qual a diferença entre eBGP e iBGP?::eBGP conecta ASes diferentes (AD 20); iBGP opera dentro do mesmo AS (AD 200).
Que tipo de protocolo é o BGP?::Vetor de caminhos (path vector), orientado a políticas.
O que exige uma redistribuição entre protocolos?::Métrica semente, filtros e cuidado para não gerar loops ou subótimos.
O que é router-on-a-stick?::Um router com subinterfaces 802.1Q em um único trunk para rotear entre VLANs.
O que é uma SVI?::Interface virtual de VLAN em um switch de camada 3 (exige ip routing).
Qual a diferença entre HSRP e VRRP?::HSRP é da Cisco; o VRRP é padrão aberto (RFC 5798); ambos criam um IP virtual de gateway.
Qual o DSCP e o valor do EF?::46 (101110), usado para voz.
Qual a diferença entre policing e shaping?::Policing descarta ou remarca o excesso; shaping o armazena em fila e suaviza o tráfego.
O que o split horizon evita?::Anunciar uma rota de volta pela interface em que foi aprendida (loops no vetor de distância).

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
[[Tabela de roteamento]] · [[OSPF]] · [[Distancia administrativa e metricas]] · [[BGP e sistemas autonomos]] · [[_MOC - Revisao]]

#flashcards #redes/revisao/roteamento
