---
titulo: "Flashcards: Transporte e Aplicação"
aliases:
  - "Flashcards: Transporte e Aplicação"
tags:
  - "redesdecomputadores"
  - "flashcards"
  - "revisao"
tipo: "revisao"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[TCP handshake e encerramento de conexao]]"
  - "[[TCP sequencia ACK e janela deslizante]]"
  - "[[DNS hierarquia e registros]]"
  - "[[HTTP 1.1 HTTP 2 e HTTP 3]]"
  - "[[_MOC - Revisao]]"
---

# Flashcards: Transporte e Aplicação

## Resumo
34 flashcards em formato de linha única (pergunta, dois-pontos duplos e resposta), compatíveis com o plugin **Spaced Repetition**. Responda mentalmente antes de revelar a resposta e marque o grau de dificuldade para agendar a próxima revisão.

## Conceitos-chave
- Cada cartão ocupa uma linha, com a pergunta e a resposta separadas por dois-pontos duplos.
- Tag do baralho: `#flashcards` (já incluída nesta nota).
- Revise em intervalos crescentes (1, 3, 7 e 14 dias).

## Como funciona
Quais as faixas de portas well-known, registradas e dinâmicas?::0 a 1023, 1024 a 49151 e 49152 a 65535.
Quais campos formam a 5-tupla de uma conexão?::Protocolo, IP de origem, porta de origem, IP de destino e porta de destino.
Qual o tamanho do cabeçalho UDP?::8 bytes.
Qual o tamanho mínimo e máximo do cabeçalho TCP?::20 e 60 bytes.
Quais são as flags do TCP?::CWR, ECE, URG, ACK, PSH, RST, SYN e FIN.
Como é o handshake de três vias do TCP?::SYN (seq = x); SYN+ACK (seq = y, ack = x + 1); ACK (ack = y + 1).
Para que serve o estado TIME_WAIT?::Garante a entrega do último ACK e descarta segmentos atrasados (2 × MSL, 60 s no Linux).
O que o ACK do TCP confirma?::É cumulativo e indica o próximo byte esperado.
O que dispara a retransmissão rápida?::Três ACKs duplicados.
Qual a diferença entre rwnd e cwnd?::A rwnd é a janela do receptor (controle de fluxo); a cwnd é a janela de congestionamento (controle da rede).
Qual o throughput máximo com janela de 65.535 bytes e RTT de 50 ms?::65.535 × 8 / 0,05 ≈ 10,5 Mbps.
Como funciona o slow start?::A cwnd começa em 10 MSS e dobra a cada RTT até o ssthresh.
O que é o AIMD do TCP?::Aumento aditivo de 1 MSS por RTT e redução multiplicativa (metade) na perda.
O que acontece com a cwnd em um timeout?::ssthresh = cwnd / 2 e cwnd volta a 1 MSS (slow start).
O que é o QUIC?::Transporte sobre UDP (porta 443) com TLS 1.3 integrado, streams independentes e handshake de 1 RTT; base do HTTP/3.
Qual a principal diferença entre TCP e UDP quanto à confiabilidade?::O TCP garante entrega ordenada com retransmissão; o UDP não garante nada.
Quais as portas de DNS, SSH, SMTP, HTTPS e SMB?::53, 22, 25, 443 e 445.
Quais as portas de NTP, SNMP e BGP?::UDP 123, UDP 161 e 162, TCP 179.
O que faz o registro MX?::Indica o servidor de e-mail do domínio, com prioridade.
Qual a diferença entre consulta DNS recursiva e iterativa?::Na recursiva o servidor devolve a resposta final; na iterativa devolve a resposta ou uma referência ao próximo servidor.
O que define por quanto tempo uma resposta DNS fica em cache?::O TTL do registro.
Quais registros mapeiam nome para IPv4 e IPv6?::A e AAAA.
O que significam os códigos HTTP 200, 301, 404 e 503?::OK, redirecionamento permanente, não encontrado e serviço indisponível.
Qual a vantagem do HTTP/2 sobre o HTTP/1.1?::Multiplexação de várias requisições em uma conexão, compressão de cabeçalhos e formato binário.
O que o HSTS faz?::Obriga o navegador a usar sempre HTTPS para o site.
Qual a diferença entre POP3 e IMAP?::POP3 baixa as mensagens; o IMAP as mantém no servidor e sincroniza vários dispositivos.
Para que servem SPF, DKIM e DMARC?::Autenticar o domínio de envio, assinar as mensagens e definir a política em caso de falha.
Qual a diferença entre FTP e SFTP?::O FTP usa duas conexões em texto claro; o SFTP roda sobre SSH (porta 22), cifrado e com uma conexão.
Qual a diferença entre Telnet e SSH?::O Telnet (porta 23) é em texto claro; o SSH (porta 22) é cifrado e autentica o servidor.
Como se calcula o offset do NTP?::((T2 − T1) + (T3 − T4)) / 2.
O que é o stratum no NTP?::A distância até a fonte de referência; stratum 1 está ligado a um relógio de referência.
Qual a versão recomendada do SNMP e seu nível de segurança?::SNMPv3 com authPriv (autenticação e criptografia).
Qual a diferença entre balanceador L4 e L7?::O L4 decide por IP e porta; o L7 entende HTTP e decide por URL, cabeçalhos ou cookies.
O que é o cache hit ratio de uma CDN?::O percentual de requisições atendidas pelo cache do edge, sem ir à origem.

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
[[TCP handshake e encerramento de conexao]] · [[TCP sequencia ACK e janela deslizante]] · [[DNS hierarquia e registros]] · [[HTTP 1.1 HTTP 2 e HTTP 3]] · [[_MOC - Revisao]]

#flashcards #redes/revisao/transporte-aplicacao
