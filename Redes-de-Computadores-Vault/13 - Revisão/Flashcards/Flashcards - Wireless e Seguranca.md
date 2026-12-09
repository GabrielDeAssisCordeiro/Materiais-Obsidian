---
titulo: "Flashcards: Redes Sem Fio e Segurança"
aliases:
  - "Flashcards: Redes Sem Fio e Segurança"
tags:
  - "redesdecomputadores"
  - "flashcards"
  - "revisao"
tipo: "revisao"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[Padroes IEEE 802.11]]"
  - "[[Seguranca Wi-Fi]]"
  - "[[Firewalls]]"
  - "[[ACLs]]"
  - "[[_MOC - Revisao]]"
---

# Flashcards: Redes Sem Fio e Segurança

## Resumo
33 flashcards em formato de linha única (pergunta, dois-pontos duplos e resposta), compatíveis com o plugin **Spaced Repetition**. Responda mentalmente antes de revelar a resposta e marque o grau de dificuldade para agendar a próxima revisão.

## Conceitos-chave
- Cada cartão ocupa uma linha, com a pergunta e a resposta separadas por dois-pontos duplos.
- Tag do baralho: `#flashcards` (já incluída nesta nota).
- Revise em intervalos crescentes (1, 3, 7 e 14 dias).

## Como funciona
Qual o nome comercial dos padrões 802.11ac, 802.11ax e 802.11be?::Wi-Fi 5, Wi-Fi 6 (6E com 6 GHz) e Wi-Fi 7.
Quais canais de 20 MHz de 2,4 GHz não se sobrepõem?::1, 6 e 11.
Por que o 5 GHz alcança menos que o 2,4 GHz?::A perda no espaço livre é maior (cerca de 6,4 dB a mais) e as paredes atenuam mais.
Quanto significam +3 dB e 20 dBm?::+3 dB dobra a potência; 20 dBm equivale a 100 mW.
Qual o sinal mínimo recomendado para voz e vídeo em Wi-Fi?::Cerca de −67 dBm.
O que é BSS, ESS e SSID?::BSS: um AP e seus clientes; ESS: vários BSSs com o mesmo SSID; SSID: nome da rede.
Por que o Wi-Fi usa CSMA/CA e não CSMA/CD?::Uma estação não escuta o meio enquanto transmite; por isso evita colisões com backoff e exige ACK.
O que resolve o problema do nó oculto?::O RTS/CTS, que reserva o meio por meio do NAV.
Qual o DIFS em 5 GHz (SIFS 16 µs, slot 9 µs)?::16 + 2 × 9 = 34 µs.
Qual o problema do WEP?::Usa RC4 com IV de 24 bits e chave estática; está totalmente quebrado.
Qual criptografia usa o WPA2 e o que o WPA3 acrescenta?::WPA2 usa AES-CCMP; o WPA3 usa SAE no lugar do PSK, exige PMF e dá proteção contra dicionário offline.
O que faz o OWE (Enhanced Open)?::Cifra redes Wi-Fi abertas sem exigir senha.
O que fazem 802.11k, 802.11v e 802.11r?::Relatório de vizinhos, sugestão de troca de AP e transição rápida entre APs.
Qual técnica de rádio o Bluetooth Classic usa e quais os canais de anúncio do BLE?::Salto de frequência (FHSS); canais de anúncio 37, 38 e 39.
Quais os três casos de uso do 5G?::eMBB, URLLC e mMTC.
Qual a diferença entre LoRa e LoRaWAN?::LoRa é a camada física; LoRaWAN é a camada MAC e rede em topologia estrela de estrelas.
Qual a porta padrão do MQTT?::TCP 1883 (8883 com TLS).
O que é a tríade CIA?::Confidencialidade, Integridade e Disponibilidade.
Qual a diferença entre firewall stateless e stateful?::O stateless avalia cada pacote isolado; o stateful guarda uma tabela de conexões e aceita o retorno automaticamente.
Qual o wildcard de um /26?::0.0.0.63.
O que é o deny implícito em ACLs?::A regra invisível ao fim da lista que bloqueia tudo que não foi permitido.
Onde colocar ACLs estendidas e padrão?::Estendidas perto da origem; padrão perto do destino.
Para que serve uma DMZ?::Hospedar serviços públicos em um segmento isolado, limitando o impacto de um comprometimento.
Qual a diferença entre IDS e IPS?::O IDS detecta e alerta (fora do caminho); o IPS atua em linha e bloqueia.
Qual o protocolo IP do ESP e as portas do IKEv2?::Protocolo 50; UDP 500 e 4500 (NAT-T).
Qual a porta padrão e o overhead do WireGuard?::UDP 51820; 60 bytes sobre IPv4 (MTU 1.420).
Quais são os papéis do 802.1X?::Suplicante, autenticador (switch ou AP) e servidor de autenticação (RADIUS).
Quais as portas do RADIUS?::UDP 1812 (autenticação) e 1813 (contabilização).
O que valida um cliente em um certificado TLS?::Cadeia até uma CA confiável, validade, nome no SAN, uso permitido e revogação.
Qual o princípio central do Zero Trust?::Nunca confiar, sempre verificar identidade, dispositivo e contexto, com menor privilégio.
O que fazem DHCP snooping e DAI?::O snooping bloqueia servidores DHCP falsos; o DAI valida ARPs com base na tabela do snooping.
O que faz o BPDU Guard?::Desativa uma porta de borda que receba BPDUs, evitando loops e switches indevidos.
Qual a versão do SSH e o comando de transporte seguro na VTY?::SSH versão 2, com transport input ssh.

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
[[Padroes IEEE 802.11]] · [[Seguranca Wi-Fi]] · [[Firewalls]] · [[ACLs]] · [[_MOC - Revisao]]

#flashcards #redes/revisao/wireless-seguranca
