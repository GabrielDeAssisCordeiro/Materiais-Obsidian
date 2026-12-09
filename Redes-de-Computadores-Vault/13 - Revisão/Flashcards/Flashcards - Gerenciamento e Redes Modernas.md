---
titulo: "Flashcards: Gerenciamento e Redes Modernas"
aliases:
  - "Flashcards: Gerenciamento e Redes Modernas"
tags:
  - "redesdecomputadores"
  - "flashcards"
  - "revisao"
tipo: "revisao"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[Metodologias de troubleshooting]]"
  - "[[FCAPS e gerenciamento de redes]]"
  - "[[SDN e OpenFlow]]"
  - "[[IPv6 em producao]]"
  - "[[_MOC - Revisao]]"
---

# Flashcards: Gerenciamento e Redes Modernas

## Resumo
27 flashcards em formato de linha única (pergunta, dois-pontos duplos e resposta), compatíveis com o plugin **Spaced Repetition**. Responda mentalmente antes de revelar a resposta e marque o grau de dificuldade para agendar a próxima revisão.

## Conceitos-chave
- Cada cartão ocupa uma linha, com a pergunta e a resposta separadas por dois-pontos duplos.
- Tag do baralho: `#flashcards` (já incluída nesta nota).
- Revise em intervalos crescentes (1, 3, 7 e 14 dias).

## Como funciona
Quais as três abordagens clássicas de troubleshooting?::Top-down, bottom-up e divide e conquista.
O que significa TTL 117 na resposta de um ping?::Provavelmente partiu de 128 e atravessou 11 routers.
O que significam os asteriscos em um traceroute?::O salto não respondeu (filtro ou limitação de ICMP), mas o tráfego pode passar normalmente.
Qual comando Linux lista sockets em escuta com processos?::ss -tulpn.
O que significam os estados open, closed e filtered no nmap?::Serviço aceitando conexões, porta acessível sem serviço e bloqueio por firewall.
Qual a diferença entre filtro de captura e de exibição?::O de captura (BPF) limita o que é gravado; o de exibição esconde pacotes já capturados.
Como se calcula o PRI do syslog?::Facility × 8 + severidade.
Quais as severidades do syslog de 0 a 7?::Emergency, Alert, Critical, Error, Warning, Notice, Informational e Debug.
O que o NetFlow mostra que o SNMP não mostra?::Quem fala com quem (fluxos por origem, destino, porta e protocolo).
Qual o tempo de parada anual em 99,99% de disponibilidade?::Cerca de 52,6 minutos.
Qual a fórmula da disponibilidade com MTBF e MTTR?::MTBF / (MTBF + MTTR).
Quais os códigos de saída de um plugin Nagios?::0 OK, 1 WARNING, 2 CRITICAL e 3 UNKNOWN.
Para que serve o reload in 10 antes de uma mudança arriscada?::Reinicia o equipamento e volta à configuração salva se você perder o acesso (cancela-se com reload cancel).
Como a SDN separa os planos?::O controle fica em um controlador central e o encaminhamento permanece nos equipamentos.
Qual a porta do OpenFlow?::TCP 6653.
Qual a taxa de pacotes de 64 bytes em 10 Gbps?::Cerca de 14,88 milhões de pacotes por segundo.
O que o SD-WAN faz?::Cria um overlay sobre vários transportes e escolhe o caminho por aplicação com base em SLA, de forma centralizada.
Qual a diferença entre Security Group e Network ACL na nuvem?::SG é stateful, no nível da instância e só permite; NACL é stateless, no nível da sub-rede e permite ou nega.
Quantos enlaces tem uma topologia spine-leaf com 8 leaves e 4 spines?::8 × 4 = 32 enlaces.
Qual a porta UDP do VXLAN, o tamanho do VNI e o overhead?::UDP 4789; VNI de 24 bits (16,7 milhões de redes); 50 bytes de overhead.
O que significa idempotência em automação?::Aplicar a mesma configuração várias vezes resulta no mesmo estado.
Qual a porta do NETCONF e a linguagem de modelagem?::TCP 830 (sobre SSH) e YANG.
Como é a rede padrão do Docker?::Bridge docker0 (172.17.0.0/16) com NAT para a saída.
Qual o modelo de rede do Kubernetes?::Cada pod tem seu IP e todos se comunicam sem NAT; NetworkPolicy controla o tráfego.
Quanto de RTT a fibra acrescenta a cada 100 km?::Cerca de 1 ms.
Qual a estratégia de adoção mais usada para IPv6?::Dual stack, evoluindo para IPv6-only com NAT64/DNS64.
Qual o prefixo típico por site e por VLAN no IPv6?::/48 por site e /64 por VLAN.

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
[[Metodologias de troubleshooting]] · [[FCAPS e gerenciamento de redes]] · [[SDN e OpenFlow]] · [[IPv6 em producao]] · [[_MOC - Revisao]]

#flashcards #redes/revisao/gerenciamento-modernas
