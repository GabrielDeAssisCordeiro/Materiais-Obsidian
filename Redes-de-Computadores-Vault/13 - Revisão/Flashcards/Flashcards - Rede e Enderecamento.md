---
titulo: "Flashcards: Camada de Rede e Endereçamento"
aliases:
  - "Flashcards: Camada de Rede e Endereçamento"
tags:
  - "redesdecomputadores"
  - "flashcards"
  - "revisao"
tipo: "revisao"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[IPv4 classes CIDR e mascaras]]"
  - "[[Subnetting e VLSM]]"
  - "[[Exercicios resolvidos de subnetting]]"
  - "[[IPv6 formato e tipos de endereco]]"
  - "[[_MOC - Revisao]]"
---

# Flashcards: Camada de Rede e Endereçamento

## Resumo
34 flashcards em formato de linha única (pergunta, dois-pontos duplos e resposta), compatíveis com o plugin **Spaced Repetition**. Responda mentalmente antes de revelar a resposta e marque o grau de dificuldade para agendar a próxima revisão.

## Conceitos-chave
- Cada cartão ocupa uma linha, com a pergunta e a resposta separadas por dois-pontos duplos.
- Tag do baralho: `#flashcards` (já incluída nesta nota).
- Revise em intervalos crescentes (1, 3, 7 e 14 dias).

## Como funciona
Quantos bits têm os endereços IPv4 e IPv6?::32 bits e 128 bits.
O que acontece quando o TTL chega a 0?::O router descarta o pacote e envia ICMP Time Exceeded à origem.
Qual o menor valor do IHL e o tamanho correspondente do cabeçalho IPv4?::5, que equivale a 20 bytes.
Quantos hosts úteis existem em um prefixo /n IPv4?::2^(32−n) − 2.
Qual a máscara, o bloco e os hosts de um /26?::255.255.255.192; bloco de 64; 62 hosts.
Qual a máscara e os hosts de um /27?::255.255.255.224; 30 hosts.
Quantos hosts úteis tem um /28 e um /30?::14 e 2.
Qual a rede e o broadcast de 192.168.10.77/26?::Rede 192.168.10.64 e broadcast 192.168.10.127.
Qual a rede e o broadcast de 172.16.45.200/20?::Rede 172.16.32.0 e broadcast 172.16.47.255.
Quantos hosts úteis tem um /20?::2^12 − 2 = 4.094.
Como sumarizar 192.168.0.0/24 a 192.168.3.0/24?::192.168.0.0/22.
Qual prefixo comporta 500 hosts?::/23, com 510 hosts úteis.
Quais as faixas privadas da RFC 1918?::10.0.0.0/8, 172.16.0.0/12 e 192.168.0.0/16.
Qual a faixa usada em CGNAT?::100.64.0.0/10 (RFC 6598).
Qual a faixa APIPA (link-local IPv4)?::169.254.0.0/16, usada quando o DHCP falha.
Para que serve o prefixo /31?::Enlaces ponto a ponto, sem endereços de rede e broadcast (RFC 3021).
Qual a regra para alocar sub-redes em VLSM?::Da maior para a menor, com blocos alinhados ao próprio tamanho.
O que é PAT (NAT overload)?::Muitos hosts internos compartilham um IP público, diferenciados pela porta de origem.
Quantas vezes se pode usar a compressão de zeros em um endereço IPv6?::Somente uma vez.
Qual o prefixo padrão de uma LAN IPv6?::/64.
Quantas sub-redes /64 existem em um /48?::2^16 = 65.536.
Qual o prefixo dos endereços IPv6 link-local?::fe80 com /10.
O IPv6 possui broadcast?::Não; usa multicast.
O que substitui o ARP no IPv6?::O Neighbor Discovery (mensagens NS e NA do ICMPv6).
Quais as etapas do SLAAC?::O host cria o link-local, envia RS, recebe RA com o prefixo, monta o endereço e faz DAD.
O que significa DORA no DHCP?::Discover, Offer, Request e Acknowledge.
Quais as portas UDP do DHCP e do DHCPv6?::DHCP: servidor 67 e cliente 68; DHCPv6: servidor 547 e cliente 546.
Quando o cliente DHCP tenta renovar o lease?::Em T1 = 50% do lease (unicast) e T2 = 87,5% (broadcast).
Qual o número do protocolo IP do ICMP e do ICMPv6?::1 e 58.
Como funciona o traceroute?::Envia pacotes com TTL crescente e usa as mensagens Time Exceeded para descobrir cada salto.
Como fica a fragmentação de 4.000 bytes (20 de cabeçalho) em MTU 1.500?::Três fragmentos com 1.480, 1.480 e 1.020 bytes de dados e offsets 0, 185 e 370.
Qual o MSS do TCP em Ethernet com IPv4?::1.460 bytes (1.500 − 20 − 20).
Como funciona o Path MTU Discovery?::Envia com DF=1 e usa o ICMP Fragmentation Needed (ou Packet Too Big no IPv6) para descobrir o MTU.
Qual o ID de interface EUI-64 do MAC 00:1A:2B:3C:4D:5E?::021A:2BFF:FE3C:4D5E (insere FFFE e inverte o bit U/L).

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
[[IPv4 classes CIDR e mascaras]] · [[Subnetting e VLSM]] · [[Exercicios resolvidos de subnetting]] · [[IPv6 formato e tipos de endereco]] · [[_MOC - Revisao]]

#flashcards #redes/revisao/rede
